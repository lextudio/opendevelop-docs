#!/usr/bin/env python3
"""Takes the screenshots of the UI framework pages in a running OpenDevelop, and checks the steps of the pages on the way.

  tests/take-screenshots.py [first-program|migrating-wpf|migrating-winforms ...]

OPENDEVELOP_APP_PATH names the OpenDevelop executable, which needs DevFlow 0.3.2 or newer (OpenDevelop 6.0.0). The pictures
replace the ones in the images folders. The screen must not be locked. If your NuGet cache has locally built LibreWPF packages,
set NUGET_PACKAGES to an empty folder: they can have the same version as the ones on nuget.org.
"""
import pathlib, shutil, sys, time

import ide as driver

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMAGES = ROOT / "ui-framework" / "images"
LIBREWPF = "LibreWPF.Sdk/0.1.0-preview.69"
LIBREWINFORMS = "LibreWinForms.Sdk/0.1.0-preview.69"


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


def reopen(ide, folder):
    """The editor keeps errors from before the change until then: https://github.com/lextudio/OpenDevelop/issues/49"""
    ide.invoke("od.close-solution")
    time.sleep(3)
    assert ide.invoke("od.open-solution", str(next(folder.glob("*.sln*"))), timeout=180)["success"]


def runs(ide):
    assert ide.invoke("od.run-project")["success"]
    time.sleep(8)
    assert ide.invoke("od.run-status")["running"], ide.invoke("od.run-output")["text"]
    ide.invoke("od.stop-project")


def first_program():
    with driver.Ide() as ide:
        ide.invoke("od.new-solution-dialog")
        ide.until(lambda: ide.invoke("od.new-template-dialog.status").get("templateCount"), 90)
        assert ide.invoke("od.new-solution-dialog.create", "WPF Application", "HelloWpf", str(ide.work), "HelloWpf",
                          "net10.0")["submitted"]
        ide.until(lambda: ide.invoke("od.solution.status").get("startupProject") == "HelloWpf", 90)
        folder = ide.work / "HelloWpf" / "HelloWpf"
        replace(ide, folder / "HelloWpf.csproj", ("Microsoft.NET.Sdk", LIBREWPF))
        replace(ide, folder / "MainWindow.xaml", ('Height="450" Width="800"', 'Height="200" Width="360" Background="White"'),
                ("<Grid>", '<Grid>\n        <TextBlock Text="Hello from LibreWPF" FontSize="24"\n'
                 '                   HorizontalAlignment="Center" VerticalAlignment="Center" />'))
        build(ide)
        assert list(folder.glob("bin/Debug/*/HelloWpf.dll")), "the build failed"
        design(ide, folder / "MainWindow.xaml", "od.wpf-designer.activate-design")
        wait_for_design(ide, "LibreWPF")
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
        reopen(ide, folder)
        design(ide, folder / "MainForm.cs", "od.forms-designer.activate-design")
        wait_for_design(ide, "LibreWinForms")
        hide_pads(ide)
        ide.screenshot(IMAGES / "winforms-after.png")
        runs(ide)


PAGES = {"first-program": first_program, "migrating-wpf": migrating_wpf,
         "migrating-winforms": migrating_winforms}

IMAGES.mkdir(exist_ok=True)
for page in sys.argv[1:] or PAGES:
    PAGES[page]()
    print(f"DONE {page}")
