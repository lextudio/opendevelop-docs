# Building

## Build commands {#build-commands}

| To do this | Command | Shortcut |
|---|---|---|
| Compile what changed | **Build > Build Solution** | Ctrl+Shift+B (Cmd+Shift+B on macOS) |
| Compile everything again | **Build > Rebuild Solution** | Alt+F8 (Option+F8 on macOS) |
| Delete the build output | **Build > Clean Solution** | |
| Stop a running build | **Build > Abort build** | |

**Abort build** ends `dotnet build` and everything that it started. I have not tried the command for this page.

When a project is selected, the **Build** menu also has commands for that project alone: Ctrl+B (Cmd+B on macOS) builds it and Alt+F9 (Option+F9 on macOS) rebuilds it.

The build uses MSBuild from the .NET SDK that is selected in **Tools > Options > General > .NET SDK**. If a project targets a
version of .NET that this SDK does not support, select another one. On Windows, you can build with the MSBuild of Visual Studio
instead, see [Build Tools on Windows](installation.md#build-tools).

## Configurations {#configurations}

A solution normally has a Debug configuration, which is best for finding mistakes, and a Release configuration, which is
optimized. Choose one in **Build > Set configuration**, and the platform in **Build > Set platform**. To add or change them,
choose **Build > Edit configurations/platforms**.

## Errors and output {#errors-and-output}

The **Error List** pad lists errors, warnings and messages. Double-click an entry to go to the code. The **Output** pad has
the full text of the build; choose the **Build** category if it shows something else. If a pad is not visible, open it with
**View > Error List** or **View > Output**.

![The Error List pad shows an error in Program.cs](images/error-list.png)

## Packages {#packages}

**Project > Manage Packages** finds, installs, updates and removes NuGet packages. It also shows which packages are
deprecated or have known vulnerabilities. **Project > Restore Packages** downloads the packages that the project already
refers to; a build does this too when it is needed.

Where packages come from is set in **Tools > Options > Package Management > Package Sources**. See [NuGet packages](packages.md) for the steps.

## Build options {#build-options}

**Tools > Options > General > Projects and Solutions** sets

- how many projects are built at the same time;
- how much detail the build writes to the **Output** pad;
- what is built before a program starts;
- whether a build stops after the first project that fails.

A solution can contain projects that OpenDevelop could not load. The end of the build output names them, because they were not built.

### Options of a project {#project-options}

The options of a single project are in **Project > Project Options**. Two of its pages:

- **Compiling**, for C# and F#: the options of the compiler, such as conditional symbols and optimization. For F#, also tail calls, the language version, nullable reference types and other flags.
- **Assembly Info**, for C#: the title, the company, the copyright, the versions and the other details of the program file. If the project keeps these values in its source code, the page says so and changes nothing.

All pages show the values that the build really uses, also those from `Directory.Build.props`. Saving writes only what you changed. I have not tried these pages yet.

## If a build does not start {#if-a-build-does-not-start}

A solution in Restricted Mode cannot be built. Choose **Tools > Workspace Trust** if you want to trust its folder.
