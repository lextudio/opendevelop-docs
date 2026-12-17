# Projects and solutions

A **solution** groups the projects that belong together, and a **project** builds one program or library. The **Projects**
pad shows both as a tree: the solution, its projects, and the files and dependencies of each project. If the pad is not
visible, open it from the **View** menu.

## Open a solution

Choose **File > Open > Project/Solution** (Ctrl+Shift+O) and select a solution file (`.sln` or `.slnx`) or a project file.
A project file opens in a solution of its own. To create a new one, see [Your first project](first-project.md).

## Add to a project

The **Project** menu and the right-click menu of the **Projects** pad share the **Add** commands:

| To do this | Command |
|---|---|
| Create a project in the solution | **Add > New Project** |
| Create a file from a template, such as a class | **Add > New Item** |
| Create an empty file or folder | **Add > New File**, **Add > New Folder** |
| Use a file or folder that already exists | **Add > Add Existing File**, **Add > Add Existing Folder** |

Some commands appear only where they make sense. **Add > New Project**, for example, is offered on a solution.

If you change files outside OpenDevelop, right-click in the pad and choose **Refresh** to load the tree from disk again.

## References and packages

**Project > Add Reference** adds another project or an assembly to the selected project. **Project > Manage Packages**
installs NuGet packages; see [Building](building.md#packages).

## The startup project

Run and debug start the **startup project**. Right-click a project and choose **Set as StartUp Project** to change it. When
a solution has more than one program, right-click the solution and choose **Configure Startup Projects**.

From 6.0.0 RC5, F5 debugs every project that is set to **Start**, not only the first one. **Stop** ends all of them, and
**Restart** builds and starts them all again. See [Debug several programs](debugging.md#debug-several-programs). Only one web
page and one Android app are debugged in a run; the other pages open in your normal browser, and another Android app runs
without the debugger. The Debug output names the page that is not debugged.

I tried F5 and **Stop** with two console projects on macOS with Apple silicon. I did not try **Restart**, web pages or
Android apps.

The **Run Project** and **Run Project without Debugger** commands in the same menu start one project, whichever is the startup
project.

## Dockerfile and Containerfile

From 6.0.0 RC4 a file named `Dockerfile` or `Containerfile` is one of the files of a project. Other files without an
extension, such as `README` and `Makefile`, are not.

The **Projects** pad does not watch the folder of a project. A file that you create there outside the IDE shows after you
right-click the project and choose **Refresh**.

I wrote the four files into the folder of a project that was already loaded, on macOS with Apple silicon, through the IDE's
automation. The pad did not show `Dockerfile` until I chose **Refresh**, and then it showed `Dockerfile` and `Containerfile`.
The list of the project's files had both, also after I closed and opened the solution, and never had `README` or `Makefile`.

## Shared projects

A shared project (`.shproj`) holds source files that other projects compile as their own. It has no output of its own.
From 6.0.0 RC3 OpenDevelop loads it: it appears in the **Projects** pad with its files, and a project that imports its
`.projitems` file builds them. I tried this with a console project on macOS; the files were written by hand, not created in
the IDE.

## Edit the project file

Right-click a project and choose **Edit Project File** to change its `.csproj` in the editor. **Project > Project Options**
has the settings of the project in a window. Choose **Properties** to see the properties of the selected item.

## Find the files on disk

Right-click a project or file for these commands:

- **Open Folder in Explorer** shows the folder in your file manager.
- **Open Output Folder** shows where the build writes the program.
- **Open in Terminal** starts a terminal in that folder.

## Rename

Select the solution and press F2 to rename it.
