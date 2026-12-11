# Errors and tasks

Two pads list the problems and the open work in your code: **Error List** for what the compiler found, and **Task List** for
comments such as `TODO`. For the build itself, see [Building](building.md).

These steps were tried on macOS in OpenDevelop 5.9.8 with the TipCalculator sample of
[Your first LibreWPF program](../ui-framework/first-program.md).

## Error List

![The Error List pad with its three buttons](images/error-list-pad.png)

The pad has three buttons at the top. Each shows how many entries there are: **Errors**, **Warnings** and **Messages**. The
table below them has the columns `!` (the kind of entry), **Line**, **Description**, **File** and **Path**.

I put a wrong line into `Tip.cs`:

```csharp
int broken = "text";
```

The editor underlines it in red as you type. After a build the pad showed "2 Errors, 0 Warnings, 0 Messages" and two rows with
the same text: line 10, "Cannot implicitly convert type 'string' to 'int' (CS0029)". Both rows were for the same line and the
same column, so one mistake was listed twice in 5.9.8. The cause is that `dotnet build` prints every diagnostic again in its closing
summary and the IDE read both lines. This is fixed in the development version after 5.9.8, where the same test listed the error
once. The first try used a project that targets Windows on macOS; there the
build stopped early with a NETSDK1100 warning, and I added `<EnableWindowsTargeting>true</EnableWindowsTargeting>` to the project
to reach the compiler.

Open the pad with **View > Errors**. Double-clicking an entry should go to the code, as in [Building](building.md#errors-and-output).
For the Error List this was not confirmed in the test; in the Task List it worked, as shown below.

## Task List

![The Task List pad with a TODO and a HACK](images/task-list.png)

The **Task List** pad collects comments that start with a tag. I put these two lines in `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

The pad listed both with their line (7 and 8), the text and the file. The columns are `!`, **Line**, **Description**, **File**
and **Path**. A double-click on the `TODO` row put the caret on line 7, column 5, in the editor.

### Tags

There is one button for each tag at the top of the pad: `TODO`, `HACK`, `FIXME`, `UNDONE` and `NOTE`. A pressed button shows the
comments of that tag. With `TODO` switched off, the list kept only the `HACK` entry. **Tools > Options** has a **Task list**
page for the tags themselves; see [Options](options.md). Changing the tags there was not tried.

### Which comments are found

I tried these comments in a C# file, in a file with the ending `.vb` and in a XAML file:

| Comment | Listed |
|---|---|
| `// TODO: text` and `//TODO no space` | Yes |
| `int a; // TODO: text` after code | Yes |
| `//   TODO: text` with several spaces, or a tab | Yes |
| `// TODO` with no text | Yes, with the text `TODO` |
| `// todo: text` in lower case | No |
| `/* TODO: text */` | No |
| `/// <summary>TODO: text</summary>` | No |
| `// not a TODO: text`, with the tag in the middle | No |
| `"TODO: text"` in a string | No |
| `<!-- TODO: text -->` in XAML | No |
| `' TODO: text` and `REM TODO: text` in Visual Basic | No |

So the tag must start the comment, in capital letters, after the first `//` of the line. The scan does read `.vb` files, but it looks
for `//`, so it finds no comment in Visual Basic.

### The list does not follow every edit

In 5.9.8 a file is scanned again when you open it, when you press Enter in it, and in a few other cases, such as closing a file
that has unsaved changes. It is not scanned again after other edits, and not when you save. In my test, a comment that I typed
with a final Enter appeared at once. When I then changed it so that it no longer started with the tag, and saved, the old entry
stayed in the list. It went away only after the files were scanned again, which I did with a test command. Deleting the whole
line removed the entry. If an entry is out of date, open the file again or press Enter in it.

Only the first `//` of a line counts. A line such as `var u = "http://x"; // TODO: y` is therefore not listed.

### Scope

The box at the left of the buttons says where the pad looks. It showed **Solution**. The pad knows these scopes: solution,
project, all opened files, the current file, the namespace and the current class. Setting the scope to the current file kept
both entries, since both comments are in the file that was open. I set it by a test command. Opening the list with a click and
choosing an entry did not change the scope in my test, so I cannot say how it behaves with the mouse.
