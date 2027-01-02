# Extra AddIns (preview)

The repository [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publishes AddIns that do not ship
in the OpenDevelop package. Install them from the **AddIn Manager** when you need them.

> **Less stable, less support.** These AddIns are less stable than the AddIns that come with OpenDevelop. They also get
> less support. Expect missing parts, untranslated labels and features that do not work on every platform. Report problems
> in the [OpenDevelop issues](https://github.com/lextudio/OpenDevelop/issues).

## Install them {#install-them}

OpenDevelop 6.0 trusts `lextudio/opendevelop-addins` out of the box. Its AddIns are listed under **Available** in
**Tools > AddIn Manager**. They come from that repository's GitHub releases as `.odaddin` files.

1. Open **Tools > AddIn Manager**.
2. Select an AddIn in **Available** and choose **Install**. No confirmation dialog appears.
3. Restart OpenDevelop. The AddIn is loaded after the restart.

The manager offers the newest release of the repository. If it still shows an older one, or does not show a new AddIn, choose **Refresh**: the list can come from an earlier visit.

The current release is `v6.0.2`, and it works with OpenDevelop 6.0.0 and later. It adds nine AddIns: Python, PowerShell, the
Firefox debugger, the .NET MAUI designer, Aspire, Azure Functions, AWS Lambda, Google Cloud and Copilot CLI for Chat. The other
AddIns are the same as in `v6.0.1`. The release notes of [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) and
[v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) list the changes and the known problems.

An AddIn that does not support your system is not installed. On macOS, **C++ Binding** shows "Cpp Binding cannot be installed
here: it supports only windows, and this is macos." **File Type Registerer** is not installed on macOS either.

The 29 AddIns of `v6.0.2` are together a download of about 330 MB. The Uno and WinUI designer is 117 MB of it, the .NET MAUI designer
87 MB and Stride Game Studio 70 MB.

## The AddIns {#the-addins}

I installed 14 AddIns of `v6.0.1` in OpenDevelop 6.0.1 on macOS (Apple silicon): all but Profiler, Code Coverage, Container Manager, File Type Registerer, Stride Game Studio and C++ Binding. All of them loaded. Where the last column names `v6.0.1`, I saw it there. The rest is from earlier test builds and release candidates, on macOS if no other system is named. On Windows, the developers installed three AddIns of release
`v6.0.0-rc12` with the AddIn Manager, in a late test version of 6.0.0: C++ Binding, Reporting and Workflow Designer. All three loaded. Slightly older builds of the others loaded there too. On Ubuntu, the developers installed Workflow Designer and Code Coverage with the AddIn Manager: they used Workflow Designer, with its dialogs over a floating window, and Code Coverage only loaded.

| AddIn | What it does | Where to find it | What was seen |
|---|---|---|---|
| [Python](python.md) | Completion, running, debugging and tests for Python | Open a `.py` file | Colors and the message about ty |
| [PowerShell](powershell.md) | Completion, running and debugging of scripts | Open a `.ps1` file | Completion works |
| [Firefox debugger](web-projects.md#debug-in-firefox) | Debugs pages in Firefox | A `launch.json` configuration of type `firefox` | Is offered for a folder |
| [.NET MAUI designer](maui-designer.md) | Designs MAUI pages | Open a MAUI `.xaml` file | Works, with gaps |
| [Copilot CLI for Chat](chat.md#github-copilot) | Adds GitHub Copilot to Chat | **View > Chat** | Is listed as an agent |
| HTTP Client | Sends requests from `.http` files | **Tools > HTTP Client** | Works |
| Resource Editor | Edits `.resx` files | Open a `.resx` file | Works |
| Regular Expressions Toolkit | Tests regular expressions | **Tools > Regular Expressions Toolkit** | Works |
| [Hex Editor](#hex-editor) | Shows binary files as hex | **Open With...** on a file in **Projects** | Works |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Designs Windows Workflow Foundation (CoreWF) activities | Open a workflow `.xaml` file | Works |
| MewUI Designer | Designs Aprillz.MewUI windows | Open a `.mxaml` file | Works |
| [GTK Designer](#gtk-designer) | Designs windows for GTK 4 | Open a `.ui` file for GTK 4 | Works on Windows; `v6.0.1` on macOS too |
| [Uno and WinUI Designer](#uno-and-winui-designer) | Designs XAML for Uno Platform and WinUI | Open a `.xaml` file of such a project | New in `v6.0.1` |
| Class Diagram | Draws the types of a project | **Class Diagram** in the project's context menu | Works, with gaps |
| Profiler | Records CPU and allocation profiles | **Analysis > Profiler** | Works, with gaps |
| Code Coverage | Shows which code the tests ran | **Analysis > Test > Run all tests with code coverage** | Works, with gaps |
| Container Manager | Lists containers and images | **View > Containers** | Partly |
| [Google Cloud](google-cloud.md) | Shows `gcloud`, Cloud Run services and logs, and deploys to Cloud Run | **Tools > Google Cloud...** | Opens |
| [AWS Lambda](aws-lambda.md) | Shows `aws`, Lambda functions and logs, and deploys to Lambda | **Tools > AWS Lambda...** | Opens |
| [Azure Functions](azure-functions.md) | Creates and runs Azure Functions projects locally | **Tools > Azure Functions...** | Opens |
| [Aspire](aspire.md) | Creates Aspire apps, runs the AppHost and attaches the debugger | **Tools > Aspire...** | Works, with gaps |
| Database Explorer | Browses database connections | **View > Database Explorer** | Pad opens |
| Code Quality | Shows dependency matrices of assemblies | **Analysis > Analyze Code Quality** | Opens |
| Icon Editor | Edits `.ico` files | Open a `.ico` file | Works on Windows; `v6.0.1` shows an icon on macOS too |
| AddIn Scout | Browses the loaded AddIn tree | **Tools > AddIn Scout** | Works in `v6.0.1` |
| File Type Registerer | Registers OpenDevelop file types | **Tools > Options > General > File Format Associations** | Windows only |
| [Reporting](#report-designer) | Designs reports | Open a `.srd` file | Works on Windows, with gaps; `v6.0.1` opens one on macOS |
| [Stride Game Studio](#stride-game-studio) | Hosts the Stride asset and scene editors | Open the `.sdpkg` file of a Stride game | Works, with gaps |
| [C++ Binding](cpp-projects.md) | Opens and builds C++ projects | Open a `.vcxproj` file | Works on Windows, with gaps. Windows only |

For the nine AddIns new in `v6.0.2`, the developers installed all nine with the AddIn Manager in OpenDevelop 6.0.2 on Ubuntu
(ARM64). All were listed and loaded. The last column says what was seen there. The pages of the AddIns say more.

## Notes per AddIn {#notes-per-addin}

### HTTP Client {#http-client}

`.http` files get syntax colouring. Put the caret on a request and choose **Tools > HTTP Client > Send HTTP Request**, or
the same command in the right-click menu. The response opens in a new document with the status line, the headers and the body.

All commands of this AddIn are in **Tools > HTTP Client**.

This works well with an ASP.NET Core project. The `webapi` template creates `Api.http` with a
`GET {{Api_HostAddress}}/weatherforecast/` request:

1. Run the project with **Run Project without Debugger**. The Output window shows the address, such as
   `Now listening on: http://localhost:5104`. `@Api_HostAddress` at the top of `Api.http` has the same address.
2. Put the caret on the `GET` line and send it. The response shows `HTTP/1.1 200 OK` and the JSON forecast.

The response document opens unchanged, so **Save All** and builds do not ask you to save it.

A request that fails shows an error window with the reason, such as "Request failed: Connection refused (127.0.0.1:18766)".
Choose **Continue** to close it.

### Resource Editor {#resource-editor}

It shows the **Name**, **Type**, **Content** and **Comment** of each resource, with a **Filter** box.

### Hex Editor {#hex-editor}

A binary file opens in the text editor. To see it as hex, right-click it in the **Projects** pad, choose **Open With...** and then **Hex editor**.

The hex editor shows the offset, the bytes and the text, 16 bytes a row, with column labels `0` to `F`. When the editor is narrow, a
horizontal scroll bar moves the bytes and the text, and the offset column stays in place.

The text column shows one character for each byte: printable ASCII characters as they are, and a dot for any other byte.

Drag across bytes in either column to select them. The selection is highlighted in that column and outlined in the other one.
Clicking a byte puts the caret on it, and a dotted box marks the same byte in the other column. Both work when the view is
scrolled. Copying bytes was not tried.

### Workflow Designer and MewUI Designer {#workflow-designer-and-mewui-designer}

Both open with a **Design** and a source view side by side, and a toolbox.

- **Workflow Designer:** Create a workflow from one of its templates, or open a `.xaml` file that has one. In a console project the toolbox of `v6.0.1` lists 43 activities, and the status line reports the number of activities in the
  workflow.
- **MewUI Designer:** the preview draws the window.

With `v6.0.1` on macOS, I added a workflow from the template to a console project, added a **WriteLine** activity and ran it to the end. I also opened a `.mxaml` file.

**Find a fault in a workflow.** Select an activity and choose the button **Breakpoint** above the design (Ctrl+E, B), then **Run**. The buttons beside it go on:

| Button | What it does | Keys |
|---|---|---|
| **Continue** | Runs on to the next breakpoint | Ctrl+E, D |
| **Step** | Goes to the next activity, also an inner one | Ctrl+E, S |
| **Step Over** | Goes to the next activity on the same level and runs the inner ones without a stop | |
| **Step Out** | Runs until the activity around this one is left | |

A breakpoint stops before its activity runs, and it stays with the activity when you change the workflow. Steps of a flowchart that are not connected are shown too. The developers tried a breakpoint and **Step Over** with release `v6.0.0-rc12` on Windows. The other buttons and the rest of this paragraph follow the notes of the release and the source.

The design shows the activity at which a run stops.

The engine that runs the workflow comes from [Rehosted Workflow Designer](/openavalon/showcase#rehosted-workflow-designer) by Andrei Oros.

### GTK Designer {#gtk-designer}

It adds a **Design** tab to `.ui` files that are made for GTK 4. Files for GTK 3 open in the text editor only. GTK 4 has to be installed on your computer.

An object that you rename in the designer gets the new name in the code too, and **Undo** takes both back. The developers opened a window with the designer on Windows. I have not tried it.

While you drag a control inside a box, a line shows where it will go. This needs OpenDevelop 6.0.1.

### Uno and WinUI designer {#uno-and-winui-designer}

It is the XAML designer for Uno Platform projects on Windows, macOS and Linux, and for WinUI projects on Windows, with Hot Reload.
Build the project before you open its XAML. The preview of a WinUI project is always light. In **Tools > Options**, keep the Surface host,
which is the default: the Microsoft WinUI host is not part of the AddIn. I installed this AddIn but did not open a project with it.

### Report designer {#report-designer}

The AddIn **Reporting** designs reports, which are `.srd` files. Choose **File > New > File** and search for `report` to create an empty one. A report has three tabs: the design, its XML in **XmlView**, and a preview in **WpfPreview**.

You work with the mouse:

- **Add an item:** drag it from the **Toolbox** pad onto a section, or select it there and draw it. There are `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` and `Image`.
- **Change it:** move it, also into another section, or drag its handles. Draw a frame around several items to select them. The **Properties** pad shows what they have in common.
- **More commands:** right-click an item for **Cut**, **Copy**, **Paste**, **Delete** and **View Code**. On an empty place of a section, only **Paste** is there. The sections themselves cannot be deleted.

A report from SharpDevelop 4 keeps what this designer does not know when you save it.

**Groups and sorting** are edited in **Properties** or in a dialog. The preview shows sample rows, not data from your database, and it exports to PDF.

What does not work as you may expect:

- `sum()` in the page footer adds up all rows of the report, not those of the page, as in SharpDevelop 4.
- An item with a text of more than 200 characters may fail to be deleted.
- **File > Open** by its keys, Ctrl+O, does nothing while the design has the focus. Click another pad first.

With `v6.0.1` on macOS, I opened a report made from the template in the designer. I did not edit it.

The developers tried the rest on Windows with their own builds of OpenDevelop and the AddIn. With release `v6.0.0-rc12`, they moved an item, saved the report and opened the right-click menu. The last two points of the list were seen with that release.

### Stride Game Studio {#stride-game-studio}

The OpenDevelop developers opened scenes with release `v6.0.0-rc9` on macOS. Only one Stride game can be open at a time.

A game that was made with an older version of Stride needs an upgrade, for example from 4.3 to 4.4. OpenDevelop asks first and lists what changes:

- **Skip** changes nothing. The game does not open.
- **Upgrade** changes the project and opens the game. The original project file is kept in a folder `.stride-backup-` with the time, beside the game.

An upgrade can break assets, so commit or copy the game before. Restart OpenDevelop after **Skip**: in release `v6.0.0-rc9`, until then no Stride game opens,
although the message says that you can close the file and open it again.

I tried both answers with a small game without assets, in a test version of OpenDevelop 6.0.0 on macOS with Apple silicon.

### Class Diagram {#class-diagram}

Choose **Class Diagram** in a project's context menu in the **Projects** pad. It creates `<project>.cd` and draws the
project's types. The status line counts the types and their relations.

Properties that a `record` declares in its primary constructor are not shown. Only the properties in the record's body appear.

### Profiler {#profiler}

**Analysis > Profiler > Profile Current Project (CPU)** starts the startup project and shows a small window, "Collecting
samples...". Use the program, then choose **Stop and Show Report**. The report opens as `cpu.nettrace`, with a timeline and a
**Call Tree**. Its files are kept in the `.od/profiling` folder of the solution.

For an ASP.NET Core project most of the call tree was the `dotnet run` process (`Microsoft.DotNet.Cli...`), not the web
application. The profiler was not tried with a console or desktop project.

### Code Coverage {#code-coverage}

**Analysis > Test > Run all tests with code coverage** builds the tests, runs them with AltCover and opens the **Code Coverage**
pad.

With an xUnit project made from the `xunit` template, the pad listed the test framework's assemblies (`xunit.core`,
`Microsoft.TestPlatform...`) and reported none of their code as visited. The template has no project under test. Coverage of
a separate project under test was not tried.

### Container Manager {#container-manager}

The **Containers** pad found Apple's `container` command line tool and showed its version and a count, such as
"1 containers (1 running), 8 images". The list itself stayed empty. **Tools > Container Manager...** was not tried.

The AddIn also colors Dockerfiles. See [Dockerfile highlighting and completion](dockerfile.md).

**Debug a .NET project in a container.** I have not tried this. The project must target .NET 10 or newer.

- **Add Container Launch Profile** in the context menu of a project writes a launch profile with `"commandName": "Docker"`. With that
  profile, F5 debugs the project in a new Linux container, and Ctrl+F5 runs it there. The container is removed when the program ends.
- **Attach Debugger** in the list of containers connects the debugger to a .NET program in a running container.
- C# [Hot Reload](debugging.md#change-code-while-it-runs) works in a container. With F5 it needs nothing extra. With **Attach Debugger**, the container must have been started with
  `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`, and it must run the same build that is in the output folder of the project. If not, the
  **Debug** output has a line that starts with "No Hot Reload:" and gives the reason, and you can debug without it.
- Right after you open a project, its references are still being loaded. OpenDevelop can then ask you to apply the change again in a moment.

Hot Reload was tested with a .NET 10 console app in Apple's `container` on macOS with Apple silicon. Web projects, Docker, Podman, Windows
and Linux were not tested.

### Database Explorer {#database-explorer-and-chat}

The pad shows **Add connection...** and a **Databases** node. The developers made a connection to SQLite on Linux and macOS. I have not tried one.

[Chat](chat.md) is part of OpenDevelop and not an AddIn that you install.

### Code Quality {#code-quality}

It opens the **Code Quality Analyzer** with a **Dependency Matrix** tab, the buttons **Add Assembly** and **Add Current Project
Assembly**, and "Please select an assembly". Loading an assembly was not tried.

### Regular Expressions Toolkit {#regular-expressions-toolkit}

It opens as a document tab. Type a pattern in **Regex** and some text in the box below, then choose **Find**. The matches are
listed with their **Value**, **Index**, **End**, **Length** and **Groups**. Only **Find** was
tried.

### AddIn Scout {#addin-scout}

The tab opens with the list of AddIns and their paths on the left and details on the right.

### Icon Editor {#addins-that-did-not-work}

It shows the pictures of an icon in all sizes and color depths. The developers tried it on Windows, and I opened an icon with `v6.0.1` on macOS.

### StyleCop rules {#stylecop}

The Source Analysis AddIn, which checked code with StyleCop, is no longer released. If you have it, remove it in the **AddIn Manager**. It is not needed: [add the NuGet package](packages.md#add-a-package) `StyleCop.Analyzers` to
your C# project. When you build, the compiler reports the rules as warnings with numbers such as SA1300.
I tried version 1.2.0-beta.556 of the package with a small console project on macOS and `dotnet build`, not in the IDE.

## Remove an AddIn {#remove-an-addin}

Select it in **Installed** and choose **Uninstall** or **Disable**, then restart. See [AddIns](addins.md).
