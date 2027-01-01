---
description: Open and build C++ and C++/CLI projects in OpenDevelop on Windows. What has to be installed, how to check it, and what the error messages mean.
---

# C++ projects

On Windows, the **C++ Binding** AddIn opens and builds C++ projects (`.vcxproj`). This page says what has to be installed for that, how OpenDevelop finds it, and how to find
the fault when a project does not load or build.

You need OpenDevelop 6.0.0 or later and the [AddIn](extra-addins.md). C++ projects cannot be opened on macOS and Linux.

## What you need {#what-you-need}

| Your solution contains | Install with the Visual Studio Installer |
|---|---|
| Only C#, Visual Basic or F# projects | Nothing. The .NET SDK is enough |
| A C++ project | The workload **Desktop development with C++** |
| A C++/CLI project (built with `/clr`) | The same workload, and the individual component **C++/CLI support** for your version of the C++ build tools |

Both Visual Studio and the smaller **Build Tools for Visual Studio** have them. OpenDevelop does not bring them along. Microsoft offers both on its
[download page](https://visualstudio.microsoft.com/downloads/), each with its own [license terms](https://visualstudio.microsoft.com/license-terms/). The Build Tools alone are enough, also for a C# project for .NET 11 that uses a C++/CLI library. To add something later,
see [Modify Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Then choose **File > New > Solution** and search for `C++`. The templates are **C++ Console Program**, **C++ Static Library** and **C++/CLI Class Library**. The new project opens with its source file, `main.cpp` or `MyClass.cpp`.

C and C++ files get their colors from the AddIn. For completion and problems while you type, install the individual component **C++ Clang tools for Windows** as well, or LLVM: the AddIn then uses their language server `clangd`. Restart OpenDevelop after that. Without `clangd`, there is no completion, errors show only after a build, and OpenDevelop does not say why.

## How it works {#how-it-works}

A `.vcxproj` file imports rule files that come only with the C++ build tools. Without them, OpenDevelop cannot even read the project. That is why it does not open, although you
have not started a build.

| Project | What builds it |
|---|---|
| A C++ project | `MSBuild.exe` of the C++ build tools |
| A .NET project that refers to a C++ project, directly or through others | The same `MSBuild.exe`, because the build reads the C++ project too |
| Every other .NET project, also in the same solution | The .NET SDK that you chose in **Tools > Options > .NET SDK**, or the MSBuild of Visual Studio if you [chose that](installation.md#build-tools) |

So a C# project that refers to a C++ project is not necessarily built with the .NET SDK from the options.
For the same reason, `dotnet build` fails for it.

OpenDevelop asks `vswhere`, a program of the Visual Studio Installer, for the installations on your computer. By default, it takes the newest one that has everything it needs. A release comes before a preview. You can also select one, or a folder, in
**Tools > Options > .NET SDK**, see [Build Tools on Windows](installation.md#build-tools). The AddIn follows this choice with OpenDevelop 6.0.1 or later.

## Find the fault {#find-the-fault}

Go through these checks in this order. The commands are for PowerShell.

### 1. Is there an installation? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

This lists the folders of all installations. If the list is empty, or `vswhere.exe` does not exist, nothing was installed with the Visual Studio Installer. A folder that was copied from another computer
is not found.

### 2. Does it have the C++ build tools? {#check-the-tools}

Put a folder from the list in the first line:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

All three have to say `True` for at least one installation. If not, add the workload **Desktop development with C++** in the Visual Studio Installer.

### 3. Does it have C++/CLI? {#check-cpp-cli}

Only for projects that are built with `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

For other platforms, write `x86` or `arm64` in place of `x64`. The path contains the version of the C++ build tools. If you have several versions, the file is needed for the one that builds your project.

### 4. Does the project build outside OpenDevelop? {#build-outside}

Build the same project with the same program:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

The second line is for a C# project that refers to the C++ project.

- **It fails here too:** the fault is in the project or in the installed tools. The message is the same as in any other tool, so you can search for it.
- **It works here, but not in OpenDevelop:** please [report it](https://github.com/lextudio/OpenDevelop/issues), with the text of the **Output** pad.

### 5. After you installed something {#after-an-installation}

Close the solution and open it again. If OpenDevelop had found no tools before, it looks for them again, so you need not restart it.
If it had already found an installation, it keeps using that one: restart OpenDevelop to use a newer Visual Studio that you installed later, or [select it in the options](installation.md#build-tools).

## Messages {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

The project was not loaded. OpenDevelop found no installation that has the C++ compiler, its rule files and `MSBuild.exe`.

1. Install the workload **Desktop development with C++** with the Visual Studio Installer.
2. Open the solution again.
3. If the message comes back, do the [first](#check-the-installation) and the [second check](#check-the-tools).

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

The C++ build tools are there, but the part for `/clr` is missing for the platform that you build.

1. In the Visual Studio Installer, choose **Modify** and then **Individual components**.
2. Search for `C++/CLI`, and select the support for the version of your C++ build tools.
3. Build again. If the message comes back, do the [third check](#check-cpp-cli). Look at the version in the path.

### MSB4278 {#msb4278}

This says that an imported file does not exist and appears to be part of a Visual Studio component. The .NET SDK tried to read a C++ project. You see it when you use `dotnet build` for a C++ project, or for a project that refers to one. Use
`MSBuild.exe` as in the [fourth check](#build-outside).

If it appears in OpenDevelop itself, check that you have 6.0.0 or later.

### NETSDK1145 {#netsdk1145}

This says that a pack of the .NET SDK is missing. With a C++ project, the usual reason is the platform: without one, the C++ project counts as a project for Win32, and the .NET SDK has no such pack for it. Name the platform,
for example `-p:Platform=x64`.

OpenDevelop names the platform itself. If you see the message there, or it stays with a platform, look for a second reason: Microsoft says that it often comes from a .NET SDK that is newer than the one in Visual Studio, in C++/CLI projects. Its [page about NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) says what to do.

## What does not work {#limits}

- C++ projects work on Windows only.
- You cannot debug a plain C++ program with F5. Run it with Ctrl+F5. You can debug the [C++ library of a C# program](debugging.md#native-code).
- A new C++ solution can open with a tab that says it was created with a previous version. There is nothing to upgrade: close the tab.
- C++/CLI is for libraries. .NET has no support for C++/CLI programs.
- The C# editor completes the types of a C++/CLI library after you have built it for the first time.

The developers tried a C# project for .NET 11 with a reference to a C++/CLI project on Windows, with Build Tools 2026 18.11 and .NET SDK 11.0.100, without Visual Studio. It built, ran, and stopped at breakpoints in the C# code with F5, and the C# editor completed the types of the library.
Older versions were not tried. They also built a console program and a static library in Debug and Release, ran the program, and double-clicked compiler errors in the **Error List**.
With the AddIn of release `v6.0.0-rc12`, they built the console program on a computer without `clangd`: colors and the **Error List** worked.
The rest of this page, `clangd` itself included, is from the source of the AddIn. I have not tried it myself.
