---
title: 'OpenDevelop in the browser, on Android tablets and iPad'
description: Try the free OpenDevelop IDE in Chrome or Edge, with nothing to install. Versions for Android tablets and iPad are coming soon. What each can do and what it leaves out.
---

# In the browser, on Android tablets and iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop also runs **in a web page**: [ide.opendevelop.net](https://ide.opendevelop.net/) has a preview of the next version. Versions for **Android tablets**
and for the **iPad** are coming soon. All of them are the real IDE and not a smaller copy: the same workbench, editor and C# service as on the desktop, drawn
by [OpenAvalon](/openavalon/).

::: info The Android and iPad versions are not available yet
They cannot be downloaded today, and there is no date yet. This page describes what development builds do. It can change before the first
release.
:::

## At a glance {#at-a-glance}

| | Desktop | Browser | Android tablet | iPad |
|---|---|---|---|---|
| State | Released: [install it](../manual/installation.md) | Preview: [open it](https://ide.opendevelop.net/) | Coming soon | Coming soon |
| Needs | Windows, macOS on Apple silicon or Ubuntu, with .NET 11 | Chrome or Edge on a computer | An ARM64 tablet with Android 11 or newer | iPadOS 17 or newer |
| Edit C# with completion and error marks | Yes, Visual Basic too | Yes, Visual Basic too | Yes | Yes |
| Build and restore NuGet packages | Yes | Yes | Yes | Yes |
| WPF designer | Yes | Yes | Yes | No |
| Windows Forms designer | Yes | Yes | No | No |
| Run and debug console, WPF and Windows Forms programs | Yes | Yes | Yes | Yes |
| Run and debug ASP.NET Core programs | [Yes](../manual/web-projects.md) | No | Yes | Yes |
| Hot Reload | [Yes](../manual/debugging.md#change-code-while-it-runs) | No | No | No |
| Unit tests | [Yes](../manual/unit-testing.md) | No | xUnit.net v3 and MSTest | No |
| Publish a program | [Yes](../manual/web-projects.md#publish) | No | Not tried | Not tried |
| Git | Yes, with the Git of your computer and any server | Yes, Git itself, with repositories of GitHub | Yes, Git itself | Yes, a Git that is part of the app |
| Chat with coding agents | [Yes](../manual/chat.md) | No | No | No |
| Terminal | Yes, with the shell of your system | Yes, with a small set of commands | Yes, with the shell of Android | Yes, with a small set of commands |

## In the browser {#in-the-browser}

Open [ide.opendevelop.net](https://ide.opendevelop.net/), and the IDE is there. There is nothing to install, not even .NET: a .NET SDK comes with the page.

- **Try an idea at any time** in a new project: a console program, a WPF window, a Windows Forms form or a library, in C#, Visual Basic or F#. It needs [no sign-in and no preparation](../manual/web.md#make-a-project).
- **Learn C# without setting up a computer.** Beginners can [write, run and debug a first program](../manual/web.md#learn-csharp) with no Visual Studio, no Visual Studio Code and no .NET SDK.
- **It is open source,** like all of OpenDevelop, under the MIT License. Anyone can get [the code](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), change it, and
  run a copy.
- **It works in the page, not on a server.** The IDE, the compilers and your program are WebAssembly in the sandbox of Chrome or Edge. The server sends files, and it
  passes Git's requests on to GitHub when you use Git. It [stores nothing](../manual/web.md#open-source). NuGet packages come directly from nuget.org.
- **It is made for the whole work on a program:** create, edit, design, build, run and debug.
- **Open a repository of GitHub by its address:** `https://ide.opendevelop.net/open/<owner>/<repository>` clones it and opens its solution. Commit and push your changes with Git.
  Git needs [a sign-in at GitHub](../manual/web.md#github-sign-in); everything else works without one.
- **Build, run and debug console programs** in C#, Visual Basic and F#. Breakpoints with conditions, steps, the call stack, variables and
  exceptions work.
- **Open a folder of your computer.** Changes go both ways. Files that you do not keep in such a folder stay in the browser, also after you
  close the page, until you clear the data of the site.
- **Design WPF windows and Windows Forms** of projects that use [OpenAvalon](/openavalon/), and run and debug the program in a tab or window of its own.

What it leaves out: Chat, Hot Reload, `dotnet publish`, and running ASP.NET Core programs. F# files have colors but no
completion. Firefox and Safari are not supported. The first visit is a large download, and the SDK follows when you open a project; the
browser keeps both for the next visit.

[OpenDevelop in the browser](../manual/web.md) in the manual says how to start, which projects it can run and where your files are. To decide
yourself when it changes, [put the web version on your own server](../manual/web-server.md).

## On an Android tablet {#on-an-android-tablet}

- **Edit and build** C# projects on the tablet itself, with NuGet packages. The build needs no computer and no server.
- **Design WPF windows** by touch: drag a control from the toolbox, move it, and change its properties.
- **Run and debug** console, WPF, Windows Forms and ASP.NET Core programs, and unit tests of xUnit.net v3 and MSTest. A program with windows covers the IDE while it runs.
- **Use Git itself**, in the IDE and in the terminal.
- **Use the terminal**, with a row of keys such as Esc, Tab and Ctrl that the on-screen keyboard lacks.

It leaves out the Windows Forms designer, F# projects, Hot Reload, Chat, and C# and F# Interactive.

This is about the IDE on a tablet. To make apps **for** Android with the desktop IDE, see [Android and iOS apps](mobile.md).

## On the iPad {#on-the-ipad}

- **Edit, build and run** console, WPF, Windows Forms and ASP.NET Core programs on the iPad itself. NuGet packages work, and the build needs no computer and no server.
- **Debug them** with breakpoints, steps, the call stack and variables. A program with windows opens in a window of its own beside the IDE.
- **Use Git** in the IDE and in the terminal. It is a part of the app.
- **Open folders of the Files app** and change the files there.
- **Edit XAML** with completion.

On an iPad, everything has to run in one app. So there are no designers, no F# projects, no unit tests, no Hot Reload and no Chat, and you cannot install AddIns.

## What was tried {#what-was-tried}

The development builds for Android ran on an emulator, not yet on a real tablet, and those for the iPad on one iPad with iPadOS 17. These are the results of the developers; I have not
used the two versions for this page. I tried the public site of the web version on a Mac with Apple silicon, in a
browser based on Chromium: I built, ran and debugged console and WPF programs in C#, and designed a form in C# and one in Visual Basic.
