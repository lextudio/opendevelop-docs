#!/usr/bin/env python3
"""Checks what the pages say a release can do, against a running OpenDevelop, with assertions.

  tests/check-features.py [themes|minimap|language|overloads|visual_basic|html|project_files|multi_target|first_open|projects|errors|order|scopes|sdk|tasks|search|layouts|debugging|assemblies|startup_projects|xml_format|android_sdk|translator|chat ...]

OPENDEVELOP_APP_PATH names the OpenDevelop executable; the default is the macOS install location. It runs through the
IDE's automation, so it cannot see how a window looks or whether a button is wired to its action. The scopes check
brings the IDE window to the front, so do not type while it runs.
"""
import json, os, pathlib, re, shutil, subprocess, sys, time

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


OVERLOADS = """using System;
class Calc
{
    public int Add(int a, int b) => a + b;
    public double Add(double a, double b, double c) => a + b + c;
}
class Program
{
    static void Main()
    {
        var c = new Calc();
        var r = c.Add(1, 2);
        Console.WriteLine(r);
    }
}
"""


def overloads(ide):
    """Typing ( opens parameter help with every overload, and Find Called Functions lists what a method calls."""
    folder, program = console(ide, OVERLOADS)
    ide.until(lambda: ide.invoke("od.editor.language-server")["hints"], 90)
    ide.invoke("od.editor.type-text", "c.Add(", OVERLOADS.index("Console.WriteLine"))
    signatures = ide.until(lambda: ide.invoke("od.editor.language-server")["signatures"], 30)
    equal(signatures, ["int Calc.Add(int a, int b)", "double Calc.Add(double a, double b, double c)"], "the overloads")
    ide.invoke("od.editor.type-text", "", OVERLOADS.index("static void Main") + len("static void ") + 1)
    ide.invoke("od.menu.invoke", "ICSharpCode.SharpDevelop.Editor.Commands.FindCalleesCommand")
    called = ide.until(lambda: (lambda r: r if r.get("found") and r["count"] else None)(ide.invoke("od.search.last-results")), 30)
    assert "Find Called Functions" in called["text"] and "Program.Main" in called["text"], called


VISUAL_BASIC = """Module Program
    Sub Main()
        Dim name As String = "hello"
        Console.WriteLine(name.Len)
        Dim x As Integer = "text"
    End Sub
End Module
"""


def visual_basic(ide):
    """Completion, hover, quick fixes and problems in a Visual Basic project (RC4 added the first three)."""
    folder = create(ide)
    solution = next(folder.parent.glob("*.sln*"))
    # A solution that was created in the IDE is trusted, so the same folder is turned into a Visual Basic project.
    ide.invoke("od.close-solution")
    (folder / "Sample.csproj").unlink()
    (folder / "Program.cs").unlink()
    (folder / "Sample.vbproj").write_text('<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType>'
                                          '<TargetFramework>net10.0</TargetFramework><RootNamespace>Sample</RootNamespace></PropertyGroup></Project>')
    (folder / "Program.vb").write_text(VISUAL_BASIC)
    solution.write_text(solution.read_text().replace("Sample.csproj", "Sample.vbproj"))
    assert ide.invoke("od.open-solution", str(solution), timeout=120)["success"]
    result = ide.until(lambda: build(ide), 120)
    assert any(d["errorCode"] == "BC30456" for d in result["diagnostics"]), result["diagnostics"]
    path = str(folder / "Program.vb")
    assert ide.invoke("od.open-file", path)["opened"]
    column = VISUAL_BASIC.splitlines()[3].index("name.Len") + len("name.Len") + 1
    completions = ide.until(lambda: ide.invoke("od.completions", path, 4, column).get("items"), 90)
    assert "Chars" in [item["displayText"] for item in completions], completions[:5]
    equal(ide.until(lambda: ide.invoke("od.quick-info", path, 3, 13).get("text")), "(local variable) name As String", "the hover text")
    actions = ide.invoke("od.code-actions", path, 5, 9, 5, 30)
    assert actions["count"] > 0, actions
    tags = ide.until(lambda: ide.invoke("od.editor.error-tags")["tags"], 60)
    assert any("BC30456" in tag["toolTip"] for tag in tags), tags
    # The first RC4 build also marked Console as not declared (BC30451), which the build never reported.
    time.sleep(10)
    tags = ide.invoke("od.editor.error-tags")["tags"]
    assert not any("BC30451" in tag["toolTip"] for tag in tags), tags


HTML = """<!DOCTYPE html>
<html>
<head><title>t</title></head>
<body>
<div id="a"><p>Hello</p>
<a href="other.html">link</a>
<img src="x.png">
</div>
</body>
</html>
"""
HTML_SERVER = os.environ.get("OD_HTML_LSP_BIN") or shutil.which("vscode-html-language-server")


def html(ide):
    """What the HTML language server (npm: vscode-langservers-extracted) gives in the editor. Skipped without the server."""
    if not HTML_SERVER:
        print("skip  html: vscode-html-language-server was not found")
        return
    folder, _ = console(ide)
    page = folder / "index.html"
    page.write_text(HTML)
    assert ide.invoke("od.open-file", str(page))["opened"]
    state = ide.until(lambda: (lambda s: s if s["links"] else None)(ide.invoke("od.editor.language-server")), 90)
    equal(state["links"], ["other.html", "x.png"], "the document links")
    assert len(state["foldings"]) >= 3, state["foldings"]
    ide.invoke("od.editor.type-text", "", HTML.index("<div") + 2)
    assert ide.until(lambda: ide.invoke("od.editor.language-server")["highlights"] == 2, 30), "the two tags of div are not both marked"
    assert "div element" in ide.until(lambda: ide.invoke("od.quick-info", str(page), 5, 3).get("text"), 30), "hover"
    edits = ide.invoke("od.format", str(page))["edits"]
    assert "\t<title>t</title>" in edits[0]["newText"], edits
    ide.invoke("od.editor.type-text", "<", HTML.index("<a href"))
    assert ide.until(lambda: ide.invoke("od.editor.completion-status")["open"], 30), "no completion list after <"


def project_files(ide):
    """Dockerfile and Containerfile are files of a project (RC4); other files without an extension are not."""
    folder, _ = console(ide)
    solution = next(folder.parent.glob("*.sln*"))
    ide.invoke("od.show-pad", "Projects")
    in_pad = lambda name: ide.invoke("od.project-browser.node", "File", name)["found"]
    ide.until(lambda: in_pad("Program"), 60)
    for name in ("Dockerfile", "Containerfile", "README", "Makefile"):
        (folder / name).write_text("FROM alpine\n")
    # The pad does not watch the folder: Refresh in the menu of the project shows the new file.
    time.sleep(5)
    assert not in_pad("Dockerfile"), "the pad showed the new file without Refresh"
    assert ide.invoke("od.project-browser.invoke-context-menu", "Project", "Refresh")["started"]
    ide.until(lambda: in_pad("Dockerfile") and in_pad("Containerfile"), 60)
    names = lambda: [pathlib.Path(f).name for f in ide.invoke("od.solution-tree")["projects"][0]["files"]]
    # Once as the loaded project lists them, and once after the solution is opened again.
    for step in ("loaded", "reopened"):
        files = ide.until(names, 60)
        assert {"Dockerfile", "Containerfile"} <= set(files), (step, files)
        assert not {"README", "Makefile"} & set(files), (step, files)
        if step == "loaded":
            ide.invoke("od.close-solution")
            assert ide.invoke("od.open-solution", str(solution), timeout=120)["success"]


def multi_target(ide):
    """A project with several target frameworks has no errors in the editor that the build does not have."""
    folder, program = console(ide)
    project = folder / "Sample.csproj"
    text, count = re.subn(r"<TargetFramework>[^<]*</TargetFramework>", "<TargetFrameworks>net10.0;net11.0</TargetFrameworks>", project.read_text())
    assert count == 1, project.read_text()
    solution = next(folder.parent.glob("*.sln*"))
    ide.invoke("od.close-solution")
    project.write_text(text)
    assert ide.invoke("od.open-solution", str(solution), timeout=120)["success"]
    equal(ide.until(lambda: build(ide), 180)["result"], "Success", "the build of both frameworks")
    assert ide.invoke("od.open-file", str(program))["opened"]
    ide.until(lambda: ide.invoke("od.editor.language-server")["foldings"], 90)
    time.sleep(10)
    equal(ide.invoke("od.editor.error-tags")["tags"], [], "errors in the editor")


CSHARP_FIRST = """using System;
using System.Collections.Generic;
class Program
{
    static void Main()
    {
        var names = new List<string> { "a" };
        Console.WriteLine(names.Count);
        int wrong = "text";
    }
}
"""
VB_FIRST = """Imports System
Imports System.Collections.Generic
Module Program
    Sub Main()
        Dim names As New List(Of String)
        Console.WriteLine(names.Count)
        Console.WriteLine(names.Missing)
    End Sub
End Module
"""


def only_the_real_error(ide, path, code):
    """Every error mark in the first 20 seconds after a file opens is the deliberate one, and that one appears."""
    assert ide.invoke("od.open-file", str(path))["opened"]
    seen, end = set(), time.time() + 20
    while time.time() < end:
        seen |= {tag["toolTip"] for tag in ide.invoke("od.editor.error-tags")["tags"]}
        time.sleep(0.3)
    assert seen and all(code in tip for tip in seen), f"{path.name}: expected only {code}, saw {sorted(seen)}"


def first_open(ide):
    """No false errors right after opening: a C# and a Visual Basic project that were never restored, and loose files."""
    folder = create(ide)
    solution = next(folder.parent.glob("*.sln*"))
    for language, project, file, source, code in (("C#", "Sample.csproj", "Program.cs", CSHARP_FIRST, "CS0029"),
                                                  ("Visual Basic", "Sample.vbproj", "Program.vb", VB_FIRST, "BC30456")):
        ide.invoke("od.close-solution")
        for generated in ("bin", "obj"):
            shutil.rmtree(folder / generated, ignore_errors=True)
        if language == "Visual Basic":
            (folder / "Sample.csproj").unlink()
            (folder / "Program.cs").unlink()
            (folder / project).write_text('<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType>'
                                          '<TargetFramework>net10.0</TargetFramework></PropertyGroup></Project>')
            solution.write_text(solution.read_text().replace("Sample.csproj", project))
        (folder / file).write_text(source)
        assert ide.invoke("od.open-solution", str(solution), timeout=120)["success"]
        only_the_real_error(ide, folder / file, code)
    ide.invoke("od.close-solution")
    for name, source, code in (("Loose.cs", CSHARP_FIRST, "CS0029"), ("Loose.vb", VB_FIRST, "BC30456")):
        (ide.work / name).write_text(source)
        only_the_real_error(ide, ide.work / name, code)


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


def add_project(ide, folder, name, files):
    """Writes a second project beside the one the IDE made, adds it to the solution and opens that again."""
    other = folder.parent / name
    other.mkdir()
    for file, text in files.items():
        (other / file).write_text(text)
    solution = next(folder.parent.glob("*.sln*"))
    project = next(file for file in files if file.endswith(".csproj"))
    solution.write_text(solution.read_text().replace("</Solution>", f'  <Project Path="{name}/{project}" />\n</Solution>'))
    ide.invoke("od.close-solution")
    ide.invoke("od.open-solution", str(solution), timeout=120)
    ide.until(lambda: name in json.dumps(ide.invoke("od.solution-tree")), 90)
    return other


def startup_projects(ide):
    """F5 debugs every project set to Start, the toolbar list chooses one of them, and Stop ends all (RC5)."""
    # Each says which process it is and then works until it is ended.
    service = ('System.IO.File.WriteAllText(System.IO.Path.Combine(System.AppContext.BaseDirectory, "pid"),\n'
               '    System.Environment.ProcessId.ToString());\n'
               'while (true)\n{\n    System.Threading.Thread.Sleep(200);\n}\n')
    folder, program = console(ide, service)
    project = (folder / "Sample.csproj").read_text()
    other = add_project(ide, folder, "Second", {"Second.csproj": project, "Program.cs": service})
    equal(build(ide)["result"], "Success", "the build")
    assert ide.invoke("od.solution.set-startup-projects", "Sample=Start;Second=Start")["success"]
    for source in (program, other / "Program.cs"):
        ide.invoke("od.debug.set-breakpoint", str(source), 5)
    menu = "/SharpDevelop/Workbench/MainMenu/Debug"
    started = ide.invoke("od.menu.invoke-path", menu, "Run", timeout=180)
    assert started["ran"], started

    def stopped():
        items = ide.invoke("od.debug.pad-snapshot", "ProcessesPad")["items"]
        return len(items) == 2 and all(item["IsStopped"] for item in items) and items
    try:
        items = ide.until(stopped, 120)
        listed = ide.invoke("od.debug.process-list")
        assert listed["visible"] and len(listed["items"]) == 2, listed
        for item in items:
            chosen = ide.invoke("od.debug.select-process", int(item["ID"]))
            equal(chosen["current"], int(item["ID"]), "the chosen process")
    finally:
        ide.invoke("od.menu.invoke-path", menu, "Stop")
    ide.until(lambda: not ide.invoke("od.debug.service-info")["isDebugging"], 30)


def xml_format(ide):
    """Reformat works in a project file and leaves a file that is not well-formed alone (RC5)."""
    folder, program = console(ide)
    for name, text in (("good.xml", '<a>\n<b x="1">\n<!-- kept -->\n</b>\n</a>\n'), ("bad.xml", "<a>\n<b>\n</a>\n")):
        path = folder / name
        path.write_text(text)
        assert ide.invoke("od.open-file", str(path))["opened"]
        result = ide.invoke("od.editor.context-menu", str(path), 1, 1, "Reformat")
        assert result.get("success", True), result
        save = ("od.menu.invoke-path", "/SharpDevelop/Workbench/MainMenu/File", "Save")
        if name == "good.xml":
            ide.until(lambda: ide.invoke("od.active-view")["textPreview"] != text, 20)
            ide.invoke(*save)
            lines = ide.until(lambda: path.read_text() != text and path.read_text().splitlines(), 20)
            assert lines[1].startswith((" ", "\t")) and "<!-- kept -->" in lines[2], lines
        else:
            time.sleep(3)
            equal(ide.invoke("od.active-view")["textPreview"], text, "a file that is not well-formed")
            ide.invoke(*save)
            equal(path.read_text(), text, "a file that is not well-formed")
            listed = ide.invoke("od.error-list.filter", "EntireSolution", "BuildAndLiveAnalysis")
            print("      reported:", json.dumps(listed["listed"])[:300])


def android_sdk(ide):
    """An Android project builds in the IDE with no SDK setting anywhere (RC5). Needs the Android workload and SDK."""
    folder, program = console(ide)
    template = ide.work / "droid"
    subprocess.run(["/usr/local/share/dotnet/dotnet", "new", "android", "-n", "Droid", "-o", str(template)],
                   check=True, capture_output=True)
    other = folder.parent / "Droid"
    shutil.copytree(template, other)
    solution = next(folder.parent.glob("*.sln*"))
    solution.write_text(solution.read_text().replace("</Solution>", '  <Project Path="Droid/Droid.csproj" />\n</Solution>'))
    ide.invoke("od.close-solution")
    ide.invoke("od.open-solution", str(solution), timeout=120)
    ide.until(lambda: "Droid" in json.dumps(ide.invoke("od.solution-tree")), 90)
    result = ide.invoke("od.build-solution", None, "rebuild", timeout=600)
    equal(result["result"], "Success", result["diagnostics"])
    built = [str(p.relative_to(other)) for p in other.glob("bin/**/*") if p.suffix in (".apk", ".dll", ".aab")]
    assert any(p.endswith("Droid.dll") for p in built), (result, built)
    print("      built:", [p for p in built if "Droid" in p])


def translator(ide):
    """The Translator opens a culture .resx, reports a lost placeholder and plans a translation without running it (RC5)."""
    def resx(entries):
        data = "".join(f'<data name="{name}" xml:space="preserve"><value>{value}</value></data>\n' for name, value in entries)
        return f'<?xml version="1.0" encoding="utf-8"?>\n<root>\n{data}</root>\n'
    (ide.work / "Text.resx").write_text(resx((("Hello", "Hello {0}"), ("Bye", "Goodbye"))))
    french = ide.work / "Text.fr.resx"
    french.write_text(resx((("Hello", "Bonjour"),)))
    assert ide.invoke("od.open-file", str(french))["opened"]
    status = ide.until(lambda: (lambda r: r if r.get("total") == 2 else None)(ide.invoke("od.translator.status")), 60)
    equal((status["untranslated"], status["problems"]), (1, 1), "untranslated and problems")
    assert "MissingPlaceholder {0}" in status["rows"][0]["problems"], status["rows"]
    # Without run=true nothing is sent to an agent.
    plan = ide.invoke("od.translator.translate")
    assert plan["available"] and plan["planned"]["entries"] == 1, plan


def chat(ide):
    """Chat and its AI completion source are part of the IDE (RC5). Nothing is sent to an agent."""
    console(ide)
    view = ide.invoke("od.menu.describe-path", "/SharpDevelop/Workbench/MainMenu/View")["items"]
    assert "Chat" in [item["header"] for item in view], view
    sources = ide.until(lambda: ide.invoke("od.inline-completion.sources").get("sources"), 60)
    assert [s for s in sources if s["displayName"] == "Chat agent" and s["applies"]], sources


CHECKS = {"themes": themes, "minimap": minimap, "language": language, "overloads": overloads, "visual_basic": visual_basic,
          "html": html, "project_files": project_files, "multi_target": multi_target, "first_open": first_open, "projects": projects, "errors": errors, "order": order,
          "scopes": scopes, "sdk": sdk, "tasks": tasks,
          "search": search, "layouts": layouts, "debugging": debugging, "assemblies": assemblies,
          "startup_projects": startup_projects, "xml_format": xml_format,
          "android_sdk": android_sdk,
          "translator": translator, "chat": chat}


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
