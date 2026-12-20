#!/usr/bin/env python3
"""Checks what the pages say about changes of 6.0.0 RC7. Node projects are checked by check-rc6.py node_project.

  tests/check-rc7.py [nupkg|il|folder_files|selection|chinese ...]

selection writes tmp/rc7-selection.png and chinese prints the texts of the Chat pad; look at them. nupkg needs a
Newtonsoft.Json package in the user's NuGet folder.
"""
import glob, json, pathlib, sys, time, urllib.request

import ide as driver

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSEMBLY = sorted(glob.glob("/usr/local/share/dotnet/shared/Microsoft.NETCore.App/*/System.Collections.dll"))[-1]
PACKAGE = sorted(glob.glob(str(pathlib.Path.home() / ".nuget/packages/newtonsoft.json/13.*/*.nupkg")))[-1]


def view(ide):
    return ide.invoke("od.active-view")


def walk(node):
    yield node
    for child in node.get("children") or []:
        yield from walk(child)


def tree(ide):
    with urllib.request.urlopen(f"http://localhost:{ide.port}/api/v1/ui/tree", timeout=60) as response:
        for root in json.load(response):
            yield from walk(root)


def nupkg(ide):
    assert ide.invoke("od.ilspy.open-assembly", PACKAGE, timeout=120)["opened"]
    time.sleep(5)
    listing = ide.until(lambda: (t := view(ide)["textPreview"]) and "Entries:" in t and t, 60)
    print("   package page:", listing[:160].replace("\n", " | "))
    print("   loaded:", ide.invoke("od.ilspy.status")["loadedAssemblies"])
    results = ide.until(lambda: (r := ide.invoke("od.ilspy.search", "t:JsonConvert", timeout=120)).get("count") and r, 90)
    print("   results:", results["results"][:4])
    assert ide.invoke("od.ilspy.search-activate", 0)["success"]
    on_type = lambda: "// Newtonsoft.Json.JsonConvert" in view(ide)["textPreview"]
    ide.until(on_type, 60)
    time.sleep(10)  # it must not go back to the package
    assert on_type(), view(ide)
    print("   after search:", view(ide)["textPreview"][:120].replace("\n", " | "))
    ide.screenshot(ROOT / "tmp" / "rc7-nupkg.png")


def il(ide):
    assert ide.invoke("od.ilspy.open-assembly", ASSEMBLY, timeout=120)["opened"]
    time.sleep(3)
    ide.invoke("od.close-all-document-views")
    ide.until(lambda: ide.invoke("od.ilspy.search", "t:LinkedList", timeout=120).get("count"), 90)
    assert ide.invoke("od.ilspy.search-activate", 0)["success"]
    ide.until(lambda: "LinkedList" in view(ide)["fileName"] and view(ide)["textLength"], 60)
    csharp = view(ide)
    print("   C#:", csharp)
    print("   combo:", ide.invoke("od.ilspy.toolbar-combos", "Language", "IL"))
    changed = ide.until(lambda: (v := view(ide))["textLength"] and v != csharp and v, 60)
    print("   IL:", changed)
    time.sleep(6)
    print("   shown:", ide.invoke("od.ilspy.toolbar-combos", "Language", "")["combos"][1]["selectedItem"], view(ide)["textPreview"][:60])
    ide.screenshot(ROOT / "tmp" / "rc7-il.png")
    ide.invoke("od.ilspy.toolbar-combos", "Language", "C#")
    ide.until(lambda: view(ide)["textLength"] == csharp["textLength"], 60)


def tap(ide, element):
    request = urllib.request.Request(f"http://localhost:{ide.port}/api/v1/ui/actions/tap",
                                     json.dumps({"elementId": element["id"]}).encode(), {"Content-Type": "application/json"})
    urllib.request.urlopen(request, timeout=60).close()


def folder_files(ide):
    """Another program creates, renames and deletes files; the rows of the Folder View follow, at the top and in an open folder."""
    folder = ide.work / "plain"
    (folder / "sub").mkdir(parents=True)
    (folder / "first.txt").write_text("")
    (folder / "sub" / "inner.txt").write_text("")
    assert ide.invoke("od.test.queue-dialog-answer", "folder", json.dumps([str(folder)]))["success"]
    assert ide.invoke("od.main-menu.invoke-id", "Open", "FolderWorkspace")["success"]
    ide.invoke("od.show-pad", "Projects")
    row = lambda name: ide.invoke("od.project-browser.row-state", name)["found"]
    ide.until(lambda: row("first.txt"))
    print("   title:", ide.invoke("od.project-browser.toolbar")["title"])
    def sub_item():
        # The innermost item that shows "sub": the folder's own root item contains it too.
        items = [n for n in tree(ide) if n.get("type") == "TreeViewItem" and n.get("isVisible")
                 and any(c.get("text") == "sub" for c in walk(n))]
        return min(items, key=lambda n: sum(1 for _ in walk(n)), default=None)
    item = ide.until(sub_item)
    tap(ide, next(n for n in walk(item) if n.get("type") == "ToggleButton"))
    ide.until(lambda: row("inner.txt"))
    assert ide.invoke("od.project-browser.select", "WorkspaceFile", "first.txt")["success"]
    time.sleep(3)

    def expect(label, shown=(), gone=()):
        ide.until(lambda: all(row(n) for n in shown) and not any(row(n) for n in gone), 20)
        print("   ok:", label)

    (folder / "later.txt").write_text("")
    (folder / "sub" / "deeper.txt").write_text("")
    expect("created, at the top and in the open folder", shown=("later.txt", "deeper.txt", "inner.txt"))
    (folder / "later.txt").rename(folder / "renamed.txt")
    (folder / "sub" / "deeper.txt").rename(folder / "sub" / "moved.txt")
    expect("renamed", shown=("renamed.txt", "moved.txt"), gone=("later.txt", "deeper.txt"))
    (folder / "renamed.txt").unlink()
    (folder / "sub" / "moved.txt").unlink()
    expect("deleted; the folder stays open", shown=("inner.txt", "first.txt"), gone=("renamed.txt", "moved.txt"))
    (folder / "newdir").mkdir()
    expect("folder created", shown=("newdir",))
    (folder / "newdir").rename(folder / "otherdir")
    expect("folder renamed", shown=("otherdir",), gone=("newdir",))
    (folder / "otherdir").rmdir()
    expect("folder deleted", gone=("otherdir",), shown=("inner.txt",))


def selection(ide):
    path = ide.work / "Sample.cs"
    path.write_text("class Sample\n{\n    int A(int x)\n    {\n        return x;\n    }\n}\n")
    assert ide.invoke("od.open-file", str(path))["opened"]
    time.sleep(5)
    text = path.read_text()
    ide.invoke("od.editor.select", "0", str(text.index("return x;") + len("return x;")))
    time.sleep(3)
    ide.screenshot(ROOT / "tmp" / "rc7-selection.png")


def chinese(ide):
    ide.invoke("od.show-pad", "Chat")
    time.sleep(5)
    ide.screenshot(ROOT / "tmp" / "rc7-chat-zh.png")
    print("   texts:", sorted({n["text"] for n in tree(ide) if n.get("isVisible") and n.get("text")})[:80])


CHECKS = [nupkg, il, folder_files, selection, chinese]


def main():
    wanted = sys.argv[1:] or [c.__name__ for c in CHECKS]
    (ROOT / "tmp").mkdir(exist_ok=True)
    failed = 0
    for check in CHECKS:
        if check.__name__ not in wanted:
            continue
        driver.LOCALE = "zh_CN.UTF-8" if check is chinese else "en_US.UTF-8"
        try:
            with driver.Ide() as ide:
                check(ide)
            print("ok  ", check.__name__, flush=True)
        except Exception as error:  # report every check
            failed += 1
            print("FAIL", check.__name__, type(error).__name__, str(error)[:500], flush=True)
    return failed


if __name__ == "__main__":
    sys.exit(main())
