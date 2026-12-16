#!/usr/bin/env python3
"""Takes the screenshots of the manual and the UI framework pages in a running OpenDevelop, and checks steps on the way.

  tests/take-screenshots.py [manual|first-program|migrating-wpf|migrating-winforms ...]

OPENDEVELOP_APP_PATH names the OpenDevelop executable, which needs DevFlow 0.3.2 or newer (OpenDevelop 6.0.0). The pictures
replace the ones in the images folders. The screen must not be locked. If your NuGet cache has locally built LibreWPF packages,
set NUGET_PACKAGES to an empty folder: they can have the same version as the ones on nuget.org.
"""
import json, pathlib, re, shutil, subprocess, sys, time, urllib.request

import ide as driver

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMAGES = ROOT / "ui-framework" / "images"
MANUAL = ROOT / "manual" / "images"
LIBREWPF = "LibreWPF.Sdk/0.1.0-preview.69"
LIBREWINFORMS = "LibreWinForms.Sdk/0.1.0-preview.69"


def create(ide, template, name, *framework):
    """Creates a project in the New Project window."""
    ide.invoke("od.new-solution-dialog")
    ide.until(lambda: ide.invoke("od.new-template-dialog.status").get("templateCount"), 90)
    assert ide.invoke("od.new-solution-dialog.create", template, name, str(ide.work), name, *framework)["submitted"]
    ide.until(lambda: ide.invoke("od.solution.status").get("startupProject") == name, 90)
    return ide.work / name / name


def open_sample(ide, name):
    folder = ide.work / name
    shutil.copytree(ROOT / "ui-framework" / "samples" / name, folder, ignore=shutil.ignore_patterns("bin", "obj", ".od"))
    assert ide.invoke("od.open-solution", str(folder / f"{name}.csproj"), timeout=180)["success"]
    ide.until(lambda: ide.invoke("od.project-browser.select", "Project", name).get("success"))
    return folder


def replace(ide, file, *changes):
    """Edits a file in the editor and saves it, which makes the IDE load the project again."""
    ide.invoke("od.open-file", str(file))
    time.sleep(3)
    for old, new in changes:
        assert ide.invoke("od.search.replace", old, new, "current-document", True)["replacedCount"] == 1, old
    ide.invoke("od.file.save-all")
    time.sleep(8)


def build(ide):
    """Uses the menu command, because only it fills the Error List pad, and waits for the end of the build."""
    def finished():
        return (ide.work / "ide.log").read_text(errors="replace").count("build/build-finished")
    before = finished()
    ide.invoke("od.menu.invoke", "ICSharpCode.SharpDevelop.Project.Commands.Build", timeout=300)
    ide.until(lambda: finished() > before, 300)
    time.sleep(3)


def errors(ide):
    return {task["description"] for task in ide.invoke("od.error-list")["tasks"] if task["type"] == "Error"}


def design(ide, file, action):
    ide.invoke("od.open-file", str(file))
    assert ide.invoke(action)["success"]
    time.sleep(3)
    return ide.invoke("od.designer-canvas.status")


def wait_for_design(ide, backend):
    ide.until(lambda: f"Rendered by {backend}" in ide.invoke("od.designer-canvas.status")["statusText"], 120)
    time.sleep(3)


def hide_pads(ide):
    """Gives the whole window to the editor, so that a designer shows all of its window."""
    assert ide.invoke("od.layout.hide-tool-panes")["success"]
    time.sleep(3)


def no_error_marks(ide, file):
    """After a build the editor must not mark errors that the build does not have."""
    ide.invoke("od.open-file", str(file))
    ide.until(lambda: ide.invoke("od.editor.error-tags")["count"] == 0)


def manual():
    with driver.Ide() as ide:
        file = create(ide, "Console App", "HelloWorld") / "Program.cs"
        ide.until(file.exists)
        ide.invoke("od.open-file", str(file))
        build(ide)
        no_error_marks(ide, file)
        ide.invoke("od.show-pad", "Projects")
        time.sleep(3)
        ide.screenshot(MANUAL / "first-project.png")

        original = file.read_text()
        replace(ide, file, ('"Hello, World!"', "greeting"))
        build(ide)
        ide.until(lambda: errors(ide))
        ide.invoke("od.show-pad", "ICSharpCode.SharpDevelop.Gui.ErrorListPad")
        time.sleep(3)
        ide.screenshot(MANUAL / "error-list.png")
        replace(ide, file, ("greeting", '"Hello, World!"'))
        assert file.read_text() == original

        assert ide.invoke("od.file.set-caret-offset", str(file), len(original.rstrip()))["success"]
        ide.invoke("od.editor.type-text", "\nConsole.Wri")
        ide.until(lambda: ide.invoke("od.editor.completion-status")["open"])
        time.sleep(3)
        ide.window_screenshot(MANUAL / "completion.png", "SharpDevelopCompletionWindow")

    with driver.Ide() as ide:
        file = create(ide, "Console App", "HelloWorld") / "Program.cs"
        ide.until(file.exists)
        file.write_text(re.search(r"```csharp\n(.*?)```", (ROOT / "manual" / "debugging.md").read_text(), re.S).group(1))
        build(ide)
        ide.invoke("od.open-file", str(file))
        assert ide.invoke("od.debug.set-breakpoint", str(file), 4)["lines"] == [4]
        assert ide.invoke("od.debug.start", None, True, 60, timeout=120)["stopped"]
        ide.invoke("od.show-pad", "Local variables")
        time.sleep(3)
        ide.screenshot(MANUAL / "debugging.png")
        ide.invoke("od.debug.stop")


def runs(ide):
    assert ide.invoke("od.run-project")["success"]
    time.sleep(8)
    assert ide.invoke("od.run-status")["running"], ide.invoke("od.run-output")["text"]
    ide.invoke("od.stop-project")


def first_program():
    with driver.Ide() as ide:
        folder = create(ide, "WPF Application", "HelloWpf", "net10.0")
        replace(ide, folder / "HelloWpf.csproj", ("Microsoft.NET.Sdk", LIBREWPF))
        replace(ide, folder / "MainWindow.xaml", ('Height="450" Width="800"', 'Height="200" Width="360"'),
                ("<Grid>", '<Grid>\n        <TextBlock Text="Hello from LibreWPF" FontSize="24"\n'
                 '                   HorizontalAlignment="Center" VerticalAlignment="Center" />'))
        build(ide)
        assert list(folder.glob("bin/Debug/*/HelloWpf.dll")), "the build failed"
        design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")
        wait_for_design(ide, "LibreWPF")
        hide_pads(ide)
        ide.screenshot(IMAGES / "first-program.png")
        no_error_marks(ide, folder / "MainWindow.xaml.cs")
        runs(ide)


def migrating_wpf():
    with driver.Ide() as ide:
        folder = open_sample(ide, "TipCalculator")
        assert design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")["unavailable"]
        ide.screenshot(IMAGES / "wpf-before.png")
        build(ide)
        ide.until(lambda: any("EnableWindowsTargeting" in error for error in errors(ide)), 120)
        ide.invoke("od.show-pad", "ICSharpCode.SharpDevelop.Gui.ErrorListPad")
        replace(ide, folder / "TipCalculator.csproj", ("Microsoft.NET.Sdk", LIBREWPF))
        ide.screenshot(IMAGES / "wpf-project-file.png")
        build(ide)
        assert list(folder.glob("bin/Debug/*/TipCalculator.dll")), "the build failed"
        design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")
        wait_for_design(ide, "LibreWPF")
        hide_pads(ide)
        ide.screenshot(IMAGES / "wpf-after.png")
        runs(ide)


def migrating_winforms():
    with driver.Ide() as ide:
        folder = open_sample(ide, "Notes")
        replace(ide, folder / "Notes.csproj", ("Microsoft.NET.Sdk", LIBREWINFORMS), ("net10.0-windows", "net10.0"))
        build(ide)
        assert list(folder.glob("bin/Debug/*/Notes.dll")), "the build failed"
        no_error_marks(ide, folder / "MainForm.cs")
        design(ide, folder / "MainForm.cs", "od.forms-designer.activate-design")
        wait_for_design(ide, "LibreWinForms")
        hide_pads(ide)
        ide.screenshot(IMAGES / "winforms-after.png")
        runs(ide)


def unit_tests():
    with driver.Ide() as ide:
        test = create(ide, "xUnit Test Project", "Calculator.Tests") / "UnitTest1.cs"
        ide.until(test.exists)
        ide.invoke("od.open-file", str(test))
        build(ide)
        ide.invoke("od.show-pad", "ICSharpCode.UnitTesting.UnitTestsPad")
        project = test.parent / "Calculator.Tests.csproj"
        text = project.read_text(encoding="utf-8-sig")
        text = text.replace("<IsPackable>false</IsPackable>",
                            "<IsPackable>false</IsPackable>\n    <OutputType>Exe</OutputType>\n"
                            "    <UseMicrosoftTestingPlatformRunner>true</UseMicrosoftTestingPlatformRunner>")
        text = re.sub(r'\s*<PackageReference Include="(coverlet|Microsoft.NET.Test.Sdk|xunit)[^>]*/>', "", text)
        text = text.replace("<ItemGroup>\n\n  <ItemGroup>", "<ItemGroup>")
        text = text.replace("</Project>", '  <ItemGroup>\n    <PackageReference Include="xunit.v3" Version="3.2.2" />\n  </ItemGroup>\n\n</Project>')
        print(text)
        project.write_text(text)
        solution = next(project.parent.parent.glob("*.sln*"), None) or project
        print("reopen", solution)
        assert ide.invoke("od.open-solution", str(solution), timeout=180)["success"]
        ide.invoke("od.open-file", str(test))
        build(ide)
        ide.until(lambda: ide.invoke("od.unit-test.tree")["tests"][0]["nestedTests"], 40)
        print(ide.invoke("od.unit-test.tree"))
        result = ide.invoke("od.unit-test.run", timeout=300)
        print(result)
        time.sleep(3)
        ide.screenshot(MANUAL / "unit-tests.png")


def git():
    with driver.Ide() as ide:
        file = create(ide, "Console App", "HelloWorld") / "Program.cs"
        ide.until(file.exists)
        solution = file.parent.parent
        for command in (["init", "-q"], ["add", "."], ["-c", "user.name=docs", "-c", "user.email=docs@example.com", "commit", "-qm", "First"]):
            subprocess.run(["git", "-C", str(solution), *command], check=True, capture_output=True)
        ide.invoke("od.open-file", str(file))
        build(ide)
        replace(ide, file, ("Hello, World!", "Hello again!"))
        ide.invoke("od.show-pad", "OpenDevelop.Terminal.TerminalPad")
        time.sleep(5)
        ide.invoke("od.show-pad", "Projects")
        time.sleep(2)
        ide.screenshot(MANUAL / "git.png")


def designer():
    with driver.Ide() as ide:
        folder = open_sample(ide, "TipCalculator")
        replace(ide, folder / "TipCalculator.csproj", ("Microsoft.NET.Sdk", LIBREWPF))
        build(ide)
        design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")
        wait_for_design(ide, "LibreWPF")
        hide_pads(ide)
        ide.screenshot(MANUAL / "designer.png")


def addins():
    with driver.Ide() as ide:
        time.sleep(5)
        ide.invoke("od.menu.start-path", "/SharpDevelop/Workbench/MainMenu/Tools", "ICSharpCode.AddInManager2.ShowAddInManagerCommand")
        ide.until(lambda: ide.window_screenshot(MANUAL / "addin-manager.png", "AddInManagerView") or True)
        time.sleep(3)
        ide.window_screenshot(MANUAL / "addin-manager.png", "AddInManagerView")


def new_project():
    """The New Project window, with a name and a location filled in and the search narrowed to the console templates."""
    base_url = None
    with driver.Ide() as ide:
        base_url = f"http://localhost:{ide.port}/api/v1/ui"
        ide.invoke("od.new-solution-dialog")
        ide.until(lambda: ide.invoke("od.new-template-dialog.status").get("templateCount"), 90)
        time.sleep(3)

        def fill(element, text):
            request = urllib.request.Request(f"{base_url}/actions/fill", json.dumps({"elementId": element, "text": text}).encode(),
                                             {"Content-Type": "application/json"})
            urllib.request.urlopen(request, timeout=60).read()

        fill("SearchBox", "console")
        time.sleep(2)
        tree = json.load(urllib.request.urlopen(f"{base_url}/tree"))
        found = []

        def walk(node):
            if isinstance(node, dict):
                if node.get("type") == "ListViewItem":
                    found.append(node["id"])
                for child in node.get("children") or []:
                    walk(child)

        for node in tree:
            if node.get("type") == "NewProjectWindow":
                walk(node)
        request = urllib.request.Request(f"{base_url}/actions/tap", json.dumps({"elementId": found[0]}).encode(),
                                         {"Content-Type": "application/json"})
        urllib.request.urlopen(request, timeout=60).read()
        fill("NameBox", "HelloWorld")
        fill("LocationBox", "/Users/me/Projects")
        time.sleep(3)
        ide.window_screenshot(MANUAL / "new-project.png", "NewProjectWindow")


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
    }
}
"""


def language():
    """The editor features of 6.0.0 RC4: inlay hints, highlighted occurrences, folding and parameter help."""
    with driver.Ide() as ide:
        file = create(ide, "Console App", "Shapes") / "Program.cs"
        ide.until(file.exists)
        file.write_text(LANGUAGE)
        ide.invoke("od.open-file", str(file))
        hide_pads(ide)  # the call for the parameter help is typed below, so the first picture has no unfinished line
        ide.until(lambda: ide.invoke("od.editor.language-server")["hints"], 90)
        ide.invoke("od.editor.type-text", "", LANGUAGE.index("var area") + 4)
        ide.until(lambda: ide.invoke("od.editor.language-server")["highlights"])
        # Right after a file opens, the editor can mark errors for a few seconds that go away by themselves.
        time.sleep(8)
        ide.until(lambda: ide.invoke("od.editor.error-tags")["count"] == 0, 60)
        time.sleep(3)
        ide.screenshot(MANUAL / "editor-language.png")
        ide.invoke("od.editor.type-text", "\n        s.Area(3, ", LANGUAGE.index("area + 1;") + len("area + 1;"))
        ide.until(lambda: ide.invoke("od.editor.language-server")["signatures"])
        time.sleep(3)
        ide.window_screenshot(MANUAL / "parameter-help.png", "SharpDevelopInsightWindow")


PAGES = {"language": language, "new-project": new_project, "designer": designer, "addins": addins, "git": git, "unit-tests": unit_tests, "manual": manual, "first-program": first_program, "migrating-wpf": migrating_wpf,
         "migrating-winforms": migrating_winforms}

if __name__ == "__main__":
    IMAGES.mkdir(exist_ok=True)
    MANUAL.mkdir(exist_ok=True)
    for page in sys.argv[1:] or PAGES:
        PAGES[page]()
        print(f"DONE {page}")
