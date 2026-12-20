#!/usr/bin/env python3
"""Switches the UI language of a running 6.0.0 RC7 and prints what did not change.

  tests/check-rc7-switch.py

It starts in English with the assembly browser, a search, an opened Analyze group and the Chat pad, then switches to
Simplified Chinese, Japanese and back to English. After each switch it prints the visible texts that are still the
English ones; names of code and products are expected among them. It also switches while a folder is in Restricted Mode.
It writes tmp/rc7-switch-<language>.png.
"""
import glob, json, os, pathlib, sys, time, urllib.request

import ide as driver

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSEMBLY = sorted(glob.glob("/usr/local/share/dotnet/shared/Microsoft.NETCore.App/*/System.Collections.dll"))[-1]


def walk(node):
    yield node
    for child in node.get("children") or []:
        yield from walk(child)


def texts(ide):
    with urllib.request.urlopen(f"http://localhost:{ide.port}/api/v1/ui/tree", timeout=60) as response:
        roots = json.load(response)
    found = []
    for root in roots:
        for node in walk(root):
            text = (node.get("text") or "").strip()
            if text and node.get("isVisible") and text not in found:
                found.append(text)
    return found


def switch(ide, code):
    print("   switched:", ide.invoke("od.ui-language", code))
    time.sleep(5)


def assembly_browser_and_chat(ide):
    ide.invoke("od.show-pad", "Chat")
    assert ide.invoke("od.ilspy.open-assembly", ASSEMBLY, timeout=120)["opened"]
    time.sleep(3)
    ide.until(lambda: ide.invoke("od.ilspy.search", "m:AddFirst", timeout=120).get("count"), 90)
    assert ide.invoke("od.ilspy.search-activate", 0)["success"]
    time.sleep(3)
    ide.invoke("od.ilspy.analyze-selected")
    time.sleep(3)
    group = ide.invoke("od.ilspy.analyze-selected")["rootChildren"][-1]["children"][0]
    ide.invoke("od.ilspy.analyzer-expand", group, "20", timeout=90)
    time.sleep(3)
    english = texts(ide)
    print("   English:", english)
    ide.screenshot(ROOT / "tmp" / "rc7-switch-en.png")
    for code in ("zh-Hans", "ja", "en"):
        switch(ide, code)
        shown = texts(ide)
        if code == "en":
            print("   English texts missing after switching back:", [t for t in english if t not in shown])
        else:
            print(f"   still English in {code}:", [t for t in shown if t in english])
            print(f"   new in {code}:", [t for t in shown if t not in english])
        ide.screenshot(ROOT / "tmp" / f"rc7-switch-{code}-{'back' if code == 'en' else 'to'}.png")


def restricted_badge(ide):
    folder = ide.work / "untrusted"
    folder.mkdir()
    (folder / "a.txt").write_text("")
    ide.invoke("od.test.queue-dialog-answer", "folder", json.dumps([str(folder)]))
    ide.invoke("od.main-menu.invoke-id", "Open", "FolderWorkspace", timeout=120)
    time.sleep(8)
    badge = lambda: [t for t in texts(ide) if "Restricted" in t or "受限" in t or "制限" in t]
    print("   badge:", badge()[:1])
    for code in ("zh-Hans", "ja", "en"):
        switch(ide, code)
        print(f"   badge in {code}:", badge()[:2])


def main():
    (ROOT / "tmp").mkdir(exist_ok=True)
    driver.LOCALE = "en_US.UTF-8"
    failed = 0
    for check, trust in ((assembly_browser_and_chat, "0"), (restricted_badge, "1")):
        os.environ["OD_WORKSPACE_TRUST"] = trust
        try:
            with driver.Ide() as ide:
                check(ide)
            print("ok  ", check.__name__, flush=True)
        except Exception as error:  # report both checks
            failed += 1
            print("FAIL", check.__name__, type(error).__name__, str(error)[:300], flush=True)
    return failed


if __name__ == "__main__":
    sys.exit(main())
