---
title: 'Free, open-source C# and .NET debugger in an IDE'
description: Debug .NET programs on Windows, macOS and Linux with conditional breakpoints, log messages, attach to process, decompiled source and several programs at once.
---

# Debug .NET programs

OpenDevelop debugs .NET programs on Windows, macOS and Linux. Its debugger is [SharpDbg](https://github.com/MattParkerDev/sharpdbg), an open-source project by Matt Parker
written in C#. OpenDevelop uses [a fork](https://github.com/lextudio/sharpdbg) with changes of its own.

![A program stopped at a breakpoint, with its variables](../manual/images/debugging.png)

## What you can do {#what-you-can-do}

- Stop on a line, only under a condition, or after a number of hits. A breakpoint can also write a message and not stop.
- Step, run to the caret, and set the next line to run.
- Look at variables, watches, the call stack and threads, and evaluate an expression.
- Attach to a .NET program that already runs.
- Open decompiled source when a library has no symbols.
- Start with the profiles of `launchSettings.json`.

## Find the right tool {#jobs}

| You want to | Use |
|---|---|
| See the values while you read the code | The program is paused: they appear after the lines that use them, and a changed value has another color |
| Stop only when it matters | A breakpoint with a condition, a hit count, or one that waits for another breakpoint |
| Look into a library without its source | [Decompiled code](decompiler.md), with breakpoints |
| Follow a program that already runs | **Debug > Attach to Process** |
| Debug a client and its server | [Several startup projects](../manual/several-projects.md) |
| Find out why a program crashed | **Debug > Debug Memory Dump** |
| Debug one file | [C# files without a project](csharp-scripts.md) |
| Debug on a phone | [Android and iOS apps](mobile.md) |

The first two, the memory dump and decompiled code need 6.0.0 or later.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## New in 6.0.0 {#new-in-6-0-0}

I tried most of these on test versions of 6.0.0 on macOS.
[Debugging](../manual/debugging.md#more-debugger-windows) says what worked and what did not. On Linux, only basic debugging is checked.

- Debug several programs at once, such as [several startup projects](../manual/several-projects.md).
- Stop in the code of a Blazor WebAssembly page, in a Chromium browser.
- Debug the services of an [Aspire](../manual/aspire.md) app, with the Aspire AddIn.

- More debugger windows: Autos, Tasks, Parallel Stacks, Parallel Watch, Memory, Registers, Disassembly, QuickWatch and Stack Trace Explorer.
- The Live Visual Tree of a running WPF program.
- Change a value while you debug, in the variable windows and in the tooltip.
- Function, temporary and dependent breakpoints, breakpoint groups, snapshot points, Step Into Specific, Run to Click and Force Run to Cursor.
- Attach again to the last program with Reattach to Process.
- An exception card under the line, PerfTips, pinned data tips, and visualizers for JSON and images.
- The original symbols and source of a library, before the decompiler.
- Open a memory dump from **Debug > Debug Memory Dump**.
- [Debug code that has no source](../manual/debugging.md#decompiled-code): set breakpoints and step in a decompiled library.

[Debugging](../manual/debugging.md) in the manual has the commands and shortcuts.

## Not supported {#not-supported}

Programs for .NET Framework.
