---
title: 'Free, open-source C# and .NET debugger in an IDE'
description: Debug .NET programs on Windows, macOS and Linux with conditional breakpoints, log messages, attach to process, decompiled source and several programs at once.
---

# Debug .NET programs

OpenDevelop debugs .NET programs on Windows, macOS and Linux. Its debugger is [SharpDbg](https://github.com/MattParkerDev/sharpdbg), an open-source project by Matt Parker
written in C#. OpenDevelop uses [a fork](https://github.com/lextudio/sharpdbg) with changes of its own.

![A program stopped at a breakpoint, with its variables](../manual/images/debugging.png)

## What you can do

- Stop on a line, only under a condition, or after a number of hits. A breakpoint can also write a message and not stop.
- Step, run to the caret, and set the next line to run.
- Look at variables, watches, the call stack and threads, and evaluate an expression.
- Attach to a .NET program that already runs.
- Open decompiled source when a library has no symbols.
- Start with the profiles of `launchSettings.json`.

## New in 6.0.0 RC5

- Debug several programs at once, such as [several startup projects](../manual/several-projects.md).
- Stop in the code of a Blazor WebAssembly page, in a Chromium browser.
- Debug the services of an [Aspire](../manual/aspire.md) app, with the Aspire AddIn.

## New in 6.0.0 RC8

I tried most of these on a development build of RC8 on macOS.
[Debugging](../manual/debugging.md#new-in-6-0-0-rc8) says what worked and what did not. On Linux, only basic debugging is checked.

- More debugger windows: Autos, Tasks, Parallel Stacks, Parallel Watch, Memory, Registers, Disassembly, QuickWatch and Stack Trace Explorer.
- The Live Visual Tree of a running WPF program.
- Change a value while you debug, in the variable windows and in the tooltip.
- Function, temporary and dependent breakpoints, breakpoint groups, snapshot points, Step Into Specific, Run to Click and Force Run to Cursor.
- Attach again to the last program with Reattach to Process.
- An exception card under the line, PerfTips, pinned data tips, and visualizers for JSON and images.
- The original symbols and source of a library, before the decompiler.
- Open a memory dump from **Debug > Debug Memory Dump**.

[Debugging](../manual/debugging.md) in the manual has the commands and shortcuts.

## New in 6.0.0 RC10

- [Debug code that has no source](../manual/debugging.md#decompiled-code): set breakpoints and step in a decompiled library.

## Not supported

Programs for .NET Framework.
