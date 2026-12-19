#!/usr/bin/env python3
"""Checks what manual/ilspy.md says about the assembly browser, and takes its screenshot.

  tests/check-ilspy.py [--screenshot]

It runs the IDE twice, in English and in Simplified Chinese. --screenshot replaces manual/images/ilspy-chinese.png; the
screen must not be locked. The sample is the .NET runtime's System.Collections.dll.
"""
import glob, json, pathlib, sys, time, urllib.request

import ide as driver

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSEMBLY = sorted(glob.glob("/usr/local/share/dotnet/shared/Microsoft.NETCore.App/*/System.Collections.dll"))[-1]
TYPE = "System.Collections.Generic.LinkedList`1"


def view(ide):
    return ide.invoke("od.active-view")


def browse(ide):
    assert ide.invoke("od.ilspy.open-assembly", ASSEMBLY, timeout=120)["opened"]
    ide.until(lambda: "System.Collections" in ide.invoke("od.ilspy.status")["loadedAssemblies"], 60)
    time.sleep(3)  # the page of the whole module, which would stay in front of the type's page
    ide.invoke("od.close-all-document-views")
    results = ide.until(lambda: (r := ide.invoke("od.ilspy.search", "t:LinkedList", timeout=120)).get("count") and r, 90)
    assert results["results"][0]["name"] == "LinkedList<T>", results["results"][:3]
    assert ide.invoke("od.ilspy.search-activate", 0)["success"]
    ide.until(lambda: view(ide)["fileName"].endswith(TYPE + ".cs") and view(ide)["textLength"], 60)
    print("   C#:", view(ide)["textLength"])
    assert ide.invoke("od.ilspy.analyze-selected")["success"]
    tree = ide.invoke("od.ilspy.analyze-selected")["rootChildren"][0]["children"]
    print("   analyze:", tree)
    assert "Used By" in tree and "Instantiated By" in tree
    members = ide.invoke("od.ilspy.search", "m:AddFirst", timeout=120)
    assert members["count"] and "AddFirst" in members["results"][0]["name"], members
    # Choosing IL in the toolbar's language list does not change this page in RC6, so the page does not promise it.
    assert ide.invoke("od.ilspy.navigate-history", "back")["success"]
    ide.until(lambda: ide.invoke("od.ilspy.status")["selectedNodes"] == ["System.Collections"], 30)  # where it was before the type


def chinese(ide, screenshot):
    browse(ide)
    titles = {p["title"] for p in ide.invoke("od.ilspy.status")["panes"]}
    print("   panes:", titles)
    assert titles == {"程序集", "搜索", "分析"}
    if screenshot:
        ide.invoke("od.hide-pad", "Chat")
        ide.invoke("od.hide-pad", "ICSharpCode.SharpDevelop.Gui.PropertyPad")
        ide.invoke("od.ilspy.search", "t:LinkedList", timeout=120)
        time.sleep(3)
        # Bring the type's page to the front; the module's page opens with the assembly.
        assert ide.invoke("od.ilspy.search-activate", 0)["success"]
        ide.invoke("od.ilspy.activate-decompiled-document")
        ide.until(lambda: view(ide)["fileName"].endswith(TYPE + ".cs") and view(ide)["textLength"], 60)
        time.sleep(4)
        ide.screenshot(ROOT / "manual" / "images" / "ilspy-chinese.png")


def main():
    failed = 0
    for name, locale, run in (("english", "en_US.UTF-8", browse),
                              ("chinese", "zh_CN.UTF-8", lambda ide: chinese(ide, "--screenshot" in sys.argv))):
        driver.LOCALE = locale
        try:
            with driver.Ide() as ide:
                run(ide)
            print("ok  ", name, flush=True)
        except Exception as error:  # report both runs
            failed += 1
            print("FAIL", name, type(error).__name__, str(error)[:500], flush=True)
    return failed


if __name__ == "__main__":
    sys.exit(main())
