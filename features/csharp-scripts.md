---
title: 'Run and debug a single C# file without a project'
description: Open one .cs file, press F5, and it runs with breakpoints. No project needed. With C# and F# Interactive windows, on Windows, macOS and Linux.
---

# C# files without a project

For a small tool or a quick test you need no solution and no project. Open one `.cs` file in OpenDevelop and press F5. The program starts, and it stops at
your breakpoints.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

This page is about 6.0.0 and later.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [C# in a single file](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Run and debug a file {#run}

Open the folder of the file, then the file.

| To do this | Press |
|---|---|
| Debug the file, with breakpoints and variables | F5 |
| Run it in the **Terminal** pad | Ctrl+F5 (Alt+F5 on macOS) |

The file needs top-level statements or a static `Main` method, and no C# project in its folder or a folder above. It runs the way `dotnet run` runs a file,
so you need the .NET SDK 10 or later.

### Give it arguments {#arguments}

Choose **Debug > File-Based App Launch Settings**. OpenDevelop writes a file beside your program, such as `hello.run.json` for `hello.cs`, and opens it. Put
the arguments into `commandLineArgs`. Both F5 and Ctrl+F5 use them, and `dotnet run` does too.

### Without a folder {#no-folder}

Without an open folder, or while a solution is open, right-click in the editor and choose **Debug File-Based App** or **Run File-Based App**.

## Try a few lines {#interactive}

**View > C# Interactive** and **View > F# Interactive** open a window that runs code as you enter it. You can also stay in your file: press **Alt+Enter**, and
the line of the caret runs in the window. Press it again for the next line.

```text
> var a = 20;
> a + 1
21
```

[C# and F# Interactive](../manual/interactive.md) has the commands.

## Which one to use {#choose}

| You want to | Use |
|---|---|
| Try an expression or a few lines | C# or F# Interactive |
| Write a small program and stop at breakpoints | One `.cs` file and F5 |
| Work with several files, tests or a user interface | [A project](../manual/first-project.md) |

When a file outgrows itself, choose **Build > Convert File-Based App to Project**. OpenDevelop writes a project into a folder beside the file and keeps the
file.

## Good to know {#good-to-know}

- C# Interactive does not know your project or its packages.
- F# has the interactive window, but a single F# file does not start with F5.
- I tried the program above with a breakpoint and an argument, and both interactive windows, on macOS with Apple silicon, through the IDE's automation. I did not
  try Windows and Linux.

[C# file-based apps](../manual/projects.md#file-based-apps) in the manual has the details. Next: [install OpenDevelop](../manual/installation.md).
