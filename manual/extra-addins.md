# Extra AddIns (preview)

The repository [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publishes AddIns that do not ship
in the OpenDevelop package. Install them from the **AddIn Manager** when you need them.

> **Less stable, less support.** These AddIns are less stable than the AddIns that come with OpenDevelop. They also get
> less support. Expect missing parts, untranslated labels and features that do not work on every platform. Report problems
> in the [opendevelop-addins issues](https://github.com/lextudio/opendevelop-addins/issues).

## Install them

OpenDevelop 6.0 trusts `lextudio/opendevelop-addins` out of the box. Its AddIns are listed under **Available** in
**Tools > AddIn Manager**. They come from that repository's GitHub releases as `.odaddin` files.

1. Open **Tools > AddIn Manager**.
2. Select an AddIn in **Available** and choose **Install**. No confirmation dialog appears.
3. Restart OpenDevelop. The AddIn is loaded after the restart.

The notes below are for release `v6.0.0-rc2` of that repository, tried with OpenDevelop 6.0 RC2.

An AddIn that does not support your system is refused. On macOS, **C++ Binding** shows "Cpp Binding cannot be installed here:
it supports only windows, and this is macos."

All 19 other AddIns together take about 370 MB.

## The AddIns

The notes say what happened on macOS (Apple silicon) with OpenDevelop 6.0 RC2. Windows and Linux were not tried.

| AddIn | What it does | Where to find it | Seen on macOS |
|---|---|---|---|
| HTTP Client | Sends requests from `.http` files | **Tools > Send HTTP Request** | Works |
| Resource Editor | Edits `.resx` files | Open a `.resx` file | Works |
| Hex Editor | Shows binary files as hex | Open a binary file | Works |
| Workflow Designer | Designs Windows Workflow Foundation (CoreWF) activities | Open a workflow `.xaml` file | Works |
| MewUI Designer | Designs Aprillz.MewUI windows | Open a `.mxaml` file | Works |
| Class Diagram | Draws the types of a project | **Class Diagram** in the project's context menu | Works, with gaps |
| Profiler | Records CPU and allocation profiles | **Analysis > Profiler** | Works, with gaps |
| Code Coverage | Shows which code the tests ran | **Analysis > Test > Run all tests with code coverage** | Works, with gaps |
| Container Manager | Lists containers and images | **View > Containers** | Partly |
| Database Explorer | Browses database connections | **View > Database Explorer** | Pad opens |
| Chat | Shows local AI coding agent sessions | **View > Chat** | Pad opens |
| Code Quality | Shows dependency matrices of assemblies | **Analysis > Analyze Code Quality** | Partly |
| Icon Editor | Edits `.ico` files | Open a `.ico` file | Does not work |
| AddIn Scout | Browses the loaded AddIn tree | **Tools > AddIn Scout** | Does not work |
| Regular Expressions Toolkit | Tests regular expressions | **Tools > Regular Expressions Toolkit** | Does not work |
| Source Analysis | Checks code with StyleCop | **Analysis > Check current project with StyleCop** | Does not work |
| File Type Registerer | Registers OpenDevelop file types | **Tools > Options > General > File Format Associations** | Does not work |
| Reporting | Designs reports | Open a `.srd` file | Not tried |
| Stride Game Studio | Hosts the Stride asset and scene editors | A Stride project | Not tried |
| C++ Binding | C++ project support | | Windows only |

## Notes per AddIn

### HTTP Client

`.http` files get syntax colouring. Put the caret on a request and choose **Tools > Send HTTP Request**. The response opens
in a new document with the status line, the headers and the body.

This works well with an ASP.NET Core project. The `webapi` template creates `Api.http` with a
`GET {{Api_HostAddress}}/weatherforecast/` request:

1. Run the project with **Run Project without Debugger**. The Output window shows the address, such as
   `Now listening on: http://localhost:5104`. `@Api_HostAddress` at the top of `Api.http` has the same address.
2. Put the caret on the `GET` line and send it. The response shows `HTTP/1.1 200 OK` and the JSON forecast.

Problems seen:

- A request that fails, for example when the host name does not resolve, shows no message. Nothing opens.
- The response document is new and unsaved. A later command that saves open files, such as a build, can open the **Save**
  dialog for it with the name "Untitled". Choose **Cancel** if you do not want to keep the response. OpenDevelop waits until
  you close that dialog.

### Resource Editor

It shows the **Name**, **Type**, **Content** and **Comment** of each resource, with a **Filter** box. The **Type** column can be
too narrow to read; widen it.

### Hex Editor

It shows the offset, the bytes and the text, 16 bytes a row. It has a **Resize to fit current width**
option. The column header labels only the first bytes.

### Workflow Designer and MewUI Designer

Both open with a **Design** and a source view side by side, and a toolbox.

- **Workflow Designer:** the toolbox lists 60 activities, and the status line reports the number of activities in the
  workflow.
- **MewUI Designer:** the preview draws the window.

### Class Diagram

Choose **Class Diagram** in a project's context menu in the **Projects** pad. It creates `<project>.cd` and draws the
project's types. The status line counts the types and their relations.

Properties that a `record` declares in its primary constructor are not shown. Only the properties in the record's body appear.

### Profiler

**Analysis > Profiler > Profile Current Project (CPU)** starts the startup project and shows a small window, "Collecting
samples...". Use the program, then choose **Stop and Show Report**. The report opens as `cpu.nettrace`, with a timeline and a
**Call Tree**. Its files are kept in the `.od/profiling` folder of the solution.

For an ASP.NET Core project most of the call tree was the `dotnet run` process (`Microsoft.DotNet.Cli...`), not the web
application. The profiler was not tried with a console or desktop project.

### Code Coverage

**Analysis > Test > Run all tests with code coverage** builds the tests, runs them with AltCover and opens the **Code Coverage**
pad.

With an xUnit project made from the `xunit` template, the pad listed the test framework's assemblies (`xunit.core`,
`Microsoft.TestPlatform...`) and reported none of their code as visited. The template has no project under test. Coverage of
a separate project under test was not tried.

### Container Manager

The **Containers** pad found Apple's `container` command line tool and showed its version and a count, such as
"1 containers (1 running), 8 images". The list itself stayed empty. **Tools > Container Manager...** was not tried.

### Database Explorer and Chat

- **Database Explorer:** the pad shows **Add connection...** and a **Databases** node. No connection was tried.
- **Chat:** the pad lists sessions of a local agent, such as OpenCode, for the open workspace. With none it says "No local
  sessions were found for this workspace."

### Code Quality

It opens the **Code Quality Analyzer** with a **Dependency Matrix** tab and "Please select an assembly". The button for adding
an assembly shows an untranslated label, `{core:Localize CodeQuality.MainView.AddAssembly}`. Loading an assembly was not
tried.

### AddIns that did not work

- **Icon Editor:** an old 16-colour icon fails with "Value does not fall within the expected range." A 32-bit icon opens and
  lists its size, but the preview is blank.
- **AddIn Scout:** the tab opens, but it is empty.
- **Regular Expressions Toolkit:** it opens as a floating window 25 pixels wide, so its content cannot be seen. **Window >
  Reset Window Layout** does not fix it.
- **Source Analysis:** the check fails with error MSB4036, "The "StyleCopTask" task was not found." A workaround, not
  tried here: add the `StyleCop.Analyzers` package to the project, so the build reports the same rules.
- **File Type Registerer:** its Options page says "The tool window failed to load: Object reference not set to an instance of
  an object." It is meant for Windows.

## Remove an AddIn

Select it in **Installed** and choose **Uninstall** or **Disable**, then restart. See [AddIns](addins.md).
