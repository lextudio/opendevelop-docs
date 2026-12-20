#!/usr/bin/env python3
"""Checks what the pages say about the Projects pad, folders, file-based apps, Node launch.json and editor changes of
6.0.0 RC6. node_project fails on the macOS build of RC6, whose OpenDevelop.Node.Sdk folder is empty, and passes on RC7.

  tests/check-rc6.py [external_files|open_folder|node_project|file_app|launch_json|format_on_save|large_file ...]

It runs through the IDE's automation, so it cannot see how a window looks. file_app needs the .NET 10 SDK or later,
launch_json needs Node.js.
"""
import json, sys, time, urllib.request, uuid

import ide as driver

MAIN = "/SharpDevelop/Workbench/MainMenu/"
OPTIONS = "ICSharpCode.AvalonEdit.AddIn.Options.EditorBehaviorOptionsProvider"


def open_folder_in(ide, folder):
    assert ide.invoke("od.test.queue-dialog-answer", "folder", json.dumps([str(folder)]))["success"]
    result = ide.invoke("od.main-menu.invoke-id", "Open", "FolderWorkspace")
    assert result["success"], result


def views(ide):
    return [v["label"] + ("*" if v["current"] else "") for v in ide.invoke("od.project-browser.toolbar")["views"]]


def found(ide, kind, name):
    return ide.invoke("od.project-browser.node", kind, name)["found"]


def open_folder(ide):
    folder = ide.work / "web-app"
    (folder / "node_modules" / "hidden").mkdir(parents=True)
    (folder / "node_modules" / "hidden" / "ignored.js").write_text("")
    (folder / "package.json").write_text("{}")
    (folder / "index.js").write_text("console.log(1);\n")
    (folder / "WebApp.slnx").write_text("<Solution>\n</Solution>\n")
    open_folder_in(ide, folder)
    ide.until(lambda: found(ide, "WorkspaceFile", "index.js"))
    assert not found(ide, "WorkspaceFile", "ignored.js"), "node_modules is listed"
    toolbar = ide.invoke("od.project-browser.toolbar")
    assert toolbar["title"] == "Projects - Folder View", toolbar
    print("   views:", views(ide))
    assert "Folder View*" in views(ide) and "WebApp.slnx" in views(ide)
    assert ide.invoke("od.project-browser.switch-view", "WebApp.slnx")["success"]
    ide.until(lambda: "WebApp.slnx*" in views(ide))
    assert ide.invoke("od.project-browser.switch-view", "Folder View")["success"]
    ide.until(lambda: found(ide, "WorkspaceFile", "index.js"))


def node_project(ide):
    folder = ide.work / "node-lib"
    folder.mkdir()
    (folder / "package.json").write_text('{ "name": "node-lib", "scripts": { "start": "node index.js" } }\n')
    (folder / "index.js").write_text("console.log(1);\n")
    open_folder_in(ide, folder)
    ide.until(lambda: "Create node-lib.nodeproj" in views(ide))
    assert ide.invoke("od.project-browser.switch-view", "Create node-lib.nodeproj")["success"]
    ide.until(lambda: (folder / "node-lib.nodeproj").exists())
    content = (folder / "node-lib.nodeproj").read_text().strip()
    print("   node-lib.nodeproj:", content)
    # The project has to load through its SDK, not only be written to disk.
    ide.until(lambda: ide.invoke("od.project.properties", "node-lib", "MSBuildProjectFullPath").get("success"), 60)


def file_app(ide):
    folder = ide.work / "csharp-app"
    folder.mkdir()
    name = "odfba" + uuid.uuid4().hex[:8]
    app = folder / f"{name}.cs"
    app.write_text('#:property Nullable=enable\nint unused = 0;\nSystem.Console.WriteLine("hello");\n')
    open_folder_in(ide, folder)
    assert ide.invoke("od.open-file", str(app))["opened"]
    tags = ide.until(lambda: "CS0219" in json.dumps(ide.invoke("od.editor.error-tags")) and json.dumps(ide.invoke("od.editor.error-tags")), 120)
    assert "CS8805" not in tags and "CS0103" not in tags, tags
    built = ide.invoke("od.menu.invoke-path", MAIN + "Build", "Build file-based app", timeout=300)
    assert built["success"] and built["ran"], built
    ide.until(lambda: f"{name}.cs -> " in ide.invoke("od.output-text", "Build")["text"], 180)
    ide.invoke("od.test.queue-dialog-answer", "question", '["yes"]')
    converted = ide.invoke("od.menu.invoke-path", MAIN + "Build", "Convert file-based app to project", timeout=300)
    assert converted["success"] and converted["ran"], converted
    ide.until(lambda: ide.invoke("od.solution.status").get("startupProject") == name, 180)
    assert (folder / name / f"{name}.csproj").exists() and app.exists()


def launch_json(ide):
    folder = ide.work / "launch-app"
    (folder / ".vscode").mkdir(parents=True)
    (folder / "tools").mkdir()
    (folder / "package.json").write_text('{ "name": "launch-app" }\n')
    (folder / ".vscode" / "launch.json").write_text("""{
  // comments are accepted
  "version": "0.2.0",
  "configurations": [ { "type": "node", "request": "launch", "name": "Run the tool",
    "program": "${workspaceFolder}/tools/tool.js", "args": ["from-launch-json"] } ]
}
""")
    tool = folder / "tools" / "tool.js"
    tool.write_text("const argument = process.argv[2];\nconst message = 'argument=' + argument;\nconsole.log(message);\n")
    open_folder_in(ide, folder)
    time.sleep(5)  # let the folder workspace and its debug adapters come up
    ide.invoke("od.debug.set-breakpoint", str(tool), 2)
    assert ide.until(lambda: ide.invoke("od.toolbar.click", "Run").get("success"))

    def argument():
        state = ide.invoke("od.debug.external")
        return state.get("paused") and ("argument", "from-launch-json") in [(l["name"], l["value"]) for l in state["locals"]]
    ide.until(argument, 90)
    ide.invoke("od.debug.external-command", "stop")


def format_on_save(ide):
    saved = ide.invoke("od.options.extension-page-save", OPTIONS, "formatOnSave", "true")
    assert saved["values"]["formatOnSave"] in (True, "True", "true"), saved
    ide.invoke("od.new-solution-dialog")
    ide.until(lambda: ide.invoke("od.new-template-dialog.status").get("templateCount"), 90)
    assert ide.invoke("od.new-solution-dialog.create", "Console", "Fmt", str(ide.work), "Fmt", "")["submitted"]
    ide.until(lambda: ide.invoke("od.solution.status").get("startupProject") == "Fmt", 90)
    program = ide.work / "Fmt" / "Fmt" / "Program.cs"
    ide.until(lambda: program.exists())
    program.write_text('class P{static void Main(){    int   x=1;System.Console.WriteLine(x);}}\n')
    assert ide.invoke("od.open-file", str(program))["opened"]
    ide.until(lambda: ide.invoke("od.editor.language-server"), 90)
    time.sleep(10)
    ide.invoke("od.file.edit-text", str(program), "// end\n")
    # od.file.save writes the text as it is; only the File > Save command runs the save actions.
    assert ide.invoke("od.menu.invoke-path", MAIN + "File", "Save")["ran"]
    ide.until(lambda: "int x = 1;" in program.read_text(), 60)
    print("   saved:", program.read_text()[:120].replace("\n", "|"))


def large_file(ide):
    big = ide.work / "big.cs"
    big.write_text("// line of a large file\n" * 140_000)  # over 3,000,000 characters
    assert big.stat().st_size > 3_000_000
    assert ide.invoke("od.open-file", str(big))["opened"]

    def notice():
        with urllib.request.urlopen(f"http://localhost:{ide.port}/api/v1/ui/tree", timeout=60) as response:
            nodes = json.load(response)
        texts = []
        while nodes:
            node = nodes.pop()
            nodes += node.get("children") or []
            if node.get("isVisible") and "large file" in (node.get("text") or "").lower():
                texts.append(node["text"])
        return texts
    print("   notice:", ide.until(notice, 60))
    textmate = ide.until(lambda: (s := ide.invoke("od.active-editor.textmate")).get("tokens") and s)
    assert textmate["active"] and textmate["usesTextMate"], textmate


def external_files(ide):
    """The Projects pad follows files that other programs create and delete in a project folder."""
    ide.invoke("od.new-solution-dialog")
    ide.until(lambda: ide.invoke("od.new-template-dialog.status").get("templateCount"), 90)
    assert ide.invoke("od.new-solution-dialog.create", "Console", "Watch", str(ide.work), "Watch", "")["submitted"]
    ide.until(lambda: ide.invoke("od.solution.status").get("startupProject") == "Watch", 90)
    folder = ide.work / "Watch" / "Watch"
    ide.until(lambda: found(ide, "File", "Program.cs"), 60)
    time.sleep(5)
    for name in ("Later.cs", "Dockerfile"):
        (folder / name).write_text("")
        ide.until(lambda: found(ide, "File", name), 30)
        print("   appeared:", name)
    (folder / "Later.cs").unlink()
    ide.until(lambda: not found(ide, "File", "Later.cs"), 30)


CHECKS = [external_files, open_folder, node_project, file_app, launch_json, format_on_save, large_file]


def main():
    wanted = sys.argv[1:] or [c.__name__ for c in CHECKS]
    failed = 0
    for check in CHECKS:
        if check.__name__ not in wanted:
            continue
        try:
            with driver.Ide() as ide:
                check(ide)
            print("ok  ", check.__name__, flush=True)
        except Exception as error:  # report every check
            failed += 1
            print("FAIL", check.__name__, type(error).__name__, str(error)[:500], flush=True)
    return failed


if __name__ == "__main__":
    sys.exit(main())
