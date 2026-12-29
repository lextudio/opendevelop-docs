---
description: F# in OpenDevelop. Completion, the order of files, C# references, F# Interactive, scripts, tests and debugging, and what does not work.
---

# F# projects

OpenDevelop opens, edits, builds, runs and debugs F# projects. The F# support comes with it, and needs only the .NET SDK. This page says what
works and what does not.

| Part | Support |
|---|---|
| Projects and [templates](#create-a-project) | Yes |
| [Order of the files](#file-order) | Yes, shown and changed in the **Projects** pad |
| [Completion, errors, navigation, rename](#edit-code) | Yes |
| [References to C# projects](#use-a-csharp-project) | Yes. The editor sees changes in the C# code after a build |
| [Formatting](#format-code) | With Fantomas, which you install |
| [F# Interactive](#interactive) | Yes |
| [Scripts (`.fsx`)](#scripts) | Partly: they are edited like other F# files and sent to F# Interactive. F5 does not run them |
| [Unit tests](#test) | Yes, with Microsoft.Testing.Platform |
| [Debugging](#debug) | Yes. Expressions are written in C#, with [three operators of F#](#expressions) |
| [WPF windows](vb-fsharp-desktop.md#events-in-an-f-window) | Yes, with the designer |
| Windows Forms designer | No. Write the form in code |
| [Analyzers](#analyzers) of other packages | Not in the editor |
| [Type providers](#type-providers) | Not tried with a real one |
| Hot Reload of F# code | No |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Learn F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Create a project {#create-a-project}

Choose **File > New > Solution** and set the language box to F#. The list comes from the .NET SDK. SDK 11 has these templates for F#: **Console App**, **Class Library**,
**Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)**, and the test projects of xUnit, NUnit and MSTest. OpenAvalon adds a
[WPF and a Windows Forms app](vb-fsharp-desktop.md#templates).

The **Compiling** page of the project options has the settings of the F# compiler, see [Building](building.md#project-options).

## The order of the files {#file-order}

F# compiles the files of a project in the order of the project file. A file can use only what is in the files above it.

- The **Projects** pad lists the files in this order.
- To change it, right-click a file and choose **Move Up** or **Move Down**. A file moves past its neighbour, and past a whole folder if the neighbour is one. A file in a folder stays in it.
- To make a file, right-click the project and choose **Add > New Item**, then **F# Source File (.fs)** or **F# Script (.fsx)**.
- A new file goes above the other files of its folder. Move it down if it needs one of them.

If a name from another file is "not defined", look at the order first. The editor follows the new order without a restart.

## Edit code {#edit-code}

| Works | Notes |
|---|---|
| Completion and parameter help | Also for types of C# projects and packages. In a list that opened by itself, Space and Enter take nothing until you type a letter; Tab does |
| Errors and warnings while you type | |
| Hover | Type, documentation and assembly of a name |
| Go to the definition, the type or the implementation | Also into FSharp.Core |
| Find references, highlight, rename | In all files of the F# project |
| Callers of a function | |
| Types in the line, such as `: float` after a name | [Inlay hints](editor.md#hints-while-you-read) |
| Folding, and faded code that `#if` leaves out | |
| Unused `open` lines and unused names in grey | |
| Light bulb | Adds the `open` line for an unknown name, such as `open System.Text` for `StringBuilder`, or replaces the name by a similar one. Adds the missing cases of a `match`, the missing fields of a record and the members of an interface. Removes unneeded parentheses |
| Enter | After a line that ends in `=`, `->`, `then`, `do` or an opening bracket, the next line starts one step further right |

**Find base symbols** and **Find derived symbols** do not work.

The editor's knowledge of F# comes from a language server, FsAutoComplete, which OpenDevelop includes. It does not start while the folder is in [Restricted Mode](workspace-trust.md).

## Use a C# project {#use-a-csharp-project}

An F# project can refer to a C# project. In an F# file, completion, hover, parameter help and errors know the C# types. **Go To Definition** on such a type or member opens the
C# file of your solution, and the same works for a Visual Basic project. **Step into** goes from F# into the C# file too.

**Build after you change the C# code.** The editor reads the built library of the C# project. A new C# method is "not defined" in the F# file until you build.

## Format code {#format-code}

**Edit > Format > Reformat** (Ctrl+Shift+I) needs [Fantomas](https://fsprojects.github.io/fantomas/), the formatter of F#. Without it, nothing changes, and a message offers to install it. You can also install it yourself for a solution, in the
folder of the solution:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

To have it in every solution, use `dotnet tool install --global fantomas` instead. I tried the first way, but not the second, and not the buttons of the message.

## F# Interactive {#interactive}

**View > F# Interactive** opens `dotnet fsi` in the **Terminal** pad. Select code in an F# file and press Alt+Enter to run it there. [C# and F# Interactive](interactive.md) has the details.

F# Interactive does not know your project. Load what you need first:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Scripts {#scripts}

A `.fsx` file has completion, hover and error marks, also outside a project, and Alt+Enter sends its lines to F# Interactive. F5 does not start it: the **Error List** pad says that single files are not supported. To run the whole script, use the
**Terminal** pad:

```bash
dotnet fsi script.fsx
```

You cannot stop at a breakpoint in a script. For that, put the code in a console project. C# has more here: see [C# file-based apps](projects.md#file-based-apps).

## Test {#test}

The **Unit Tests** pad works with F# as with C#, if the test project uses [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). For a new project, choose
**xUnit Test Project**, and in its options xUnit **v3**. Tests are functions of a module or members of a class, and the pad shows names such as this one as you wrote them:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Give the module another name than the project. With xUnit v3, a module `Tests` in a project `Tests` stops the build with error FS0247.

## Debug {#debug}

[Debugging](debugging.md) works as in C#: breakpoints, function breakpoints, log messages, steps, the call stack, changing a variable, and exceptions. Local variables show F# values as F# writes
them, for example:

| Value | Shown as |
|---|---|
| A record | `{ Name = "Ada" Age = 36 }`, with its fields below it |
| A case of a union | `Circle 1.0` |
| An option | `Some(Circle 1.0)` |
| A list | `Length = 2` |

After a step out of a function, you also see the value that it returned.

### Write expressions in C# {#expressions}

**Watch**, **QuickWatch**, **Console** and the conditions of breakpoints read C#, not F#. Three operators are those of F# while the program is paused in F# code:

| Operator | Meaning |
|---|---|
| `n = 2` | Compares, as in F#. `n == 2` works too |
| `n <> 2` | Not equal. `n != 2` works too |
| `n <- 2` | Gives `n` the value 2 |

Write everything else in C#:

| Instead of F# | Write |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` or <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Other limits {#debug-limits}

- In an `async` block, you see only the values that the rest of the block still uses. In a `task` block, look below `this` in **Local variables**, or enter the name in **Watch**.
- The values at the end of each line, which C# has while the program is paused, are missing in F#.
- **Step into** can take one press more than in C# before it enters a function.

## Analyzers {#analyzers}

The editor marks unneeded parentheses and code that `#if` leaves out. It does not load F# analyzers from packages, such as those made with the FSharp.Analyzers SDK, and has no option to
turn on more of its own checks. You can still run the `fsharp-analyzers` tool in the **Terminal** pad or in your build; I did not try it.

## Type providers {#type-providers}

Both the compiler and the language server load a type provider that a project refers to. I did not try a real one, such as FSharp.Data, so I cannot say how well completion works
with it. A type provider runs code of the package while you edit. Open such a project only if you [trust it](workspace-trust.md).

## What was tried {#what-was-tried}

On macOS with Apple silicon and .NET SDK 11, with the language server and the debugger of a test version of 6.0.0, but outside the IDE's window: all of the editing, C# project, formatting,
debugging and expression parts of this page, with a console app of three files and a C# library, and a run of an xUnit v3 test project. The project's own tests cover the order of the files,
the names of tests, the way from F# to C# and Visual Basic files, the keys that take an entry of the completion list, and sending code to F# Interactive with .NET 10 and 11.

In the IDE's window on Ubuntu, with keyboard and mouse: completion, hover, hints and error marks in a project and in a script, the `open` line from the light bulb, **Go To Definition** in F# and into a C# file, find references, rename,
moving a file, the message about Fantomas, sending a line to F# Interactive, a breakpoint, local variables, the comparisons in **Watch**, stepping into C#, and a run of xUnit v3 tests. The other entries of the light bulb, the files from **Add > New Item**, the grey names,
the extra step after Enter and `<-` are newer than the run on macOS and were not tried in the window. Tests cover the last two.
