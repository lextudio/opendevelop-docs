#!/usr/bin/env python3
"""Prints the translated texts that the 6.0.0 RC7 release notes name, in the languages that concern each.

  tests/check-rc7-languages.py [zh_CN|de_DE|ja_JP|nb_NO|fi_FI ...]

For each language it reads the AI Completion options page, the Text Editor category, the Unit Tests pad, the Debug menu
and the Folder View of the Projects pad with its Switch Views button. It prints what it finds, for comparison with the
resource files of the IDE.
"""
import json, sys, threading, time, urllib.request

import ide as driver

MENU = "/SharpDevelop/Workbench/MainMenu/"
PAGE = "OpenDevelop.Chat.ChatCompletionOptionsPage"
REMEMBERED = {"TreeViewOptionsDialog.LastOpenedPanelID": "TextEditorOptions/" + PAGE}


def walk(node_or_nodes):
    nodes = list(node_or_nodes)
    while nodes:
        node = nodes.pop(0)
        nodes[:0] = node.get("children") or []
        yield node


def tree(ide):
    with urllib.request.urlopen(f"http://localhost:{ide.port}/api/v1/ui/tree", timeout=60) as response:
        return json.load(response)


def texts(nodes):
    found = []
    for node in walk(nodes):
        text = (node.get("text") or "").strip()
        if text and text not in found:
            found.append(text)
    return found


def switch_views(ide):
    folder = ide.work / "plain"
    folder.mkdir()
    (folder / "a.txt").write_text("")
    assert ide.invoke("od.test.queue-dialog-answer", "folder", json.dumps([str(folder)]))["success"]
    assert ide.invoke("od.main-menu.invoke-id", "Open", "FolderWorkspace")["success"]
    ide.until(lambda: ide.invoke("od.project-browser.node", "WorkspaceFile", "a.txt")["found"])
    time.sleep(3)
    toolbar = ide.invoke("od.project-browser.toolbar")
    print("   pad title:", toolbar["title"])
    ide.invoke("od.show-pad", "Projects" if driver.LOCALE.startswith("en") else toolbar["title"].split()[0])
    time.sleep(3)
    pad = next(n for n in walk(tree(ide)) if n.get("type") == "ProjectBrowserView")
    button = next(n for n in walk([pad]) if n.get("type") == "Button" and n.get("isVisible"))  # Switch Views is first
    print("   switch views button:", button["bounds"]["width"], "x", button["bounds"]["height"],
          "contains", [n["type"] for n in walk([button])][1:], "text", texts([button]))


def unit_tests(ide):
    ide.invoke("od.show-pad", "ICSharpCode.UnitTesting.UnitTestsPad")
    time.sleep(5)
    pads = [n for n in walk(tree(ide)) if n.get("type") == "UnitTestsPadView"]
    print("   unit tests pad:", texts(pads))


def debug_menu(ide):
    items = ide.invoke("od.menu.describe-path", MENU + "Debug", "")["items"]
    print("   debug menu:", [i["header"] for i in items if i["header"] != "-"])


def options(ide):
    def open_dialog():
        try:
            ide.invoke("od.menu.invoke-path", MENU + "Tools", "Options", timeout=600)
        except OSError:
            pass  # the request lasts as long as the dialog, which closing the IDE ends

    threading.Thread(target=open_dialog, daemon=True).start()
    ide.until(lambda: next((n for n in tree(ide) if n.get("type") == "TreeViewOptionsDialog"), None), 60)
    items = lambda: [n for n in walk(tree(ide)) if n.get("type") == "TreeViewItem" and n.get("isVisible")]
    time.sleep(8)  # the dialog activates the remembered page after its first frame
    shown = [n["text"] for n in items()]
    print("   tree:", shown)
    dialog = next(n for n in tree(ide) if n.get("type") == "TreeViewOptionsDialog")
    everything = texts([dialog])
    # What is left without the tree and the toolbar buttons of the dialog is the page.
    print("   page texts:", [t for t in everything if t not in shown][:30])
    for name in ("UseChatModelBox", "ChatModelText"):
        print("  ", name, str(ide.invoke("od.options.extension-options-page", PAGE, name, "", timeout=90))[:300])


def main():
    wanted = sys.argv[1:] or ["zh_CN", "de_DE", "ja_JP", "nb_NO", "fi_FI"]
    failed = 0
    for language in wanted:
        driver.LOCALE = language + ".UTF-8"
        print(language, flush=True)
        for check in (switch_views, unit_tests, debug_menu, options):  # options leaves its dialog open, so it is last
            try:
                with driver.Ide(properties=REMEMBERED if check is options else None) as ide:
                    check(ide)
            except Exception as error:  # report every check
                failed += 1
                print("FAIL", check.__name__, type(error).__name__, str(error)[:300], flush=True)
    return failed


if __name__ == "__main__":
    sys.exit(main())
