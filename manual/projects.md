# Projects and solutions

A **solution** groups the projects that belong together, and a **project** builds one program or library. The **Projects**
pad shows both as a tree: the solution, its projects, and the files and dependencies of each project. If the pad is not
visible, open it from the **View** menu.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Open a project you already have](walkthroughs/open-existing-project.md), [Work with several projects](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Open a solution {#open-a-solution}

Choose **File > Open > Project/Solution** (Ctrl+Shift+O) and select a solution file (`.sln` or `.slnx`) or a project file.
A project file opens in a solution of its own. To create a new one, see [Your first project](first-project.md).

### When OpenDevelop is already open {#choose-a-window}

From 6.0.1: if you start OpenDevelop again with files to open, for example with a file manager or on the command line, it asks
**Which window should open** them. Pick one of the open windows or **New window**, and click **OK**. **Cancel** opens nothing. A solution,
project or folder always opens in a window of its own.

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

## Open a folder {#open-a-folder}

**File > Open > Open Folder** opens a folder that needs no solution. The **Projects** pad then shows a **Folder
View** of its files, without `node_modules`, and the pad's title says so. The **Switch between solutions and available views** button of the pad moves
between the folder and the solutions found in it.

The Folder View follows files and folders that other programs create, rename or delete, so you do not need
**Refresh**. I checked this on macOS with Apple silicon, not on Windows or
Linux.

## C# file-based apps {#file-based-apps}

A single `.cs` file with `#:` directives, which `dotnet run` runs without a project, works in the IDE. Open
its folder, then the file: the editor analyses it as such a program. **Build > Build File-Based App** builds it, and
**Build > Convert File-Based App to Project** writes a project in a folder beside the file and keeps the file.

The file needs no directive: a `.cs` file that has top-level statements or a static `Main` method works too, unless its folder or a
folder above has a C# project (`.csproj` or `.shproj`). The file then belongs to that project.

| To do this | Command |
|---|---|
| Debug the file, with breakpoints | F5, or **Debug File-Based App** in the right-click menu of the editor |
| Run it in the **Terminal** pad | Ctrl+F5 (Alt+F5 on macOS), or **Run File-Based App** in the right-click menu of the editor |

The two commands of the right-click menu also work without an open folder, or while a solution is open. With a solution open, F5 starts the solution.

In an open folder, F5 and Ctrl+F5 start the file in the active editor. If that file cannot run by itself, they look for another program in the folder,
such as the only `.cs` file of this kind at its top. If there are several, OpenDevelop asks you to open the one to run.

To give the program arguments or environment variables, choose **Debug > File-Based App Launch Settings**. It opens a file beside the program, such as
`hello.run.json` for `hello.cs`. Set `commandLineArgs` there. F5 and Ctrl+F5 use it.

I tried this with a small program in a test version of 6.0.0 on macOS with Apple silicon: breakpoint, variables and output worked. I tried the arguments through the IDE's automation. I did not try Windows and Linux.

## Node projects {#node-projects}

OpenDevelop also has Node projects (`.nodeproj`). In a folder with a `package.json`, **Switch between solutions and available views** offers to create one.

A new project loads on macOS. I did not check Windows and Linux.

## Add to a project {#add-to-a-project}

The **Project** menu and the right-click menu of the **Projects** pad share the **Add** commands:

| To do this | Command |
|---|---|
| Create a project in the solution | **Add > New Project** |
| Create a file from a template, such as a class | **Add > New Item** |
| Create an empty file or folder | **Add > New File**, **Add > New Folder** |
| Use a file or folder that already exists | **Add > Add Existing File**, **Add > Add Existing Folder** |

Some commands appear only where they make sense. **Add > New Project**, for example, is offered on a solution.

From 6.0.1, **Add > New Item** has templates for a **WPF Window**, **WPF User Control**, **WPF Page** and **WPF Resource Dictionary**, and for a **Windows Form** and a **Windows Forms User Control**, in C# and Visual Basic. They come first in the list, and only in a project that uses WPF or Windows Forms (`UseWPF` or `UseWindowsForms`). A new C# file gets the root namespace of the project, followed by the names of its folders.

A new folder appears in the pad at once, and you type its name in its row, as when you [rename](#rename) something.

### Drop, copy and move files {#drop-and-paste}

You can bring files into a project with the mouse or the clipboard:

- **From Explorer or Finder:** drop files or folders on a project, a folder or a file in the **Projects** pad, or copy them there and paste them in the pad. OpenDevelop copies them into the project.
- **Within the pad:** drag a file to another folder to move it. Hold Ctrl to copy it. A file that you drag to another project is copied.
- **With the keyboard:** Ctrl+X, Ctrl+C and Ctrl+V work in the pad.

When you drop a file on another file of the project, OpenDevelop asks where it goes. **Below That File** makes it belong to that file, as `Form1.Designer.cs` belongs to `Form1.cs`. **Into Its Folder** puts it beside the file.

A file with the same name is replaced only after a question. When you move, rename, copy, exclude, include or delete a form or a window, its designer and resource files go along.

The pad also shows every file of a project, such as Razor pages, style sheets and images.

This section is from the source and the release notes. I have not tried it.

The pad follows files that another program creates or deletes in a project folder. You can also right-click in the pad and choose **Refresh** to load the tree from disk again.

### Set how a file is built {#file-properties}

Select a file in the **Projects** pad. The **Properties** pad has these settings of the file:

- **Build Action** says what the build does with the file, such as `Compile`, `Content`, `Resource` or `None`. The list holds the actions of the project.
- **Copy to Output Directory** says whether the file is copied beside the program.
- **Custom Tool** and **Custom Tool Namespace** name the tool that makes code from the file, as for [text templates](text-templates.md).

A change is written to the project file at once. This does not apply to C++ projects. I have not tried it yet.

## See the types and members of a file {#types-in-a-file}

You can expand a C# file of a project in the **Projects** pad. Below it are its types, and below a type its members.

- Double-click a type or a member to open the file at that line. One click only selects it.
- Double-click the file itself to open it, as before.
- Enter opens the selected file, too. I have not tried this key yet.

The list follows the editor: when you change the code, it is up to date a moment after you stop typing. You need not save the file.

Code that `#if` leaves out in the project's current configuration is not in the list. A file with only top-level statements has no types to show. Files that belong together, such as `Form1.Designer.cs`,
stay below their main file, above the types.

I tried this with classes, records, enums and interfaces in a test version of 6.0.0 on macOS with Apple silicon, through the IDE's automation. The OpenDevelop developers
tried it on Windows. For a compiled assembly, see [Find a type or a member](assemblies.md#find-a-type).

## Delete files {#delete}

Right-click a file or folder in the **Projects** pad and choose **Delete**. The first time, OpenDevelop also asks
where deleted files go: **Move to Recycle Bin** or **Delete Permanently**. **Cancel** deletes nothing, and the question comes again next time. On macOS and Linux, the recycle bin is the Trash.

OpenDevelop keeps your answer. To change it, use **Use recycle bin when deleting files** in **Tools > Options > General > Load/Save**.
If the recycle bin does not take a file, the file stays where it is.

In the Folder View, **Rename** and **Delete** work for files. The menu of a folder
does not have them.

The Delete key does the same for what you selected, also for several files at once. On a Mac this is the key labelled "delete". A folder stays in
the pad when its last file is deleted.

**Show All Files** in the toolbar of the pad also shows the files that do not belong to the project. To add one, right-click it and choose **Include In Project**.
I tried the button, and the command of the Delete key with the last file of a folder, in a test version of 6.0.0 on macOS through the IDE's automation. I did not try
the key itself, several files, or **Include In Project**.

I tried **Delete** in the menu on macOS with Apple silicon, not on Windows or Linux.

## Remove a file that is missing {#missing-files}

A project can name a file that is no longer on the disk. To take it out of the project, right-click it in the **Projects** pad and choose **Remove** or
**Remove From Project**. I tried **Remove** on macOS.

## References and packages {#references-and-packages}

**Project > Add Reference** adds another project or an assembly to the selected project. **Project > Manage Packages**
installs NuGet packages; see [Building](building.md#packages).

## The startup project {#the-startup-project}

Run and debug start the **startup project**. Right-click a project and choose **Set as StartUp Project** to change it. When
a solution has more than one program, right-click the solution and choose **Configure Startup Projects**.

F5 (debug) and Ctrl+F5 (run without the debugger) always start the startup project, whatever is selected in the **Projects** pad.

On Windows, Ctrl+F5 keeps the window of a console program open until you press a key. I have not tried this. On macOS and Linux, the
program runs in the **Terminal** pad, unless you turn off **Run console programs in the Terminal window, which takes their input** in
**Tools > Options > Debugging**.

F5 debugs every project that is set to **Start**, not only the first one. **Stop** ends all of them, and
**Restart** builds and starts them all again. See [Debug several programs](debugging.md#debug-several-programs). Only one web
page and one Android app are debugged in a run; the other pages open in your normal browser, and another Android app runs
without the debugger. The Debug output names the page that is not debugged.

I tried F5 and **Stop** with two console projects on macOS with Apple silicon, and F5 and Ctrl+F5 with a file or the solution selected on Windows, with test versions of 6.0.0. I did not try **Restart**, web pages or
Android apps.

The **Run Project** and **Run Project without Debugger** commands in the same menu start one project, whichever is the startup
project.

## Dockerfile and Containerfile {#dockerfile-and-containerfile}

A file named `Dockerfile` or `Containerfile` is one of the files of a project. Other files without an
extension, such as `README` and `Makefile`, are not.

A `Dockerfile` that I wrote into a console project's folder outside the IDE appeared by itself.

## Shared projects {#shared-projects}

A shared project (`.shproj`) holds source files that other projects compile as their own. It has no output of its own.
OpenDevelop loads it: it appears in the **Projects** pad with its files, and a project that imports its
`.projitems` file builds them. I tried this with a console project on macOS; the files were written by hand, not created in
the IDE.

## Edit the project file {#edit-the-project-file}

Right-click a project and choose **Edit Project File** to change its `.csproj` in the editor. **Project > Project Options**
has the settings of the project in a window; see [Options of a project](building.md#project-options). Choose **Properties** to see the properties of the selected item.

When you change a file that a project imports, such as `Directory.Build.props`, `Directory.Build.targets` or `Directory.Packages.props`,
the change takes effect without a restart from 6.0.1. This also works for a new file of these names, and for a change by Git or another
editor. OpenDevelop looks at these files when you return to its window, when you save one, and after a Git command in the IDE. For changes
from outside, **Detect external changes to files** in **Tools > Options > General > Load/Save** has to be on, as it is by default.

## Find the files on disk {#find-the-files-on-disk}

Right-click a project or file for these commands:

- **Open Folder in Explorer** shows the folder in your file manager. From 6.0.1, on macOS it is called **Open Folder in Finder**, and on Linux **Open Folder in File Manager**.
- **Open Output Folder** shows where the build writes the program.
- **Open in Terminal** starts a terminal in that folder.

The first two commands use the file manager of your system.
I have not tried them on macOS and Linux.

## Rename {#rename}

Right-click a file, a folder, a project or a solution folder in the **Projects** pad and choose **Rename**. F2 does the same for the
selected item, and you can rename the solution too. Its settings file then gets the new name as well.

You type the new name in the row of the tree:

- The current name is selected, for a file only the part before the first dot.
- Enter takes the new name, and so does a click elsewhere. Escape keeps the old one.
- A name that is not possible is marked while you type, with the reason below it. Enter does nothing then. If you leave the row, the old name stays, and the status bar says why.

I have not tried typing there yet.

A file that is open in the editor stays open under its new name, with the changes that you have not saved. A new name that another file already has changes nothing.

Only the file gets the new name. To rename a class in all files that use it, see [the editor](editor.md#rename).

With test versions of 6.0.0, I renamed a solution, a file, an open file with unsaved changes and a folder on macOS with Apple silicon, through the IDE's automation. I did not try Linux.
