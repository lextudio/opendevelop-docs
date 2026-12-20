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


def tree(ide):
    with urllib.request.urlopen(f"http://localhost:{ide.port}/api/v1/ui/tree", timeout=60) as response:
        nodes = json.load(response)
    while nodes:
        node = nodes.pop()
        nodes += node.get("children") or []
        yield node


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


def folder_files(ide):
    folder = ide.work / "plain"
    folder.mkdir()
    (folder / "first.txt").write_text("")
    assert ide.invoke("od.test.queue-dialog-answer", "folder", json.dumps([str(folder)]))["success"]
    assert ide.invoke("od.main-menu.invoke-id", "Open", "FolderWorkspace")["success"]
    found = lambda name: ide.invoke("od.project-browser.node", "WorkspaceFile", name)["found"]
    ide.until(lambda: found("first.txt"))
    print("   title:", ide.invoke("od.project-browser.toolbar")["title"])
    time.sleep(5)
    (folder / "later.txt").write_text("")
    (folder / "first.txt").unlink()
    time.sleep(10)
    print("   created file shown:", found("later.txt"), "| deleted file still listed:", found("first.txt"))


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
