#!/usr/bin/env python3
"""Prints what the rebuilt 6.0.0 RC7 shows for four localization fixes.

  tests/check-rc7-localization.py [zh_CN|de_DE|ja_JP|fi_FI|hu_HU|pt_BR|es_MX ...]

For each language: the Fonts and Colors options page, the Restricted Mode badge (workspace trust is off in test mode, so
it is switched on), the Analyze pad and the pads of the assembly browser. It asserts nothing about the wording. An Analyze group that stays at "Loading..." is reported as "no count and time".
"""
import glob, json, os, sys, threading, time, urllib.request

import ide as driver

MENU = "/SharpDevelop/Workbench/MainMenu/"
REMEMBERED = {"TreeViewOptionsDialog.LastOpenedPanelID":
              "TextEditorOptions/ExtensionClassificationColors"}
ASSEMBLY = sorted(glob.glob("/usr/local/share/dotnet/shared/Microsoft.NETCore.App/*/System.Collections.dll"))[-1]


def walk(node):
    yield node
    for child in node.get("children") or []:
        yield from walk(child)


def tree(ide):
    with urllib.request.urlopen(f"http://localhost:{ide.port}/api/v1/ui/tree", timeout=60) as response:
        return json.load(response)


def texts(nodes):
    found = []
    for root in nodes:
        for node in walk(root):
            text = (node.get("text") or "").strip()
            if text and node.get("isVisible") and text not in found:
                found.append(text)
    return found


def of_type(ide, name):
    return [n for root in tree(ide) for n in walk(root) if n.get("type") == name]


def fonts_and_colors(ide):
    def open_dialog():
        try:
            ide.invoke("od.menu.invoke-path", MENU + "Tools", "Options", timeout=600)
        except OSError:
            pass  # the request lasts as long as the dialog, which closing the IDE ends

    threading.Thread(target=open_dialog, daemon=True).start()
    dialog = ide.until(lambda: of_type(ide, "TreeViewOptionsDialog"), 60)
    time.sleep(8)
    items = [n["text"] for n in of_type(ide, "TreeViewItem") if n.get("isVisible")]
    print("   options tree:", items[:12])
    print("   page:", [t for t in texts(of_type(ide, "TreeViewOptionsDialog")) if t not in items][:12])


def restricted_mode(ide):
    folder = ide.work / "untrusted"
    folder.mkdir()
    (folder / "a.txt").write_text("")
    ide.invoke("od.test.queue-dialog-answer", "folder", json.dumps([str(folder)]))

    def open_folder():
        try:
            ide.invoke("od.main-menu.invoke-id", "Open", "FolderWorkspace", timeout=120)
        except OSError:
            pass

    threading.Thread(target=open_folder, daemon=True).start()
    time.sleep(8)
    windows = [n for n in tree(ide) if n.get("type") != "WpfWorkbench" and n.get("type") != "OverlayWindow"]
    for window in windows:
        print("   prompt:", window.get("type"), texts([window])[:12])
    buttons = [n for w in windows for n in walk(w) if n.get("type") == "Button" and n.get("isVisible")]
    if buttons:  # the last button of the prompt does not trust the folder
        request = urllib.request.Request(f"http://localhost:{ide.port}/api/v1/ui/actions/tap",
                                         json.dumps({"elementId": buttons[-1]["id"]}).encode(),
                                         {"Content-Type": "application/json"})
        urllib.request.urlopen(request, timeout=60).close()
        time.sleep(5)
    bars = of_type(ide, "SDStatusBar")
    print("   status bar:", texts(bars))


def assembly_browser(ide):
    assert ide.invoke("od.ilspy.open-assembly", ASSEMBLY, timeout=120)["opened"]
    time.sleep(3)
    ide.until(lambda: ide.invoke("od.ilspy.search", "m:AddFirst", timeout=120).get("count"), 90)
    assert ide.invoke("od.ilspy.search-activate", 0)["success"]
    time.sleep(3)
    ide.invoke("od.ilspy.analyze-selected")
    time.sleep(3)
    groups = ide.invoke("od.ilspy.analyze-selected")["rootChildren"][-1]["children"]
    print("   analyze groups of a method:", groups)
    print("   panes:", [p["title"] for p in ide.invoke("od.ilspy.status")["panes"]])
    ide.invoke("od.ilspy.activate-pane", ide.invoke("od.ilspy.status")["panes"][-1]["title"])
    time.sleep(3)
    print("   search and analyze texts:", texts(of_type(ide, "SearchPane") + of_type(ide, "AnalyzerTreeView"))[:30])
    for group in groups:  # opening a group runs it, and its label then carries the count and the time
        item = next((n for n in of_type(ide, "SharpTreeViewItem") if n.get("isVisible") and group in texts([n])), None)
        if item:
            toggle = next(n for n in walk(item) if n.get("type") == "ToggleButton")
            request = urllib.request.Request(f"http://localhost:{ide.port}/api/v1/ui/actions/tap",
                                             json.dumps({"elementId": toggle["id"]}).encode(),
                                             {"Content-Type": "application/json"})
            urllib.request.urlopen(request, timeout=60).close()
            time.sleep(4)

    def counted():
        shown = texts(of_type(ide, "AnalyzerTreeView"))
        return any("ms" in t and "(" in t and t.startswith(g) for g in groups for t in shown)
    try:
        ide.until(counted, 120)
    except TimeoutError:
        print("   no count and time after 120 s")
    print("   analyze pad after opening the groups:", texts(of_type(ide, "AnalyzerTreeView"))[:20])


CHECKS = [(fonts_and_colors, REMEMBERED), (restricted_mode, None), (assembly_browser, None)]


def main():
    wanted = sys.argv[1:] or ["zh_CN", "de_DE", "ja_JP", "fi_FI", "hu_HU", "pt_BR", "es_MX"]
    os.environ["OD_WORKSPACE_TRUST"] = "0"
    failed = 0
    for language in wanted:
        driver.LOCALE = language + ".UTF-8"
        print(language, flush=True)
        for check, properties in CHECKS:
            os.environ["OD_WORKSPACE_TRUST"] = "1" if check is restricted_mode else "0"
            try:
                with driver.Ide(properties=properties) as ide:
                    check(ide)
            except Exception as error:  # report every check
                failed += 1
                print("FAIL", check.__name__, type(error).__name__, str(error)[:300], flush=True)
    return failed


if __name__ == "__main__":
    sys.exit(main())
