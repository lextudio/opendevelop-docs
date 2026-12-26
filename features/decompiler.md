---
title: 'Free .NET decompiler and debugger for Windows, macOS and Linux'
description: Open a DLL or a NuGet package as a read-only C# project, find your way through its types, and debug the decompiled code with breakpoints. Free and open source.
---

# Decompile and debug a .NET library

Open a compiled library in OpenDevelop and it becomes a read-only C# project beside your own. You read it with the same editor, search it with
the same commands, and stop in it with the same debugger. The decompiler is the engine of [ILSpy](https://github.com/icsharpcode/ILSpy).

![The program is stopped at a breakpoint in the decompiled code of Newtonsoft.Json, with its types at the left and the variables below](images/decompiled-debugging.jpg)

This page is about 6.0.0 RC10 and later. What needs RC11 is marked.

## Open a DLL as a project {#open}

Choose **File > Open > Assembly...** and pick a `.dll`, an `.exe` or a NuGet package. You need no solution, and there is nothing to export or set up.
The assembly appears in the **Projects** pad.

From RC11, you see its namespaces, types and members there, with the base types and derived types of each type. Double-click one to open its code.

[Read an assembly without its source](../manual/assemblies.md) has the steps.

## Debug code that you have no source for {#debug}

When your program stops, open a frame of a library in the **Callstack** window. OpenDevelop decompiles the library and shows the statement that runs.
From there, it works as in your own code:

- Set breakpoints in the decompiled file. They are hit again the next time you start the program.
- Step through the statements.
- Look at the local variables.

If the debugger finds the original symbols and source of the library, it shows those instead.
[Debug code that has no source](../manual/debugging.md#decompiled-code) says how, and what to do when no code opens.

## Use the rest of the IDE {#in-the-ide}

- **Go To Definition** on a type of a library opens its code.
- **Find References** goes from your code into an open assembly, and back.
- **Analyze** shows where a type or member is used.
- **Show IL** opens the IL, also with the C# statements between the instructions.
- **Save as C# Project...** writes the code to a folder.

ILSpy's search, metadata tables, resources and comparison of two assemblies are there too. If you know ILSpy, see
[Use OpenDevelop as an ILSpy replacement](../manual/ilspy.md).

## Good to know

- The code is made from the compiled file. It can look different from the original source, and a saved project may not build without changes.
- A large library takes time when you debug it for the first time. The core library of .NET took 20 to 25 seconds on my computer.
- Programs for .NET Framework can be read, but not debugged.

I tried this on macOS and Linux, mostly through the IDE's automation, and the developers tried the debugging on Windows. The manual pages say what
was not tried.

Next: [install OpenDevelop](../manual/installation.md).
