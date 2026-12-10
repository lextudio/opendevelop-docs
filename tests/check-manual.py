#!/usr/bin/env python3
"""Checks the user manual against a running OpenDevelop.

  tests/check-manual.py [menus|first-project|debugging ...]

OPENDEVELOP_APP_PATH names the OpenDevelop executable; the default is the macOS install location. "menus" looks up every
menu command the manual and the UI framework pages name (**Build > Build Solution**); the others follow the steps of a page.
"""
import pathlib, re, sys

import ide as driver

MANUAL = pathlib.Path(__file__).resolve().parent.parent / "manual"
ROOT = "/SharpDevelop/Workbench/MainMenu/"
MENUS = {"File": "File", "Edit": "Edit", "View": "View", "Search": "Search", "Project": "Project", "Build": "Build",
         "Debug": "Debug", "Analysis": "Analysis", "Tools": "Tools", "Window": "Window", "Help": "Help"}


def name(header):
    return str(header or "").replace("_", "").rstrip(".…").strip().lower()


def menu_names(items, prefix=()):
    for item in items:
        path = prefix + (name(item.get("header")),)
        yield path
        yield from menu_names(item.get("items") or item.get("children") or [], path)


def create_console_app(ide, project="HelloWorld"):
    """Follows "Your first project" in the New Project window."""
    ide.invoke("od.new-solution-dialog")
    ide.until(lambda: ide.invoke("od.new-template-dialog.status").get("templateCount"), 90)
    assert ide.invoke("od.new-solution-dialog.create", "Console App", project, str(ide.work), project)["submitted"]
    ide.until(lambda: ide.invoke("od.solution.status").get("startupProject") == project, 90)
    folder = ide.work / project / project
    ide.until(lambda: (folder / "Program.cs").exists())
    return folder


def build(ide):
    result = ide.invoke("od.build-solution", None, "rebuild", timeout=300)
    assert result["success"], result["diagnostics"]


def locals_of(ide):
    return {variable["Name"]: variable["Value"] for variable in ide.invoke("od.debug.locals")}


def menus():
    with driver.Ide() as ide:
        create_console_app(ide)
        known = set()
        for label, node in MENUS.items():
            answer = ide.invoke("od.menu.describe-path", ROOT + node)
            known.update(menu_names(answer["items"] if isinstance(answer, dict) else answer, (label.lower(),)))
        missing = []
        for page in sorted([*MANUAL.glob("*.md"), *(MANUAL.parent / "ui-framework").glob("*.md")]):
            for path in re.findall(r"\*\*([^*]+ > [^*]+)\*\*", " ".join(page.read_text().split())):
                parts = tuple(name(p) for p in path.split(" > "))
                if parts[0].capitalize() not in MENUS:
                    continue
                # What follows "Tools > Options" is a page of the Options window, not a menu item.
                if parts[:2] == ("tools", "options"):
                    parts = parts[:2]
                if parts not in known:
                    missing.append(f"{page.name}: {path}")
        assert not missing, "not in the menus: " + "; ".join(missing)


def first_project():
    with driver.Ide() as ide:
        folder = create_console_app(ide)
        build(ide)
        assert (folder / "bin" / "Debug").is_dir()


def debugging():
    with driver.Ide() as ide:
        file = create_console_app(ide) / "Program.cs"
        page = (MANUAL / "debugging.md").read_text()
        file.write_text(re.search(r"```csharp\n(.*?)```", page, re.S).group(1))
        build(ide)
        assert ide.invoke("od.open-file", str(file))["opened"]
        assert ide.invoke("od.debug.set-breakpoint", str(file), 4)["lines"] == [4]
        state = ide.invoke("od.debug.start", None, True, 60, timeout=120)
        assert state["stopped"] and state["currentLine"] == 4, state
        variables = locals_of(ide)
        assert variables.get("total") == "0" and variables.get("i") == "1", variables
        ide.invoke("od.debug.step-over")
        ide.until(lambda: locals_of(ide).get("total") == "1")
        ide.invoke("od.debug.stop")


CHECKS = {"menus": menus, "first-project": first_project, "debugging": debugging}

failed = 0
for check in sys.argv[1:] or CHECKS:
    try:
        CHECKS[check]()
        print(f"PASS {check}")
    except Exception as error:
        failed += 1
        print(f"FAIL {check}: {type(error).__name__}: {error}")
sys.exit(1 if failed else 0)
