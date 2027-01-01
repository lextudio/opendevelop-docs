# Troubleshooting

Find the symptom, then follow the link. Each entry describes something that happens in OpenDevelop as it is today.

## The build does not start, or it fails at once {#the-build-does-not-start-or-it-fails-at-once}

- **The solution is in Restricted Mode.** A solution that OpenDevelop does not trust can be read and edited, but not built, run,
  debugged or tested. Choose **Tools > Workspace Trust** to trust its folder. See [Your first project](first-project.md#open-a-project-you-already-have).
- **The project needs a newer .NET.** The build uses the SDK selected in **Tools > Options > General > .NET SDK**. If the project
  targets a version of .NET that this SDK does not support, select another SDK, or choose **Add Custom Path** for one in a
  folder. See [Installing OpenDevelop](installation.md#choose-the-net-sdk) and [Building](building.md).
- **The project file is an old one.** OpenDevelop supports only SDK-style projects. See
  [how to recognize and convert an old project](projects.md#sdk-style).

## The build stops with MSB3086 and al.exe {#al-exe}

On Windows, with the [MSBuild of Visual Studio](installation.md#build-tools), a project with resources in a second language,
such as `Strings.de.resx`, can stop with `MSB3086: Task could not find al.exe`. The tool `al.exe` belongs to the .NET Framework
SDK tools. The same happens with MSBuild outside OpenDevelop. Do one of these:

- Install the .NET Framework SDK tools with the Visual Studio Installer.
- Add this to the project file. The .NET SDK then writes these files itself, without `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## The first build takes a long time {#the-first-build-takes-a-long-time}

The first build of a project downloads its NuGet packages, which can take a few minutes. A project that uses OpenAvalon
downloads that too. Later builds are fast. See [Building](building.md#packages).

## The editor marks errors that the build does not have {#the-editor-marks-errors-that-the-build-does-not-have}

Before the first build, the editor can mark types and other names that it does not find yet. The build
downloads the packages and creates the missing code, and then the marks disappear. Build the solution. See
[Your first OpenAvalon program](../ui-framework/first-program.md).

## The design view is empty or says it cannot draw {#the-design-view-is-empty-or-says-it-cannot-draw}

- **A program that has never been built has nothing to show.** Build the solution first. See [Visual designers](designers.md).
- **On macOS and Linux, a program that uses Microsoft WPF cannot be drawn.** The design view says so. Change the project to
  OpenAvalon. See [Migrating a WPF or Windows Forms program](../ui-framework/migrating.md).
- **The project uses a newer OpenAvalon than the IDE.** The design view then asks you to update OpenDevelop. Building and running the program still work.
  See [Updates](installation.md#updates).
- **A Windows form shows boxes instead of its controls.** On a slow computer, the first form that you open after the start of
  the IDE can stay a wire frame, in a project that uses OpenAvalon. The design draws the form by itself when its picture is ready. Your code is not affected.

## A message box stays on the screen on Linux {#message-box-stays}

With X11, a message box over a dialog can stay visible after you choose **OK**, until the next window opens. It does nothing any more, and nothing is lost.
This is a known limit of OpenDevelop 6.0.1.

## Windows flicker or stay black on Linux with Wayland {#wayland}

From 6.0.1, windows are shown in a new way on Wayland, tested on GNOME with the Mesa drivers only. If windows flicker, stay black or stop
updating, start OpenDevelop like this, and [tell us](https://github.com/lextudio/OpenDevelop/issues) your driver and desktop:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

With Wayland, the **Live Visual Tree** button of the Hot Reload badge does not bring OpenDevelop to the front. Switch to its window yourself.

## A menu or key behaves oddly on GNOME {#gnome}

- An open menu stays open after a click on the desktop. Press Escape to close it.
- GNOME uses Ctrl+Alt+F10 itself. For **Force Run to Cursor**, choose another key in **Tools > Options > General > Keyboard**.

## The Unit Tests pad shows no tests, or cannot run them {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

The pad runs tests only through Microsoft.Testing.Platform. A project made from the .NET 10 xUnit, MSTest or NUnit template
uses the older VSTest runner. See [Use Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## A breakpoint is never hit {#a-breakpoint-is-never-hit}

Build the Debug configuration, and build again if the code changed since the last build. See
[Debugging](debugging.md#if-a-breakpoint-is-not-hit).

## No suggestions, or no colors, in a file {#no-suggestions-or-no-colors-in-a-file}

The language of a file is recognized by its extension. Check that first. A solution in Restricted Mode has only basic
coloring. See [Fonts, colors and themes](appearance.md) and [HTML IntelliSense](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Still stuck {#still-stuck}

Open an issue on [GitHub](https://github.com/lextudio/OpenDevelop/issues). Say which version you use, from **Help > About**,
which operating system, and what you did. Questions and ideas are welcome there as well.
