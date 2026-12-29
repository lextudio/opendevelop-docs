# UI framework

OpenAvalon brings a familiar WPF programming model to desktop, mobile and browser targets. OpenDevelop itself uses
OpenAvalon to run its WPF-based IDE on Windows, macOS and Linux. OpenAvalon packages are preview releases; test your
application on each target before planning a release.

[Explore OpenAvalon](/openavalon/) for what it provides on each platform.

## Start here {#start-here}

1. [Your first OpenAvalon program](first-program.md): create a small program and run it on your system.
2. [Migrating a WPF or Windows Forms program](migrating.md): change an existing project step by step.
3. [OpenAvalon](openavalon.md): what it provides, including XAML compilation, mobile and browser hosts, accessibility and printing.
4. [Use the OpenAvalon packages](use-openavalon.md): add the package source and turn on the XAML source generator.

## What it is made of {#what-it-is-made-of}

OpenAvalon runs WPF programs and Windows Forms programs on Windows, macOS and Linux, and WPF programs on iOS, Android and in the
browser, in WebAssembly. A program can use WPF, Windows Forms or both. The graphics engine below them draws with Metal, Vulkan or
Direct3D 12, and in the browser with WebGPU. You normally do not choose the parts yourself: the `OpenAvalon.Sdk` brings them.

OpenAvalon is maintained by LeXtudio, like OpenDevelop. Its own code uses the [MIT License](https://github.com/lextudio/openavalon/blob/main/LICENSE); the
[third-party notices](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) list the projects it includes and
their licenses.

## Where it comes from {#where-it-comes-from}

OpenAvalon brings together the code of three open-source projects by Wiesław Šoltés: LibreWPF, LibreWinForms and ProGPU. They
are MIT licensed, and we are grateful for them. LeXtudio adds its own design work and patches, takes in new work from these
projects, offers its changes back to them, and publishes packages that fit each other.

## Compared with Microsoft's WPF and Windows Forms {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Systems | Windows | Windows, macOS and Linux |
| State | Supported product | Preview |
| Part of the .NET SDK | Yes | No, the project file names the `OpenAvalon.Sdk` package |
| Printing and accessibility | Yes | Vary by distribution and platform; see [OpenAvalon](openavalon.md) |

OpenDevelop works with both. For a new project, consider starting with `OpenAvalon.Sdk`, also when the program is for Windows
first: it works best with OpenDevelop. The project templates are included, the design view works on Windows, macOS and Linux,
and the program can run on the other systems later. [Your first OpenAvalon program](first-program.md) shows how to start.

Choose Microsoft's version if you need a supported product rather than a preview. The design view of a project that uses it is
available on Windows only.

## Getting help {#getting-help}

Questions, ideas and bug reports are all welcome as [GitHub issues in OpenDevelop](https://github.com/lextudio/OpenDevelop/issues),
whether they are about the IDE or about OpenAvalon. Include the package version, the operating system and architecture, and a
small program that reproduces the problem.
