# UI framework

OpenAvalon brings a familiar WPF programming model to desktop, mobile and browser targets. OpenDevelop itself uses
OpenAvalon to run its WPF-based IDE on Windows, macOS and Linux. OpenAvalon packages are preview releases; test your
application on each target before planning a release.

[Explore OpenAvalon](/openavalon/) or read on for its relationship to LibreWPF, LibreWinForms and ProGPU.

## Start here

1. [Your first LibreWPF program](first-program.md): create a small program and run it on your system.
2. [Migrating a WPF or Windows Forms program](migrating.md): change an existing project step by step.
3. [OpenAvalon](openavalon.md): the independently maintained framework, including XAML compilation, mobile hosts and accessibility.
4. [Use the OpenAvalon packages](use-openavalon.md): add the package source and turn on the XAML source generator.

## The four projects

![A program uses LibreWPF, LibreWinForms or both. Both draw with ProGPU, which uses Metal, Vulkan or Direct3D 12.](diagrams/projects.svg)

| Project | What it is |
|---|---|
| [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) | WPF for Windows, macOS and Linux |
| [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) | Windows Forms for Windows, macOS and Linux |
| [ProGPU](https://github.com/wieslawsoltes/ProGPU) | The graphics engine below both |
| [OpenAvalon](https://github.com/lextudio/openavalon) | LeXtudio's independently maintained UI framework, built on the work of the other projects |

LibreWPF, LibreWinForms and ProGPU are led by Wiesław Šoltés, and their packages are on
[nuget.org](https://www.nuget.org/packages/LibreWPF.Sdk). OpenAvalon is run by LeXtudio, like OpenDevelop. This section calls
the first three the *main projects*. All of them use the MIT License.

### LibreWPF

LibreWPF starts from the source code of Microsoft's WPF. It keeps the part that is written in C#: layout, controls, data
binding, styles and XAML. Wiesław Šoltés chose ProGPU to render that WPF layer across platforms. This is a strong
architectural choice: it builds on WPF’s existing application model while giving it a cross-platform graphics engine.
Existing XAML, code and libraries can often be reused, though compatibility depends on the application.

### LibreWinForms

LibreWinForms does the same for Windows Forms. It keeps the controls and the application model, and replaces the calls to
the Windows user interface and to GDI+. LibreWPF and LibreWinForms can be used together in one program.

### ProGPU

ProGPU draws shapes, text and images with the graphics processor. It uses WebGPU, which works on top of Metal, Vulkan and
Direct3D 12. You normally do not use ProGPU directly: LibreWPF and LibreWinForms bring it with them.

## Compared with Microsoft's WPF and Windows Forms

| | Microsoft | LibreWPF and LibreWinForms |
|---|---|---|
| Systems | Windows | Windows, macOS and Linux |
| State | Supported product | Preview |
| Part of the .NET SDK | Yes | No, the project file names a NuGet package |
| Printing and accessibility | Yes | Vary by distribution and platform; see [OpenAvalon](openavalon.md) |

If your program only has to run on Windows, stay with Microsoft's version. OpenDevelop works with both. The design view of
a project that uses Microsoft's version is available on Windows only.

## Getting help

Questions, ideas and bug reports are all welcome as GitHub issues:

- in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), if it is about the IDE, or if you are not sure;
- in [LibreWPF](https://github.com/wieslawsoltes/LibreWPF/issues),
  [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms/issues) or
  [ProGPU](https://github.com/wieslawsoltes/ProGPU/issues), if it happens with the upstream LibreWPF, LibreWinForms or ProGPU packages;
- in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues) as well, if it happens with the packages of OpenAvalon.
