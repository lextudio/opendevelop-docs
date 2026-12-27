# Troubleshooting

Find the symptom, then follow the link. Each entry describes something that happens in OpenDevelop as it is today.

## The build does not start, or it fails at once

- **The solution is in Restricted Mode.** A solution that OpenDevelop does not trust can be read and edited, but not built, run,
  debugged or tested. Choose **Tools > Workspace Trust** to trust its folder. See [Your first project](first-project.md#open-a-project-you-already-have).
- **The project needs a newer .NET.** The build uses the SDK selected in **Tools > Options > General > .NET SDK**. If the project
  targets a version of .NET that this SDK does not support, select another SDK, or choose **Add Custom Path** for one in a
  folder. See [Installing OpenDevelop](installation.md#choose-the-net-sdk) and [Building](building.md).
- **The project file is an old one.** OpenDevelop supports only SDK-style projects. See
  [how to recognize and convert an old project](projects.md#sdk-style).

## The first build takes a long time

The first build of a project downloads its NuGet packages, which can take a few minutes. A project that uses OpenAvalon
downloads that too. Later builds are fast. See [Building](building.md#packages).

## The editor marks errors that the build does not have

Before the first build, the editor marks types it cannot find yet, and `InitializeComponent` in WPF projects. The build
downloads the packages and creates the missing code, and then the marks disappear. Build the solution. See
[Your first OpenAvalon program](../ui-framework/first-program.md).

## The design view is empty or says it cannot draw

- **A program that has never been built has nothing to show.** Build the solution first. See [Visual designers](designers.md).
- **On macOS and Linux, a program that uses Microsoft WPF cannot be drawn.** The design view says so. Change the project to
  OpenAvalon. See [Migrating a WPF or Windows Forms program](../ui-framework/migrating.md).

- **A Windows form shows boxes instead of its controls.** On a slow computer, the first form that you open after the start of
  the IDE can stay a wire frame, in a project that uses OpenAvalon. Select any control, and the form is drawn. Your code is not
  affected. This is a known problem in 6.0.0 RC11. From RC12, the design draws the form by itself when its picture is ready.

## The Unit Tests pad shows no tests, or cannot run them

The pad runs tests only through Microsoft.Testing.Platform. A project made from the .NET 10 xUnit, MSTest or NUnit template
uses the older VSTest runner. See [Use Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## A breakpoint is never hit

Build the Debug configuration, and build again if the code changed since the last build. See
[Debugging](debugging.md#if-a-breakpoint-is-not-hit).

## No suggestions, or no colors, in a file

The language of a file is recognized by its extension. Check that first. A solution in Restricted Mode has only basic
coloring. See [Fonts, colors and themes](appearance.md) and [HTML IntelliSense](html-intellisense.md).

## Known problems in 6.0 RC2

I ran into these problems in OpenDevelop 6.0 RC2 on macOS (Apple silicon). Each one has a way around it that I tried in that
version, unless the entry says otherwise.

- **A new solution asks whether you trust its folder.** File > New > Solution creates the solution and then shows "Do you trust
  the authors of this folder?" before it opens it. Way around: choose **Trust Parent Folder**. That trusts the folder in which
  you create your projects, so the next solution that you create there opens without the question. I tried it with two new
  solutions in one folder. See [Your first project](first-project.md#open-a-project-you-already-have).
- **A tag that you add in Options is not used.** In **Tools > Options > General > Task list**, **Add** puts a new tag into the
  list, but the **Task List** pad does not show comments with it, and the tag is gone after a restart. Way around: start the
  comment with one of the five built-in tags, for example `// TODO REVIEW: check this`. A `// TODO now` comment was listed;
  I did not try this exact text. To find your own word, use
  **Search > Find in Files** with the scope set to the whole solution; it found a `// REVIEW:` comment. See
  [Errors and tasks](problems.md#tags).
- **Labels with an underscore.** The same Options page labels its parts "_Token list" and "_Name". This is only how the labels
  look; the page works as described above.
- **A cut-off option name.** In the second step of the New Project window, Console App shows the option "Do not use top-level
  staten". The full name is "Do not use top-level statements". It is the option `--use-program-main` of `dotnet new console`,
  which according to `dotnet new console --help` generates a `Program` class with a `Main` method instead of top-level
  statements. I did not create a project with it selected.

## Still stuck

Open an issue on [GitHub](https://github.com/lextudio/OpenDevelop/issues). Say which version you use, from **Help > About**,
which operating system, and what you did. Questions and ideas are welcome there as well.
