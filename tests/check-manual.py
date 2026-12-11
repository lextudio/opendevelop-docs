#!/usr/bin/env python3
"""Checks the user manual against a running OpenDevelop.

  tests/check-manual.py [menus|context|shortcuts|options|first-project|debugging ...]

OPENDEVELOP_APP_PATH names the OpenDevelop executable; the default is the macOS install location. "menus" looks up every
menu command the manual and the UI framework pages name (**Build > Build Solution**); "context" looks up the right-click
commands of the Projects pad that some pages name; "shortcuts" compares the table of shortcuts.md with the menus; "options" looks
up every Tools > Options page the pages name in the .addin files of the OpenDevelop checkout beside this one (it needs no
running IDE); the others follow the steps of a page.
"""
import glob, pathlib, re, sys
import xml.etree.ElementTree as ET

import ide as driver

MANUAL = pathlib.Path(__file__).resolve().parent.parent / "manual"
ROOT = "/SharpDevelop/Workbench/MainMenu/"
MENUS = {"File": "File", "Edit": "Edit", "View": "View", "Search": "Search", "Project": "Project", "Build": "Build",
         "Test": "Test", "Debug": "Debug", "Analysis": "Analysis", "Tools": "Tools", "Window": "Window", "Help": "Help"}
PADS = "/SharpDevelop/Pads/ProjectBrowser/ContextMenu/"
# Right-click commands that a page names without a menu path.
CONTEXT = {"projects.md": ["Add > New Project", "Add > New Item", "Add > New Folder", "Add > New File", "Add > Add Existing File",
                           "Add > Add Existing Folder", "Set as StartUp Project", "Configure Startup Projects", "Edit Project File",
                           "Open Folder in Explorer", "Open Output Folder", "Open in Terminal", "Refresh", "Properties"],
           "git.md": ["Git Commit", "Git Diff", "Git Show Log"],
           "terminal.md": ["Open in Terminal"], "web-projects.md": ["Publish to Folder"],
           "several-projects.md": ["Add > New Project", "Add > Existing Project", "Add Reference"]}


def name(header):
    return str(header or "").replace("_", "").rstrip(".…").strip().lower()


def menu_names(items, prefix=()):
    for item in items:
        path = prefix + (name(item.get("header")),)
        yield path
        yield from menu_names(item.get("items") or item.get("children") or [], path)


def menu_shortcuts(items, prefix=()):
    for item in items:
        path = prefix + (name(item.get("header")),)
        if item.get("shortcut"):
            yield path, item["shortcut"]
        yield from menu_shortcuts(item.get("items") or item.get("children") or [], path)


RESOURCES = MANUAL.parent.parent / "OpenDevelop" / "data" / "resources" / "StringResources.resx"


def resource_labels():
    """The labels of OpenDevelop's own strings, for menus that exist only when a test project is open (the Test menu)."""
    if not RESOURCES.exists():
        return None
    return {name(value) for value in re.findall(r"<value>(.*?)</value>", RESOURCES.read_text(encoding="utf-8"), re.S)}


KEYS = {"OemQuestion": "/", "OemComma": "comma", "OemPeriod": "period", "Return": "Enter"}
BACKTICK = {"Ctrl+Oem3": "Ctrl and the backtick key", "Ctrl+Shift+Oem3": "Ctrl+Shift and the backtick key"}


def written(shortcut):
    """The way shortcuts.md writes a shortcut that the menu gives as text."""
    return BACKTICK.get(shortcut) or "+".join(KEYS.get(part, part) for part in shortcut.split("+"))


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
    labels = resource_labels()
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
                # The Test menu is empty until a test project is open, so its commands are looked up in the strings.
                if parts[0] == "test" and labels is not None and len(parts) == 2 and parts[1] in labels:
                    continue
                if parts not in known:
                    missing.append(f"{page.name}: {path}")
        assert not missing, "not in the menus: " + "; ".join(missing)


def context():
    with driver.Ide() as ide:
        create_console_app(ide)
        known = set()
        for node in ("SolutionNode", "ProjectNode", "FileNode", "FolderNode"):
            answer = ide.invoke("od.menu.describe-path", PADS + node)
            known.update(menu_names(answer["items"] if isinstance(answer, dict) else answer))
        missing = [f"{page}: {command}" for page, commands in CONTEXT.items() for command in commands
                   if tuple(name(part) for part in command.split(" > ")) not in known]
        assert not missing, "not in the right-click menus: " + "; ".join(missing)


def shortcuts():
    with driver.Ide() as ide:
        create_console_app(ide)
        known = {}
        for label, node in MENUS.items():
            answer = ide.invoke("od.menu.describe-path", ROOT + node)
            known.update(menu_shortcuts(answer["items"] if isinstance(answer, dict) else answer, (label.lower(),)))
        wrong, compared = [], 0
        for row in (MANUAL / "shortcuts.md").read_text().splitlines():
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            if len(cells) != 3 or "**" not in cells[1]:
                continue
            paths = [tuple(name(p) for p in path.split(" > ")) for path in re.findall(r"\*\*([^*]+ > [^*]+)\*\*", cells[1])]
            keys = [key.strip() for key in cells[2].split(",")]
            if len(paths) != 1 or len(keys) != 1 or paths[0] not in known:
                continue
            compared += 1
            if written(known[paths[0]]) != keys[0]:
                wrong.append(f"{cells[1]}: the page says {keys[0]}, the menu says {known[paths[0]]}")
        assert compared >= 30, f"only {compared} rows of shortcuts.md were compared"
        assert not wrong, "; ".join(wrong)


OPENDEVELOP = MANUAL.parent.parent / "OpenDevelop"


def option_pages():
    """The pages of the Options window as paths such as ("text editor", "general"), read from the .addin files."""
    labels = {}
    for key, value in re.findall(r'<data name="([^"]+)"[^>]*>\s*<value>(.*?)</value>', RESOURCES.read_text(encoding="utf-8"), re.S):
        labels[key] = value

    def label(text):
        found = re.match(r"\$\{res:([^}]*)\}", text or "")
        return name(labels.get(found.group(1), text) if found else text)

    pages = set()

    def walk(element, prefix):
        for panel in element.findall("OptionPanel"):
            path = prefix + (label(panel.get("label")),)
            pages.add(path)
            walk(panel, path)

    for file in glob.glob(str(OPENDEVELOP / "AddIns" / "**" / "*.addin"), recursive=True):
        if "/bin/" in file or "/obj/" in file:
            continue
        try:
            root = ET.parse(file).getroot()
        except ET.ParseError:
            continue
        for path in root.iter("Path"):
            where = path.get("name", "")
            if not where.startswith("/SharpDevelop/Dialogs/OptionsDialog"):
                continue
            # A category such as General is a folder of the AddIn tree whose pages hang below it.
            categories = {"/CodingOptions": "coding", "/TextEditorOptions": "text editor", "/ToolsOptions": "tools",
                          "/UIOptions": "general"}
            prefix = (categories[where[len("/SharpDevelop/Dialogs/OptionsDialog"):]],) if where[len("/SharpDevelop/Dialogs/OptionsDialog"):] in categories else ()
            walk(path, prefix)
    return pages


def options():
    if not RESOURCES.exists():
        raise RuntimeError("the OpenDevelop checkout is not beside this one")
    pages = option_pages()
    assert len(pages) > 30, f"only {len(pages)} option pages were found"
    missing = []
    for page in sorted([*MANUAL.glob("*.md"), *(MANUAL.parent / "ui-framework").glob("*.md")]):
        for path in re.findall(r"\*\*(Tools > Options > [^*]+)\*\*", " ".join(page.read_text().split())):
            parts = tuple(name(p) for p in path.split(" > ")[2:])
            if parts not in pages:
                missing.append(f"{page.name}: {path}")
    assert not missing, "not in the Options window: " + "; ".join(missing)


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


CHECKS = {"menus": menus, "context": context, "shortcuts": shortcuts, "options": options, "first-project": first_project, "debugging": debugging}

failed = 0
for check in sys.argv[1:] or CHECKS:
    try:
        CHECKS[check]()
        print(f"PASS {check}")
    except Exception as error:
        failed += 1
        print(f"FAIL {check}: {type(error).__name__}: {error}")
sys.exit(1 if failed else 0)
