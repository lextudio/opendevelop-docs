#!/usr/bin/env python3
"""Takes the screenshots of the manual and the UI framework pages in a running OpenDevelop, and checks steps on the way.

  tests/take-screenshots.py [name ...]    the names are the keys of PAGES below; without one, all of them

OPENDEVELOP_APP_PATH names the OpenDevelop executable, which needs DevFlow 0.3.2 or newer (OpenDevelop 6.0.0). The pictures
replace the ones in the images folders. The screen must not be locked.
"""
import glob, json, pathlib, re, shutil, subprocess, sys, threading, time, urllib.request

import ide as driver

ROOT = pathlib.Path(__file__).resolve().parent.parent
# With OD_DOCS_LOCALE=zh_CN.UTF-8 or zh_TW.UTF-8 the pictures go to the folders of the Chinese pages.
LANGUAGE_FOLDER = {"zh_CN": "zh-hans", "zh_TW": "zh-hant"}.get(driver.LOCALE.split(".")[0], "")
IMAGES = ROOT / LANGUAGE_FOLDER / "ui-framework" / "images"
MANUAL = ROOT / LANGUAGE_FOLDER / "manual" / "images"
OPENAVALON = "OpenAvalon.Sdk/12.0.0-preview.225"


# The .NET SDK translates its template names, and the search finds only the translated ones.
TEMPLATES = {
    "zh-hans": {"Console App": "控制台应用", "WPF Application": "WPF 应用程序", "xUnit Test Project": "xUnit 测试项目"},
    "zh-hant": {"Console App": "主控台應用程式", "WPF Application": "建立 .NET WPF 應用程式", "xUnit Test Project": "xUnit 測試專案"},
}


def create(ide, template, name, *framework):
    """Creates a project in the New Project window."""
    template = TEMPLATES.get(LANGUAGE_FOLDER, {}).get(template, template)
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
    # The status line is translated; only the name of the design host is the same in every language.
    def rendered():
        status = ide.invoke("od.designer-canvas.status")
        return not status.get("loading") and not status.get("unavailable") and backend in status["statusText"]
    ide.until(rendered, 120)
    time.sleep(30)  # the picture can lag behind the status line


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
        print(ide.invoke("od.show-pad", "ICSharpCode.SharpDevelop.Gui.Pads.LocalVarPad"))
        time.sleep(3)
        ide.screenshot(MANUAL / "debugging.png")
        ide.invoke("od.debug.stop")


def runs(ide, framework="10."):
    """Starts the program, if this computer has its .NET version."""
    runtimes = subprocess.run(["dotnet", "--list-runtimes"], capture_output=True, text=True, check=True).stdout
    if f"Microsoft.NETCore.App {framework}" not in runtimes:
        print(f"not started: no .NET {framework}x")
        return
    assert ide.invoke("od.run-project")["success"]
    time.sleep(8)
    assert ide.invoke("od.run-status")["running"], ide.invoke("od.run-output")["text"]
    ide.invoke("od.stop-project")


def first_program():
    with driver.Ide() as ide:
        folder = create(ide, "OpenAvalon WPF Application", "HelloWpf", "net11.0")
        replace(ide, folder / "MainWindow.xaml", ('Title="HelloWpf" Width="800" Height="450"', 'Title="MainWindow" Height="200" Width="360"'),
                ("<Grid>", '<Grid>\n        <TextBlock Text="Hello from OpenAvalon" FontSize="24"\n'
                 '                   HorizontalAlignment="Center" VerticalAlignment="Center" />'))
        build(ide)
        assert list(folder.glob("bin/Debug/*/HelloWpf.dll")), "the build failed"
        design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")
        wait_for_design(ide, "OpenAvalon")
        hide_pads(ide)
        ide.screenshot(IMAGES / "first-program.png")
        no_error_marks(ide, folder / "MainWindow.xaml.cs")
        runs(ide, "11.")


def migrating_wpf():
    with driver.Ide() as ide:
        folder = open_sample(ide, "TipCalculator")
        assert design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")["unavailable"]
        ide.screenshot(IMAGES / "wpf-before.png")
        build(ide)
        ide.until(lambda: any("EnableWindowsTargeting" in error for error in errors(ide)), 120)
        ide.invoke("od.show-pad", "ICSharpCode.SharpDevelop.Gui.ErrorListPad")
        replace(ide, folder / "TipCalculator.csproj", ("Microsoft.NET.Sdk", OPENAVALON))
        ide.screenshot(IMAGES / "wpf-project-file.png")
        build(ide)
        assert list(folder.glob("bin/Debug/*/TipCalculator.dll")), "the build failed"
        design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")
        wait_for_design(ide, "OpenAvalon")
        hide_pads(ide)
        ide.screenshot(IMAGES / "wpf-after.png")
        runs(ide)


def migrating_winforms():
    with driver.Ide() as ide:
        folder = open_sample(ide, "Notes")
        replace(ide, folder / "Notes.csproj", ("Microsoft.NET.Sdk", OPENAVALON))
        build(ide)
        assert list(folder.glob("bin/Debug/*/Notes.dll")), "the build failed"
        no_error_marks(ide, folder / "MainForm.cs")
        hide_pads(ide)  # first, because a form that is already drawn turns gray when its view gets wider
        design(ide, folder / "MainForm.cs", "od.forms-designer.activate-design")
        wait_for_design(ide, "OpenAvalon")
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
        replace(ide, folder / "TipCalculator.csproj", ("Microsoft.NET.Sdk", OPENAVALON))
        build(ide)
        design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")
        wait_for_design(ide, "OpenAvalon")
        hide_pads(ide)
        ide.screenshot(MANUAL / "designer.png")


def addins():
    with driver.Ide() as ide:
        time.sleep(5)
        ide.invoke("od.menu.start-path", "/SharpDevelop/Workbench/MainMenu/Tools", "ICSharpCode.AddInManager2.ShowAddInManagerCommand")
        ide.until(lambda: ide.window_screenshot(MANUAL / "addin-manager.png", "ExtensionDialog") or True)
        time.sleep(3)
        ide.window_screenshot(MANUAL / "addin-manager.png", "ExtensionDialog")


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


def api(ide, path, body=None):
    request = urllib.request.Request(f"http://localhost:{ide.port}/api/v1/ui/{path}", None if body is None else json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(request, timeout=60))


def nodes(ide, match):
    found = []

    def walk(node):
        if match(node):
            found.append(node)
        for child in node.get("children") or []:
            walk(child)

    for node in api(ide, "tree"):
        walk(node)
    return found


def windows(ide):
    return [node.get("type") for node in api(ide, "tree")]


def show(ide, pad):
    assert ide.invoke("od.show-pad", pad).get("found"), pad
    time.sleep(3)


def command(ide, name):
    print(name, ide.invoke("od.menu.invoke", name))
    time.sleep(3)


def pad_region(ide, path):
    """The bottom pads only, which the pages show as a strip of the window: rows 1111 to 1456 of 1536."""
    ide.screenshot(path)
    subprocess.run(["sips", "--cropOffset", "1111", "0", "-c", "345", "1280", str(path)], check=True, capture_output=True)


def tip_calculator(ide):
    folder = open_sample(ide, "TipCalculator")
    replace(ide, folder / "TipCalculator.csproj", ("Microsoft.NET.Sdk", OPENAVALON))
    return folder


def bookmarks():
    with driver.Ide() as ide:
        file = tip_calculator(ide) / "Tip.cs"
        ide.invoke("od.open-file", str(file))
        time.sleep(3)
        text = file.read_text()
        for line in (10, 21):
            assert ide.invoke("od.file.set-caret-offset", str(file), sum(len(l) for l in text.splitlines(True)[:line - 1]))["success"]
            command(ide, "ICSharpCode.SharpDevelop.Editor.Bookmarks.ToggleBookmark")
        show(ide, "ICSharpCode.SharpDevelop.Editor.Bookmarks.BookmarkPad")
        ide.screenshot(MANUAL / "bookmarks.png")


def search_results():
    with driver.Ide() as ide:
        folder = tip_calculator(ide)
        build(ide)
        ide.invoke("od.open-file", str(folder / "MainWindow.xaml.cs"))
        time.sleep(5)
        print(ide.invoke("od.search.show-results", "Percent", "solution", False, False, False, "*.cs"))
        time.sleep(5)
        ide.screenshot(MANUAL / "search-results.png")


def pads():
    """The Error List with two errors, and the Task List with two comments."""
    with driver.Ide() as ide:
        file = tip_calculator(ide) / "Tip.cs"
        replace(ide, file, ("    double bill = 50;", '    // TODO: let the user pick a rounding mode\n    // HACK: fixed tip for now\n    double bill = 50;'))
        show(ide, "ICSharpCode.SharpDevelop.Gui.TaskListPad")
        ide.until(lambda: len(ide.invoke("od.task-list.entries")) > 0)
        pad_region(ide, MANUAL / "task-list.png")
        replace(ide, file, ("double percent = 15;", 'double percent = 15;\n    int broken = "text";'))
        build(ide)
        ide.until(lambda: errors(ide))
        show(ide, "ICSharpCode.SharpDevelop.Gui.ErrorListPad")
        pad_region(ide, MANUAL / "error-list-pad.png")


def designer_tools():
    with driver.Ide() as ide:
        folder = tip_calculator(ide)
        build(ide)
        design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")
        wait_for_design(ide, "OpenAvalon")
        show(ide, "ICSharpCode.SharpDevelop.Gui.ToolsPad")
        ide.screenshot(MANUAL / "designer-tools.png")


def designer_properties():
    with driver.Ide() as ide:
        folder = open_sample(ide, "Notes")
        replace(ide, folder / "Notes.csproj", ("Microsoft.NET.Sdk", OPENAVALON))
        build(ide)
        design(ide, folder / "MainForm.cs", "od.forms-designer.activate-design")
        wait_for_design(ide, "OpenAvalon")
        show(ide, "ICSharpCode.SharpDevelop.Gui.ToolsPad")
        print(ide.invoke("od.forms-designer.add-control", "MainForm", "System.Windows.Forms.Button", "button1", 240, 180))
        time.sleep(3)
        print(ide.invoke("od.forms-designer.select", "button1"))
        print(ide.invoke("od.forms-designer.toolbox.filter", "button"))
        show(ide, "ICSharpCode.SharpDevelop.Gui.PropertyPad")
        ide.screenshot(MANUAL / "designer-properties.png")


def assembly_browser():
    with driver.Ide() as ide:
        folder = open_sample(ide, "Notes")
        replace(ide, folder / "Notes.csproj", ("Microsoft.NET.Sdk", OPENAVALON))
        build(ide)
        dll = next(folder.glob("bin/Debug/*/Notes.dll"))
        print(ide.invoke("od.ilspy.open-assembly", str(dll)))
        ide.until(lambda: ide.invoke("od.ilspy.is-initialized"), 90)
        time.sleep(5)
        print(ide.invoke("od.ilspy.search", "MainForm"))
        time.sleep(5)
        print(ide.invoke("od.ilspy.search-results"))
        print(ide.invoke("od.ilspy.search-activate", 2))
        time.sleep(3)
        # The picture has to show both the Search pad and the Analyze pad.
        assert ide.invoke("od.ilspy.analyze-selected")["success"]
        time.sleep(8)
        ide.screenshot(MANUAL / "assembly-browser.png")


def manage_packages():
    with driver.Ide() as ide:
        create(ide, "Console App", "HelloWorld")
        print(ide.invoke("od.nuget.open-dialog"))
        time.sleep(5)
        ide.invoke("od.nuget.set-search-text", "json")
        ide.invoke("od.nuget.search")
        time.sleep(15)
        print(ide.invoke("od.nuget.select-package", "Newtonsoft.Json"))
        time.sleep(8)
        print(windows(ide))
        ide.window_screenshot(MANUAL / "manage-packages.png", windows(ide)[-1])


def new_project_configure():
    with driver.Ide() as ide:
        ide.invoke("od.new-solution-dialog")
        ide.until(lambda: ide.invoke("od.new-template-dialog.status").get("templateCount"), 90)
        time.sleep(3)
        fill(ide, "SearchBox", "console")
        time.sleep(2)
        first = nodes(ide, lambda node: node.get("type") == "ListViewItem")[0]["id"]
        api(ide, "actions/tap", {"elementId": first})
        print(ide.invoke("od.new-solution-dialog.next"))
        time.sleep(3)
        fill(ide, "NameBox", "HelloWorld")
        fill(ide, "LocationBox", "/Users/me/Projects")
        time.sleep(3)
        ide.window_screenshot(MANUAL / "new-project-configure.png", "NewProjectWindow")


def fill(ide, element, text):
    api(ide, "actions/fill", {"elementId": element, "text": text})


def start_page():
    with driver.Ide() as ide:
        tip_calculator(ide)
        ide.invoke("od.menu.invoke-path", "/SharpDevelop/Workbench/MainMenu/View", "ShowStartPage", None)
        command(ide, "ICSharpCode.StartPage.ShowStartPageCommand")
        show(ide, "ICSharpCode.SharpDevelop.Gui.TaskListPad")  # in place of the Output pad with the restore messages
        time.sleep(5)
        ide.screenshot(MANUAL / "start-page.png")


def find_in_files():
    with driver.Ide() as ide:
        tip_calculator(ide)
        command(ide, "SearchAndReplace.Find")
        time.sleep(5)
        print(windows(ide), ide.invoke("od.search.dialog-status"))
        ide.window_screenshot(MANUAL / "find-in-files.png", "FindInFilesDialog")


def ilspy():
    """The assembly browser in the IDE's own language, like the picture that check-ilspy.py takes in Simplified Chinese."""
    if not LANGUAGE_FOLDER:
        return  # the English page shows the Chinese interface; check-ilspy.py --screenshot takes that picture
    assembly = sorted(glob.glob("/usr/local/share/dotnet/shared/Microsoft.NETCore.App/*/System.Collections.dll"))[-1]
    with driver.Ide() as ide:
        assert ide.invoke("od.ilspy.open-assembly", assembly, timeout=120)["opened"]
        ide.until(lambda: "System.Collections" in ide.invoke("od.ilspy.status")["loadedAssemblies"], 60)
        time.sleep(3)
        ide.invoke("od.close-all-document-views")
        ide.until(lambda: ide.invoke("od.ilspy.search", "t:LinkedList", timeout=120).get("count"), 90)
        assert ide.invoke("od.ilspy.search-activate", 0)["success"]
        time.sleep(3)
        assert ide.invoke("od.ilspy.analyze-selected")["success"]
        ide.invoke("od.hide-pad", "聊天")  # the pad is found by its shown title
        ide.invoke("od.hide-pad", "ICSharpCode.SharpDevelop.Gui.PropertyPad")
        ide.invoke("od.ilspy.search", "t:LinkedList", timeout=120)
        time.sleep(3)
        assert ide.invoke("od.ilspy.search-activate", 0)["success"]
        ide.invoke("od.ilspy.activate-decompiled-document")
        time.sleep(8)
        ide.screenshot(MANUAL / "ilspy-chinese.png")


def android():
    """The Android SDK Manager, the Device Manager and the window for a new emulator. Needs an installed Android SDK."""
    with driver.Ide() as ide:
        print(ide.invoke("od.androidsdk.open-window"))
        time.sleep(30)
        print(windows(ide))
        ide.window_screenshot(MANUAL / "android-sdk-manager.png", "AndroidSdkManagerWindow")
        ide.invoke("od.androidsdk.close-window")
        print(ide.invoke("od.devices.open-window"))
        time.sleep(30)
        print(windows(ide))
        ide.window_screenshot(MANUAL / "android-device-manager.png", windows(ide)[-1])
        buttons = nodes(ide, lambda node: node.get("type") == "Button" and "Android" in (node.get("text") or ""))
        print([(node["id"], node.get("text")) for node in buttons])
        # The new window is modal, so the request that opens it does not return while it is open.
        threading.Thread(target=lambda: api(ide, "actions/tap", {"elementId": buttons[-1]["id"]}), daemon=True).start()
        time.sleep(10)
        print(windows(ide))
        ide.window_screenshot(MANUAL / "android-new-emulator.png", "AvdEditorWindow")


PAGES = {"ilspy": ilspy, "android": android, "bookmarks": bookmarks, "search-results": search_results, "pads": pads, "designer-tools": designer_tools,
         "designer-properties": designer_properties, "assembly-browser": assembly_browser, "manage-packages": manage_packages,
         "new-project-configure": new_project_configure, "start-page": start_page, "find-in-files": find_in_files,
         "language": language, "new-project": new_project, "designer": designer, "addins": addins, "git": git, "unit-tests": unit_tests, "manual": manual, "first-program": first_program, "migrating-wpf": migrating_wpf,
         "migrating-winforms": migrating_winforms}

if __name__ == "__main__":
    IMAGES.mkdir(parents=True, exist_ok=True)
    MANUAL.mkdir(parents=True, exist_ok=True)
    for page in sys.argv[1:] or PAGES:
        PAGES[page]()
        print(f"DONE {page}")
