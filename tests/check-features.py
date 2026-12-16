#!/usr/bin/env python3
"""Checks what the pages say a release can do, against a running OpenDevelop, with assertions.

  tests/check-features.py [themes|minimap|language|projects|errors|order|scopes|sdk|tasks|search|layouts|debugging|assemblies ...]

OPENDEVELOP_APP_PATH names the OpenDevelop executable; the default is the macOS install location. It runs through the
IDE's automation, so it cannot see how a window looks or whether a button is wired to its action. The scopes check
brings the IDE window to the front, so do not type while it runs.
"""
import json, os, sys, time

import ide as driver

# The new-solution check is only meaningful with workspace trust on, which test mode turns off.
os.environ["OD_WORKSPACE_TRUST"] = "1"

PROGRAM = """// a comment
class Greeter
{
    static void Main() => System.Console.WriteLine(Hello.Text);
}
"""
VSSETTINGS = """<?xml version="1.0"?><UserSettings><Category name="Environment_Group"><Category name="Environment_FontsAndColors">
<FontsAndColors Version="2.0"><Categories><Category GUID="{A27B4E24-A735-4D1D-B8E7-9716E1E3D8E0}"><Items>
<Item Name="Plain Text" Foreground="0x00DCDCDC" Background="0x001E1E1E" BoldFont="No"/>
<Item Name="Comment" Foreground="0x0000FF00" Background="0x02000000" BoldFont="No"/>
</Items></Category></Categories></FontsAndColors></Category></Category></UserSettings>
"""
VSTHEME = """<Themes><Theme Name="VsTheme" GUID="{11111111-1111-1111-1111-111111111111}">
<Category Name="Text Editor Language Service Items" GUID="{e0187991-b458-4f7e-8ca9-42c9a573b56c}">
<Color Name="Comment"><Foreground Type="CT_RAW" Source="FF123456"/></Color></Category>
<Category Name="Text Editor Text Manager Items"><Color Name="Plain Text"><Background Type="CT_RAW" Source="FFFFFFFF"/></Color>
</Category></Theme></Themes>
"""
CODE = {"name": "CodeTheme", "type": "dark", "colors": {"editor.background": "#000000"},
        "tokenColors": [{"scope": "comment", "settings": {"foreground": "#FF00FF"}}]}


def equal(actual, expected, what):
    assert actual == expected, f"{what}: expected {expected!r}, got {actual!r}"


def build(ide):
    return ide.invoke("od.build-solution", None, "rebuild", timeout=300)


def console(ide, code=PROGRAM.replace("Hello.Text", '"hi"')):
    """A console project created in the IDE, with code as its program, open in the editor."""
    folder = create(ide)
    program = folder / "Program.cs"
    program.write_text(code)
    assert ide.invoke("od.open-file", str(program))["opened"]
    return folder, program


def create(ide, project="Sample"):
    ide.invoke("od.new-solution-dialog")
    ide.until(lambda: ide.invoke("od.new-template-dialog.status").get("templateCount"), 90)
    assert ide.invoke("od.new-solution-dialog.create", "Console", project, str(ide.work), project, "")["submitted"]
    ide.until(lambda: ide.invoke("od.solution.status").get("startupProject") == project, 90)
    folder = ide.work / project / project
    ide.until(lambda: (folder / "Program.cs").exists())
    return folder


def themes(ide):
    console(ide)
    colour = lambda: ide.invoke("od.syntax-theme.color-at", 0)["foreground"]
    options = lambda: ide.invoke("od.syntax-theme.list")
    for file, content, expected, theme in (("t.vssettings", VSSETTINGS, "#00FF00", "Dark"),
                                           ("t.vstheme", VSTHEME, "#123456", "Light"),
                                           ("t.json", json.dumps(CODE), "#FF00FF", "Dark")):
        (ide.work / file).write_text(content)
        assert ide.invoke("od.syntax-theme.import", str(ide.work / file), "", True)["success"], file
        ide.invoke("od.workbench.set-theme", theme)
        ide.until(lambda: colour() == expected)
    ide.invoke("od.workbench.set-theme", "Light")
    copy = ide.invoke("od.syntax-theme.copy-current", "Copied", True)["id"]
    base = ide.until(colour)
    ide.invoke("od.syntax-theme.set-colour", copy, "Comment", "#CC6600", True)
    ide.until(lambda: colour() == "#CC6600")
    ide.invoke("od.syntax-theme.set-colour", copy, "Comment", "", False)
    ide.until(lambda: colour() == base)
    assert ide.invoke("od.syntax-theme.delete", copy)["deleted"]
    equal(options()["light"], "LightPlus", "light syntax theme after deleting the one in use")
    ide.until(lambda: colour() == "#008000")


def minimap(ide):
    console(ide)
    state = ide.invoke("od.editor.minimap")
    # Off by default from 6.0.0 RC4 (RC3 showed it); the option turns it on.
    assert not state["option"], "the minimap is shown by default"
    state = ide.until(lambda: (lambda s: s if s["visible"] else None)(ide.invoke("od.editor.minimap", True)), 30)
    assert state["option"], state
    text, map_, bar = (state[key] for key in ("textBounds", "minimapBounds", "verticalScrollBarBounds"))
    assert text["right"] <= map_["left"] and map_["right"] <= bar["left"], f"order is not text, minimap, scroll bar: {state}"


LANGUAGE = """using System;
interface IShape { double Area(int scale, string label); }
class Square : IShape
{
    public double Area(int scale, string label) => scale * 2.0;
}
class Program
{
    static void Main()
    {
        var s = new Square();
        var area = s.Area(3, "x");
        Console.WriteLine(area);
        area = area + 1;
        s.Area(
    }
}
"""


def language(ide):
    """The editor features of 6.0.0 RC4 in C#: inlay hints, highlighted occurrences, folding, parameter help, Go To symbols."""
    folder, program = console(ide, LANGUAGE)
    state = lambda: ide.invoke("od.editor.language-server")
    first = lambda text: LANGUAGE.index(text)
    hints = ide.until(lambda: state()["hints"], 90)
    for hint in (": double", "scale:", "label:"):
        assert hint in hints, f"inlay hint {hint!r} missing from {hints}"
    # The two classes with a body and Main fold, from the lines of their opening.
    equal(sorted(f["start"] for f in state()["foldings"]), [3, 7, 9], "foldings")
    ide.invoke("od.editor.type-text", "", first("var area") + 4)
    highlights = ide.until(lambda: state()["highlights"], 30)
    assert highlights >= 3, f"occurrences of 'area': {highlights}"
    call = first("s.Area(\n") + len("s.Area(")
    ide.invoke("od.editor.type-text", "", call)
    ide.invoke("od.editor.type-text", "3, ", call)
    help_ = ide.until(lambda: state()["signatures"] and state(), 30)
    equal(help_["signatures"], ["double Square.Area(int scale, string label)"], "parameter help")
    equal(help_["activeParameter"], "string label", "the bold parameter")
    # The Search menu commands, run through their classes: the editor's caret decides what they ask about.
    commands = "ICSharpCode.SharpDevelop.Editor.Commands."
    caret = lambda: (lambda view: (view["caretLine"], view["caretColumn"]))(ide.invoke("od.active-view"))
    ide.invoke("od.editor.type-text", "", first("Area(int") + 1)
    ide.invoke("od.menu.invoke", commands + "GoToImplementationCommand")
    ide.until(lambda: caret()[0] == 5, 30)  # IShape.Area to Square.Area
    ide.invoke("od.editor.type-text", "", first("var s = new") + 5)
    ide.invoke("od.menu.invoke", commands + "GoToTypeDefinitionCommand")
    ide.until(lambda: caret()[0] == 3, 30)  # the variable s to class Square
    ide.invoke("od.editor.type-text", "", first("public double Area") + len("public double ") + 1)
    ide.invoke("od.menu.invoke", commands + "FindCallersCommand")
    callers = ide.until(lambda: (lambda r: r if r.get("found") and r["count"] else None)(ide.invoke("od.search.last-results")), 30)
    assert "Find Callers" in callers["text"] and callers["matches"][0]["line"] == 12, callers
    # The server's symbols join the dialog a moment after it opens.
    entries = ide.until(lambda: ide.invoke("od.goto-dialog", "Squar")["entries"], 30)
    ide.invoke("od.goto-dialog", "", True)
    assert any(entry.startswith("Square") for entry in entries), entries


def projects(ide):
    folder, program = console(ide)
    # A solution created in the IDE is trusted: a restricted one cannot be built.
    result = build(ide)
    equal(result["result"], "Success", result["diagnostics"])
    shared = folder.parent / "Shared"
    shared.mkdir()
    msbuild = 'xmlns="http://schemas.microsoft.com/developer/msbuild/2003"'
    (shared / "Shared.shproj").write_text(f'<Project {msbuild}>\n  <Import Project="Shared.projitems" Label="Shared" />\n</Project>\n')
    (shared / "Shared.projitems").write_text(f'<Project {msbuild}>\n  <ItemGroup><Compile Include="$(MSBuildThisFileDirectory)Hello.cs" />'
                                             '</ItemGroup>\n</Project>\n')
    (shared / "Hello.cs").write_text('class Hello { public static string Text => "hi"; } // MYTAG: shared\n')
    program.write_text(PROGRAM)
    project = folder / "Sample.csproj"
    project.write_text(project.read_text().replace("</Project>", '  <Import Project="../Shared/Shared.projitems" Label="Shared" />\n</Project>'))
    solution = next(folder.parent.glob("*.sln*"))
    solution.write_text(solution.read_text().replace("</Solution>", '  <Project Path="Shared/Shared.shproj" '
                        'Type="d954291e-2a0b-460d-934e-dc6b0785db48" />\n</Solution>'))
    ide.invoke("od.close-solution")
    ide.invoke("od.open-solution", str(solution), timeout=120)
    names = [p["name"] for p in ide.invoke("od.solution-tree")["projects"]]
    assert "Shared" in names, names
    result = build(ide)
    equal(result["result"], "Success", result["diagnostics"])
    ide.invoke("od.task-list.options", "MYTAG", "")
    ide.invoke("od.task-list.reparse")
    tasks = [task["description"] for task in ide.invoke("od.task-list.entries")["tasks"]]
    assert "MYTAG: shared" in tasks, tasks


def errors(ide):
    console(ide, 'class P { static void Main() { int broken = "text"; } }\n')
    result = build(ide)
    equal(result["result"], "Error", "the build of a broken program")
    listed = ide.invoke("od.error-list.filter", "EntireSolution", "BuildOnly")["listed"]
    equal(len(listed), 1, "build errors")
    assert "CS0029" in listed[0]["description"], listed


def order(ide):
    """The Error List toolbar and the Search menu keep their stated order while the error count changes."""
    folder, program = console(ide)

    def toolbar(count):
        def laid_out():
            state = ide.invoke("od.error-list.toolbar")
            items = [item for item in state.get("items", []) if item["kind"] != "Separator"]
            if items and all(item["right"] > item["left"] for item in items):
                return sorted(items, key=lambda item: item["left"])
        items = ide.until(laid_out)
        equal([item["kind"] for item in items], ["Scope", "Errors", "Warnings", "Messages", "Source"], "Error List toolbar")
        ide.until(lambda: laid_out()[1]["text"].startswith(f"{count} "))

    toolbar(0)
    program.write_text('class P { static void Main() { int broken = "text"; } }\n')
    equal(build(ide)["result"], "Error", "the build of a broken program")
    # The program is open, but its change on disk is not reloaded while the window is inactive: only the build sees it.
    toolbar(1)
    menu = ide.invoke("od.menu.describe-path", "/SharpDevelop/Workbench/MainMenu/Search")["items"]
    headers = [item.get("header") for item in menu]
    stated = ["_Go To...", "_Goto Definition", "_Find references", "_Rename", "Goto _Matching Brace"]
    equal([header for header in headers if header in stated], stated, "Search menu")


def scopes(ide):
    """The Error List scopes, for a file opened through a symbolic link, and the reload of a change made on disk."""
    folder, _ = console(ide)
    opened = folder / "Opened.cs"
    opened.write_text('class Opened { static int Number() => "text"; }\n')
    (folder / "Closed.cs").write_text("class Closed { static string Text() => 42; }\n")
    path = str(opened)
    if sys.platform == "darwin" and path.startswith("/private/var/"):
        # Opened as /var/..., while the build reports /private/var/...
        path = path[len("/private"):]
    assert ide.invoke("od.open-file", path)["opened"]
    equal(build(ide)["result"], "Error", "the build of a broken program")

    def files(scope, source):
        listed = ide.invoke("od.error-list.filter", scope, source)["listed"]
        return {os.path.basename(task["file"] or "") for task in listed}

    ide.until(lambda: files("EntireSolution", "BuildOnly") == {"Opened.cs", "Closed.cs"})
    equal(files("OpenDocuments", "BuildOnly"), {"Opened.cs"}, "errors of open documents")
    equal(files("CurrentDocument", "BuildAndLiveAnalysis"), {"Opened.cs"}, "errors of the current document")
    ide.until(lambda: files("EntireSolution", "LiveAnalysisOnly") == {"Opened.cs"}, 120)
    opened.write_text("class Opened { }\n")

    def reloaded():
        # The IDE reloads a changed file when its window is activated; the file system can report the change after that.
        ide.invoke("od.activate")
        return not files("EntireSolution", "LiveAnalysisOnly")

    ide.until(reloaded, 120)


def sdk(ide):
    """With no SDK selected in Options, the SDK the IDE reports is the one the build ran."""
    folder, _ = console(ide)
    project = folder / "Sample.csproj"
    project.write_text(project.read_text().replace("</Project>", '  <Target Name="RecordSdk" AfterTargets="Build">'
        '<WriteLinesToFile File="$(MSBuildProjectDirectory)/sdk-used.txt" Lines="$(MSBuildExtensionsPath)" '
        'Overwrite="true" /></Target>\n</Project>'))
    ide.invoke("od.close-solution")
    ide.invoke("od.open-solution", str(next(folder.parent.glob("*.sln*"))), timeout=120)
    equal(build(ide)["result"], "Success", "the build")
    listed = ide.invoke("od.sdk.list")
    assert not listed.get("selectedRootPath"), f"an SDK is selected in Options: {listed}"
    used = os.path.realpath(os.path.join((folder / "sdk-used.txt").read_text().strip(), "..", ".."))
    equal(os.path.realpath(listed["effective"]["RootPath"]), used, "SDK root")


def tasks(ide):
    """The Task List: which comments it lists, its tokens and scopes, and a comment typed in the editor."""
    folder, program = console(ide)
    program.write_text('// TODO: one\n//HACK two\n/* FIXME: three */\n// not a TODO: in the middle\n'
                       'class P { static void Main() { var s = "TODO: in a string"; } }\n')
    (folder / "Other.cs").write_text("// UNDONE: four\nclass Other { }\n")

    def listed(scope):
        ide.invoke("od.task-list.scope", scope)
        ide.invoke("od.task-list.reparse")
        return sorted(task["description"].strip(" */") for task in ide.invoke("od.task-list.entries")["tasks"])

    ide.invoke("od.open-file", str(program))
    ide.invoke("od.activate")
    ide.invoke("od.show-pad", "Task List")
    solution, current = 0, 3
    # A /* */ comment, a tag in the middle of a comment and one in a string are not listed.
    in_program = ["HACK two", "TODO: one"]
    ide.until(lambda: listed(current) == in_program)
    ide.until(lambda: listed(solution) == sorted(in_program + ["UNDONE: four"]))
    ide.invoke("od.task-list.tokens", json.dumps({"HACK": False}))
    ide.until(lambda: "HACK two" not in listed(current))
    ide.invoke("od.task-list.tokens", json.dumps({"HACK": True}))
    ide.invoke("od.editor.type-text", "// NOTE: typed\n", 0)
    # The list follows the editor by itself; od.task-list.reparse reads the files on disk, which do not have the line yet.
    ide.until(lambda: "NOTE: typed" in json.dumps(ide.invoke("od.task-list.entries")))


def search(ide):
    """Find in files with its options, and Replace."""
    folder, program = console(ide)
    words = folder / "Words.cs"
    words.write_text("// Percent percent PercentX a.b a1b\n")
    ide.invoke("od.open-file", str(words))

    def count(pattern, case=False, word=False, regex=False):
        result = ide.invoke("od.search.find", pattern, "current-document", case, word, regex)
        assert result["success"], result
        return result["matchCount"]

    equal(count("Percent"), 3, "matches")
    equal(count("Percent", case=True), 2, "matches with Match case")
    equal(count("Percent", word=True), 2, "matches of the whole word")
    equal(count("a.b"), 1, "matches of a.b as text")
    equal(count("a.b", regex=True), 2, "matches of a.b as a regular expression")
    replaced = ide.invoke("od.search.replace", "Percent", "Ratio", "current-document", True, True)
    equal(replaced["replacedCount"], 1, "replaced")
    ide.invoke("od.file.save-all")
    ide.until(lambda: words.read_text() == "// Ratio percent PercentX a.b a1b\n")


def layouts(ide):
    """Window layouts: save, apply, rename and delete."""
    console(ide)

    def layout(*arguments):
        return ide.invoke("od.layout.saved", *arguments)

    def names():
        return json.dumps(layout())

    layout("save", "Mine")
    assert "Mine" in names(), names()
    layout("apply-documents-only")
    layout("apply", "Mine")
    layout("rename", "Mine", "Renamed")
    assert "Renamed" in names() and '"Mine"' not in names(), names()
    layout("delete", "Renamed")
    assert "Renamed" not in names(), names()


def debugging(ide):
    """A breakpoint stops the program, the locals are right, a step moves on and Stop ends the session."""
    folder, program = console(ide)
    program.write_text("int total = 0;\nfor (int i = 1; i <= 3; i++)\n{\n    total += i;\n}\n"
                       "System.Console.WriteLine(total);\n")
    equal(build(ide)["result"], "Success", "the build")
    ide.invoke("od.debug.set-breakpoint", str(program), 4)
    started = ide.invoke("od.debug.start", None, True, 90, timeout=150)
    location = ide.until(lambda: ide.invoke("od.debug.location").get("currentLine") == 4 and ide.invoke("od.debug.location"), 90)
    assert location, started
    assert '"total"' in json.dumps(ide.invoke("od.debug.locals")), ide.invoke("od.debug.locals")
    equal(ide.invoke("od.debug.evaluate", "i + 10").get("Value"), "11", "i + 10 at the first stop")
    ide.invoke("od.debug.step-over", timeout=90)
    equal(ide.invoke("od.debug.evaluate", "total").get("Value"), "1", "total after one step")
    ide.invoke("od.debug.stop")


def assemblies(ide):
    """The assembly browser opens a built assembly and finds a type in it."""
    folder, program = console(ide)
    program.write_text("class Findable { static void Main() { } }\n")
    equal(build(ide)["result"], "Success", "the build")
    assembly = next(folder.glob("bin/Debug/*/Sample.dll"))
    ide.invoke("od.ilspy.open-assembly", str(assembly), timeout=120)
    ide.until(lambda: "Sample" in json.dumps(ide.invoke("od.ilspy.status")), 90)
    ide.until(lambda: "Findable" in json.dumps(ide.invoke("od.ilspy.search", "Findable", timeout=120)), 90)


CHECKS = {"themes": themes, "minimap": minimap, "language": language, "projects": projects, "errors": errors, "order": order,
          "scopes": scopes, "sdk": sdk, "tasks": tasks,
          "search": search, "layouts": layouts, "debugging": debugging, "assemblies": assemblies}


def main():
    failed = []
    for check in sys.argv[1:] or CHECKS:
        try:
            with driver.Ide() as ide:
                CHECKS[check](ide)
            print(f"ok    {check}")
        except Exception as error:
            print(f"FAIL  {check}: {type(error).__name__}: {str(error)[:400]}")
            failed.append(check)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
