# OpenDevelop user manual

This manual is for people who use OpenDevelop to write programs. It describes version 6.0.2 on
Windows, macOS and Ubuntu, the [supported systems](installation.md#supported-systems). Other Linux distributions are best effort.

## Start here {#start-here}

1. [Installing OpenDevelop](installation.md): download it, start it and choose a .NET SDK.
2. [Your first project](first-project.md): create, build and run a console app.
3. [Projects and solutions](projects.md): open a solution, add files and references, and choose the startup project.

The pages below are grouped by what you need: tutorials teach by doing, how-to guides help with a task, and reference
pages list facts to look up.

## Tutorials {#tutorials}

- [Your first project](first-project.md): create, build and run a console app.
- [Several projects in one solution](several-projects.md): add a class library, reference it, and run.
- [Walkthroughs](walkthroughs.md): short guides for C#, desktop, web and mobile programs, debugging, Git, Chat and add-ins.

## How-to guides {#everyday-work}

### Set up {#setting-up-the-ide}

- [Installing OpenDevelop](installation.md): download it, start it and choose a .NET SDK.
- [OpenDevelop in the browser](web.md): use the IDE in Chrome or Edge without installing it (preview), and where your files are.
- [Put the web version on your own server](web-server.md): serve it from an address of your own.
- [Fonts, colors and themes](appearance.md): the IDE theme, the editor font and the colors of the code.
- [Windows, pads and layouts](windows.md): show and hide pads, save and apply layouts, and where layouts are stored.
- [AddIns](addins.md): install, update and remove AddIns with the AddIn Manager.
- [Extra AddIns (preview)](extra-addins.md): the AddIns of the opendevelop-addins repository.
- [HTML IntelliSense](html-intellisense.md): install the language server for HTML files.
- [Dockerfile highlighting and completion](dockerfile.md): color Dockerfiles and install their language server.

### Write code {#write-code}

- [Projects and solutions](projects.md): open a solution, add files and references, and choose the startup project.
- [Editing code](editor.md): completion, navigation, search, refactoring and formatting.
- [Bookmarks](bookmarks.md): mark lines and jump between them.
- [Chat and AI code completion](chat.md): work with a coding agent that you install yourself.
- [Translate .resx files](translator.md): edit translations and check them.
- [Translate many files together](translation-projects.md): one list, with the same terms, for all files of an app.
- [Search](search.md): find text in files and read the Search Results pad.
- [NuGet packages](packages.md): add, remove and restore the packages of a project.
- [Text templates (T4)](text-templates.md): run `.tt` templates that write code or text.
- [Visual designers](designers.md): the design view of XAML files and forms.
- [F# projects](fsharp.md): what works in F#, the order of files, scripts, tests and debugging.
- [Visual Basic and F# with WPF and Windows Forms](vb-fsharp-desktop.md): templates, the designer and a build limit.
- [C++ projects](cpp-projects.md): what to install on Windows, and what the error messages mean.
- [Python](python.md): completion, running, debugging and tests for Python (preview AddIn).
- [PowerShell](powershell.md): write, run and debug scripts and Pester tests (preview AddIn).
- [.NET MAUI designer](maui-designer.md): design MAUI pages on macOS, Windows and Linux (preview AddIn).

### Build, run and test {#build-run-and-test}

- [Building](building.md): build commands, configurations, errors and packages.
- [Errors and tasks](problems.md): the Error List and Task List pads.
- [Debugging](debugging.md): breakpoints, stepping, variables and launch profiles.
- [Unit testing](unit-testing.md): find, run and debug tests with the Unit Tests pad.
- [Web projects](web-projects.md): create and run ASP.NET Core projects: Web API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK and emulators](android.md): the Android SDK Manager and the Device Manager.
- [Android apps](android-apps.md): build an Android app and run it in the emulator, from the command line and with Debug.
- [iOS apps](ios-apps.md): build an iOS app and run it in the Simulator, from the command line and with Debug.
- [Publish a program](publishing.md): make a disk image, a package, an Android app or a folder for a web server.
- [Read an assembly without its source](assemblies.md): open a .dll or .exe as a read-only project of C# files.
- [Use OpenDevelop as an ILSpy replacement](ilspy.md): search, Analyze, metadata, IL, comparing and PDB files.

### Other tools {#other-tools}

- [Git](git.md): see changed files and lines, commit, compare and read the history.
- [GitHub](github.md): sign in, and clone and open a repository.
- [The terminal](terminal.md): a command line inside the IDE.
- [C# and F# Interactive](interactive.md): run code as you enter it, without a project.
- [Google Cloud](google-cloud.md): see Cloud Run services and logs, and deploy to Cloud Run with `gcloud` (preview AddIn).
- [AWS Lambda](aws-lambda.md): see Lambda functions and logs, and deploy to Lambda with `dotnet lambda` (preview AddIn).
- [Azure Functions](azure-functions.md): create and run Azure Functions projects locally with Core Tools (preview AddIn).

### Fix problems {#fix-problems}

- [Troubleshooting](troubleshooting.md): what to do when a build, the designer, the tests or the editor do not work.

## Reference {#reference}

- [Project types and languages](templates.md): the New Project window and which template fits which job.
- [Keyboard shortcuts](shortcuts.md): the shortcuts of the menus in one place.
- [The Options window](options.md): what each page of Tools > Options is for, with links to the pages that explain them.
- [Start Page and the Help menu](start-page.md): reopen recent solutions, the Web links and the About window.

## Explanation {#explanation}

- [The .NET runtime and the .NET SDK](dotnet-sdks.md): which .NET runs the IDE and which one builds your projects.
- [Why OpenDevelop asks whether you trust a folder](workspace-trust.md): what Restricted Mode stops, and why.
- [How code gets its colors](coloring.md): the grammar, the language service and the settings for each.

## Write a page {#write-a-page}

If a page is missing or wrong, see [CONTRIBUTING.md](../CONTRIBUTING.md).

## Getting help {#getting-help}

Questions, ideas and bug reports are all welcome as
[GitHub issues](https://github.com/lextudio/OpenDevelop/issues). Say which version you use, from **Help > About**, and which
operating system.

## Conventions {#conventions}

**Build > Build Solution** means: open the **Build** menu and choose **Build Solution**. **Tools > Options** opens the
options window; the names after it are the category and the page in that window.

Shortcuts are written for Windows and Linux. On macOS, Command works in place of Ctrl, so Ctrl+S is also Command+S. macOS
keeps some shortcuts for itself, so a few commands have another key there: **Run without debugger** is Alt+F5. You can change any
shortcut in **Tools > Options > General > Keyboard**.

From 6.0.1, the keys are those of Visual Studio, unless you choose another [key scheme](shortcuts.md).
