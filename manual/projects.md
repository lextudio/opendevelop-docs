# Projects and solutions

A **solution** groups the projects that belong together, and a **project** builds one program or library. The **Projects**
pad shows both as a tree: the solution, its projects, and the files and dependencies of each project. If the pad is not
visible, open it from the **View** menu.

## Open a solution

Choose **File > Open > Project/Solution** (Ctrl+Shift+O) and select a solution file (`.sln` or `.slnx`) or a project file.
A project file opens in a solution of its own. To create a new one, see [Your first project](first-project.md).

## Projects have to be SDK-style {#sdk-style}

OpenDevelop supports only SDK-style projects. The file of such a project names an SDK, usually in its first line:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

An old project file has a `ToolsVersion`, imports files such as `Microsoft.CSharp.targets` itself and lists every source file. It often has a
`packages.config` beside it. Such a project is not supported, also when some of it seems to work. Convert it first:

- **With a tool:** in Visual Studio on Windows, ask the GitHub Copilot modernization agent to convert your projects to SDK style. It also moves
  `packages.config` to package references. See [SDK-style conversion](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) in Microsoft's documentation. The older .NET Upgrade
  Assistant is deprecated.
- **By hand:** create a new project of the same type, and add your source files, packages and references to it. Microsoft describes
  [the project file](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

I have not tried the tool.

C++ projects (`.vcxproj`) are the exception. They need an AddIn and work on Windows only: see [C++ projects](cpp-projects.md).

## Open a folder

From 6.0.0 RC6, **File > Open > Folder** opens a folder that needs no solution. The **Projects** pad then shows a **Folder
View** of its files, without `node_modules`, and the pad's title says so. The **Switch Views** button of the pad moves
between the folder and the solutions found in it.

From 6.0.0 RC7 the Folder View follows files and folders that other programs create, rename or delete, so you do not need
**Refresh**. In RC6 and in the first RC7 build it did not. I checked this on macOS with Apple silicon, not on Windows or
Linux.

## C# file-based apps {#file-based-apps}

From 6.0.0 RC6 a single `.cs` file with `#:` directives, which `dotnet run` runs without a project, works in the IDE. Open
its folder, then the file: the editor analyses it as such a program. **Build > Build File-Based App** builds it, and
**Build > Convert File-Based App to Project** writes a project in a folder beside the file and keeps the file.

From 6.0.0 RC9 the file needs no directive: a `.cs` file that has top-level statements or a static `Main` method works too, unless its folder or a
folder above has a C# project (`.csproj` or `.shproj`). The file then belongs to that project.

| To do this | Command |
|---|---|
| Debug the file, with breakpoints | F5, or **Debug File-Based App** in the right-click menu of the editor |
| Run it in the **Terminal** pad | Ctrl+F5, or **Run File-Based App** in the right-click menu of the editor |

The two commands of the right-click menu are new in RC9. They also work without an open folder, or while a solution is open. With a solution open, F5 starts the solution.

In an open folder, F5 and Ctrl+F5 start the file in the active editor. If that file cannot run by itself, they look for another program in the folder,
such as the only `.cs` file of this kind at its top. If there are several, OpenDevelop asks you to open the one to run.

To give the program arguments or environment variables, choose **Debug > File-Based App Launch Settings**. It opens a file beside the program, such as
`hello.run.json` for `hello.cs`. Set `commandLineArgs` there. F5 and Ctrl+F5 use it.

I tried this with a small program in RC9 on macOS with Apple silicon: breakpoint, variables and output worked. I tried the arguments in a development build of
RC11, through the IDE's automation. I did not try Windows and Linux.

## Node projects {#node-projects}

RC6 adds Node projects (`.nodeproj`). In a folder with a `package.json`, **Switch Views** offers to create one.

Use RC7 or later: in the macOS build of RC6 the new project did not load, because the files of its SDK,
`OpenDevelop.Node.Sdk`, were missing from the application. With RC7 it loads on macOS. I did not check Windows and Linux.

## Add to a project

The **Project** menu and the right-click menu of the **Projects** pad share the **Add** commands:

| To do this | Command |
|---|---|
| Create a project in the solution | **Add > New Project** |
| Create a file from a template, such as a class | **Add > New Item** |
| Create an empty file or folder | **Add > New File**, **Add > New Folder** |
| Use a file or folder that already exists | **Add > Add Existing File**, **Add > Add Existing Folder** |

Some commands appear only where they make sense. **Add > New Project**, for example, is offered on a solution.

From 6.0.0 RC12, a new folder appears in the pad at once, and you type its name in its row, as when you [rename](#rename) something.

### Drop, copy and move files {#drop-and-paste}

From 6.0.0 RC12, you can bring files into a project with the mouse or the clipboard:

- **From Explorer or Finder:** drop files or folders on a project, a folder or a file in the **Projects** pad, or copy them there and paste them in the pad. OpenDevelop copies them into the project.
- **Within the pad:** drag a file to another folder to move it. Hold Ctrl to copy it. A file that you drag to another project is copied.
- **With the keyboard:** Ctrl+X, Ctrl+C and Ctrl+V work in the pad.

When you drop a file on another file of the project, OpenDevelop asks where it goes. **Below That File** makes it belong to that file, as `Form1.Designer.cs` belongs to `Form1.cs`. **Into Its Folder** puts it beside the file.

A file with the same name is replaced only after a question. When you move, rename, copy, exclude, include or delete a form or a window, its designer and resource files go along.

In RC11 and older, a file that you drop on the pad only opens in the editor.

The pad also shows every file of a project from RC12, such as Razor pages, style sheets and images. Before, some were missing.

This section is from the source and the release notes. I have not tried it.


From 6.0.0 RC6 the pad follows files that another program creates or deletes in a project folder. In older versions,
right-click in the pad and choose **Refresh** to load the tree from disk again.

## See the types and members of a file {#types-in-a-file}

From 6.0.0 RC11, you can expand a C# file of a project in the **Projects** pad. Below it are its types, and below a type its members.

- Double-click a type or a member to open the file at that line. One click only selects it.
- Double-click the file itself to open it, as before.

The list follows the editor: when you change the code, it is up to date a moment after you stop typing. You need not save the file.

Code that `#if` leaves out in the project's current configuration is not in the list. A file with only top-level statements has no types to show. Files that belong together, such as `Form1.Designer.cs`,
stay below their main file, above the types.

I tried this with classes, records, enums and interfaces in a development build of RC11 on macOS with Apple silicon, through the IDE's automation. The OpenDevelop developers
tried it on Windows. For a compiled assembly, see [Find a type or a member](assemblies.md#find-a-type).

## Delete files {#delete}

Right-click a file or folder in the **Projects** pad and choose **Delete**. The first time, OpenDevelop also asks
where deleted files go: **Move to Recycle Bin** or **Delete Permanently**. **Cancel** deletes nothing, and the question comes again next time. On macOS and Linux, the recycle bin is the Trash.

OpenDevelop keeps your answer. To change it, use **Use recycle bin when deleting files** in **Tools > Options > General > Load/Save**.
If the recycle bin does not take a file, the file stays where it is.

In the Folder View, **Rename** and **Delete** work for files from 6.0.0 RC10. In RC9 and older, they are in the menu but do nothing. The menu of a folder
does not have them.

From 6.0.0 RC11, the Delete key does the same for what you selected, also for several files at once. On a Mac this is the key labelled "delete". A folder stays in
the pad when its last file is deleted.

**Show All Files** in the toolbar of the pad also shows the files that do not belong to the project. To add one, right-click it and choose **Include In Project**.
In RC10 the button did nothing. I tried the button, and the command of the Delete key with the last file of a folder, in RC11 on macOS through the IDE's automation. I did not try
the key itself, several files, or **Include In Project**.

I tried **Delete** in the menu on macOS with Apple silicon, not on Windows or Linux.

::: warning Before 6.0.0 RC9
RC8 and older delete for good and do not ask where files go, whatever the option says.
:::

## Remove a file that is missing {#missing-files}

A project can name a file that is no longer on the disk. To take it out of the project, right-click it in the **Projects** pad and choose **Remove** or
**Remove From Project**. This works from 6.0.0 RC10; before, both did nothing. I tried **Remove** on macOS.

## References and packages

**Project > Add Reference** adds another project or an assembly to the selected project. **Project > Manage Packages**
installs NuGet packages; see [Building](building.md#packages).

## The startup project

Run and debug start the **startup project**. Right-click a project and choose **Set as StartUp Project** to change it. When
a solution has more than one program, right-click the solution and choose **Configure Startup Projects**.

F5 (debug) and Ctrl+F5 (run without the debugger) always start the startup project, whatever is selected in the **Projects** pad.

From 6.0.0 RC5, F5 debugs every project that is set to **Start**, not only the first one. **Stop** ends all of them, and
**Restart** builds and starts them all again. See [Debug several programs](debugging.md#debug-several-programs). Only one web
page and one Android app are debugged in a run; the other pages open in your normal browser, and another Android app runs
without the debugger. The Debug output names the page that is not debugged.

I tried F5 and **Stop** with two console projects on macOS with Apple silicon, and F5 and Ctrl+F5 with a file or the solution selected on Windows
with RC11. I did not try **Restart**, web pages or
Android apps.

The **Run Project** and **Run Project without Debugger** commands in the same menu start one project, whichever is the startup
project.

## Dockerfile and Containerfile

From 6.0.0 RC4 a file named `Dockerfile` or `Containerfile` is one of the files of a project. Other files without an
extension, such as `README` and `Makefile`, are not.

Before RC6 the **Projects** pad did not watch the folder of a project: a `Dockerfile` or
`Containerfile` that you created outside the IDE showed after you right-clicked the project and chose **Refresh**. In RC6 a `Dockerfile` that I wrote into a console project's folder appeared by itself.

## Shared projects

A shared project (`.shproj`) holds source files that other projects compile as their own. It has no output of its own.
From 6.0.0 RC3 OpenDevelop loads it: it appears in the **Projects** pad with its files, and a project that imports its
`.projitems` file builds them. I tried this with a console project on macOS; the files were written by hand, not created in
the IDE.

## Edit the project file

Right-click a project and choose **Edit Project File** to change its `.csproj` in the editor. **Project > Project Options**
has the settings of the project in a window; see [Options of a project](building.md#project-options). Choose **Properties** to see the properties of the selected item.

## Find the files on disk

Right-click a project or file for these commands:

- **Open Folder in Explorer** shows the folder in your file manager.
- **Open Output Folder** shows where the build writes the program.
- **Open in Terminal** starts a terminal in that folder.

In 6.0.0 RC7 and older, the first two commands work only on Windows. From RC8, they use the file manager of your system.
I have not tried them on macOS and Linux.

## Rename

Right-click a file, a folder, a project or a solution folder in the **Projects** pad and choose **Rename**. From 6.0.0 RC11, F2 does the same for the
selected item, and you can rename the solution too. Its settings file then gets the new name as well.

From 6.0.0 RC12, you type the new name in the row of the tree:

- The current name is selected, for a file only the part before the first dot.
- Enter takes the new name, and so does a click elsewhere. Escape keeps the old one.
- A name that is not possible is marked while you type, with the reason below it. Enter does nothing then. If you leave the row, the old name stays, and the status bar says why.

In RC11 and older, a small **Rename** window opens instead. I have not tried the new way yet.

From RC11, a file that is open in the editor stays open under its new name, with the changes that you have not saved. In RC10 and older, its document
closes, so save it first. A new name that another file already has changes nothing.

Only the file gets the new name. To rename a class in all files that use it, see [the editor](editor.md#rename).

I tried the solution in RC11, and a file, an open file with unsaved changes and a folder in a development build of RC11 on macOS with Apple silicon, through the IDE's automation. On Windows,
F2 opened the window for a solution, a project and a file in RC11. I did not try Linux. That older versions close the document is from reading the source.
