# C# and F# Interactive

An interactive window runs code as you enter it, without a project. Use it to try an expression or a few lines of a file. OpenDevelop has
**C# Interactive** and **F# Interactive**, both in the [**Terminal**](terminal.md) pad.

Both are part of OpenDevelop from 6.0.0. Older versions have no C# Interactive, and their F# Interactive needs `fsi.exe` of the .NET Framework,
so it does not work on macOS and Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Try C# at once](walkthroughs/csharp-interactive.md), [Learn F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Open one {#open}

Choose **View > C# Interactive** or **View > F# Interactive**. It runs with the .NET SDK selected in **Tools > Options > .NET SDK**, see
[.NET SDKs](dotnet-sdks.md). It works in the folder of the open solution, or in the open folder.

This runs code, so it does not start while the folder is in Restricted Mode. See [Workspace trust](workspace-trust.md).

## Enter code {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- In C#, leave out the last semicolon to see the value of an expression. A line with a semicolon shows nothing.
- What you define stays available for the next entries.
- An entry that is not complete goes on in the next line, which begins with a dot. It runs when it is complete.
- C# Interactive knows the namespaces of a new console project, so `List<int>` or `File` need no `using`.
- In F#, end an entry with `;;`.

## Send code from the editor {#send-code}

Select code in a C# or F# file and press **Alt+Enter**, or choose **Send To C# Interactive** or **Send To F# Interactive** in the right-click menu of
the editor or in the **Edit** menu. On a Mac, Alt is the Option key.

Without a selection, OpenDevelop sends the line of the caret and moves the caret to the next line, so you can press the key repeatedly to go through a file.
The window opens if it is not open yet, and the keyboard stays in the editor. For F#, OpenDevelop adds the `;;`.

C# Interactive does not know your project: it has no references to the project's own types or its packages.

## Commands of C# Interactive {#commands}

| Command or key | What it does |
|---|---|
| `#help` | Lists the commands and shows the folder and the .NET version |
| `#reset` | Forgets everything and starts again |
| `#clear` | Empties the screen |
| `#r "path.dll"` | Adds a reference |
| `#load "file.csx"` | Runs a file in the window |
| `#exit` | Ends it |
| Tab | Completes a name |
| Alt+Up, Alt+Down | Earlier and later entries |
| Ctrl+C | Stops the code that runs |

If code does not stop within two seconds after Ctrl+C, C# Interactive starts again and its variables are lost. An endless loop does this.

F# Interactive is `dotnet fsi` of the SDK. `#help;;` lists its commands and `#quit;;` ends it. Send code again to start a new one.

To stop at breakpoints, debug the file instead: see [C# file-based apps](projects.md#file-based-apps).

## What I tried {#what-i-tried}

On macOS with Apple silicon and .NET SDK 11, with a test version of 6.0.0: both windows, Alt+Enter by line in both languages, a C# error and an
exception, `#help`, Ctrl+C in an endless loop, and starting F# Interactive again after `#quit;;`. I did not try `#r`, `#load`, `#reset`, completion, or
Windows and Linux.
