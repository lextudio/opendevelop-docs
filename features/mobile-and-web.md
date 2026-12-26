---
title: 'OpenDevelop in the browser and on Android tablets'
description: Try the free OpenDevelop IDE in Chrome or Edge, with nothing to install. A version for Android tablets is coming soon. What each can do and what it leaves out.
---

# On Android tablets and in the browser

OpenDevelop also runs **in a web page**: [ide.opendevelop.net](https://ide.opendevelop.net/) has a preview of 6.0.0 RC11. A version for **Android
tablets** is coming soon. Both are the real IDE and not a smaller copy: the same workbench, editor and C# service as on the desktop, drawn by [OpenAvalon](/openavalon/). A version for the
**iPad** is in an early study.

::: info The tablet version is not available yet
It cannot be downloaded today, and there is no date yet. This page describes what development builds do. It can change before the first
release.
:::

## At a glance

| | Android tablet | Browser |
|---|---|---|
| State | Coming soon | Preview; not as stable as the desktop version |
| Needs | An ARM64 tablet with Android 11 or newer | Chrome or Edge on a computer |
| Edit C# with completion and error marks | Yes | Yes, Visual Basic too |
| Build and restore NuGet packages | Yes | Yes |
| WPF designer | Yes | Yes |
| Run and debug the program you built | No | Console programs |
| Terminal | Yes, with the shell of Android | Yes, with a small set of commands |

## In the browser

Open [ide.opendevelop.net](https://ide.opendevelop.net/), and the IDE is there. There is nothing to install, not even .NET: a .NET SDK comes with the page.

- **It works in the page, not on a server.** The compiler, the build and your program run in the browser on your computer. NuGet packages
  come directly from nuget.org.
- **Build, run and debug console programs** in C#, Visual Basic and F#. Breakpoints with conditions, steps, the call stack, variables and
  exceptions work.
- **Open a folder of your computer.** Changes go both ways. Files that you do not keep in such a folder stay in the browser, also after you
  close the page.
- **Design WPF windows** of projects that use [OpenAvalon](/openavalon/).

What it leaves out: the Windows Forms designer, Git, Chat, Hot Reload, and running WPF, Windows Forms or ASP.NET Core programs. F# files have colors but no
completion. Firefox and Safari are not supported. The first visit is a large download, and the SDK follows when you open a project; the
browser keeps both for the next visit.

[OpenDevelop in the browser](../manual/web.md) in the manual says what you need and where your files are. To decide
yourself when it changes, [put the web version on your own server](../manual/web-server.md).

## On an Android tablet

- **Edit and build** C# projects on the tablet itself, with NuGet packages. The build needs no computer and no server.
- **Design WPF windows** by touch: drag a control from the toolbox, move it, and change its properties.
- **Use the terminal**, with a row of keys such as Esc, Tab and Ctrl that the on-screen keyboard lacks.

Android does not let an app start other programs. So you cannot run or debug what you built on the tablet, and Git, Chat and the Windows Forms
designer are left out.

This is about the IDE on a tablet. To make apps **for** Android with the desktop IDE, see [Android and iOS apps](mobile.md).

## On the iPad

This is research. We are finding out how the IDE can run as an app on the iPad, where everything has to happen in one process. We do not
know yet what it will be able to do, or whether there will be a release.

## What was tried

The development builds of the tablet version ran on an Android emulator, not yet on a real tablet. This is the result of the developers; I have not
used that version for this page. I tried a development build of the web version in Chrome
on a Mac with Apple silicon, but not the public site yet.
