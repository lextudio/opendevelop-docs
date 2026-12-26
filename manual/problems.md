# Errors and tasks

Two pads list the problems and the open work in your code: **Error List** for what the compiler found, and **Task List** for
comments such as `TODO`. For the build itself, see [Building](building.md).

These steps were tried on macOS in OpenDevelop 5.9.8 with the TipCalculator sample of
[Your first OpenAvalon program](../ui-framework/first-program.md). Where the text says 6.0 RC1 or 6.0 RC2, I tried it again in that version.

## Error List

![The Error List pad with its three buttons](images/error-list-pad.png)

The pad has three buttons at the top. Each shows how many entries there are: **Errors**, **Warnings** and **Messages**. The
table below them has the columns `!` (the kind of entry), **Line**, **Description**, **File** and **Path**.

From 6.0.0 RC3 two drop-downs narrow the list:

| Drop-down | Choices |
|---|---|
| **Scope** | Entire Solution, Open Documents, Current Project, Current Document |
| **Source** | Build + Live Analysis, Build Only, Live Analysis Only |

Build entries come from the last build. Live analysis entries come from the language service while you type. An error that
both report is listed once. In 6.0.0 RC3 I checked the filter through the IDE's automation with one build error, not by
choosing from the drop-downs.

I put a wrong line into `Tip.cs`:

```csharp
int broken = "text";
```

The editor underlines it in red as you type. After a build the pad showed in 6.0 RC1 "1 Errors, 0 Warnings, 0 Messages" and one row: "Cannot implicitly convert type 'string' to 'int'
(CS0029)" with its line and column. In 5.9.8 the same mistake was listed twice, because `dotnet build` prints every diagnostic again
in its closing summary and the IDE read both lines; 6.0 RC1 lists it once. The first try used a project that targets Windows on macOS; there the
build stopped early with a NETSDK1100 warning, and I added `<EnableWindowsTargeting>true</EnableWindowsTargeting>` to the project
to reach the compiler.

Open the pad with **View > Errors**. Double-clicking an entry goes to the code, as in [Building](building.md#errors-and-output). In 6.0 RC1 a double-click on the error above opened `Tip.cs` with the caret
on line 7, column 18; the first click only selected the row. In the Task List it worked too, as shown below.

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
page for the tags themselves; see [Options](options.md). In 6.0 RC2 that page lists the five tags in its **Token list**, with
the box **Name** and the buttons **Add**, **Change** and **Remove**. I typed `REVIEW` into the box and pressed **Add**: the tag appeared
in the list, and **Remove** took a selected tag out again. After **OK**, though, a `// REVIEW` comment was not listed in the pad, the pad
still had its five buttons, and after a restart the page showed only the five tags again. So in 6.0 RC2 a tag that you add is neither
used nor kept. Start the comment with a built-in tag instead, for example `// TODO REVIEW: check this` (a `// TODO`
comment was listed; I did not try this exact text); see
[Troubleshooting](troubleshooting.md#known-problems-in-60-rc2). In 6.0 RC1 the list on that page was empty.

In 6.0.0 RC3 this is fixed: I added `MYTAG`, and a `// MYTAG: three` comment appeared in the pad. I added it through the IDE's
automation and did not restart the IDE to see that it stays.

### Which comments are found

In 6.0 RC1 I tried these comments in a C# file, in a file with the ending `.vb`, in a file with the ending `.txt` and in a XAML file. The pad was set to the current
file:

| Comment | Listed |
|---|---|
| `// TODO: text` and `//TODO no space` | Yes |
| `int a; // TODO: text` after code | Yes |
| `//   TODO: text` with several spaces | Yes |
| `// TODO` with no text | Yes, with the text `TODO` |
| `var u = "http://x"; // TODO: y` | Yes |
| `// todo: text` in lower case | No |
| `/* TODO: text */` | No |
| `/// <summary>TODO: text</summary>` | No |
| `// not a TODO: text`, with the tag in the middle | No |
| `"TODO: text"` in a string | No |
| `<!-- TODO: text -->` in XAML | No |
| `' TODO: text` and `REM TODO: text` in Visual Basic | Yes |
| `' HACK: text` in Visual Basic | Yes |
| `// TODO: text` in a `.txt` file | Yes |

So the tag must start the comment, in capital letters. In 5.9.8 the Visual Basic comments were not found and a line with `//` in
a string before the comment was not listed; both work in 6.0 RC1. A tab before the tag was not tried again.

### The list does not follow every edit

When I typed `// TODO: live` and a final Enter into a file, the entry appeared at once. When I then undid the typing, the entry stayed in
the list, and its text was wrong: it showed `TODO: liveusing System.ComponentModel;`, which joins the old comment with the line that
followed it. It went away when the files were scanned again, which I did with a test command. In 5.9.8 a file was scanned again
when you opened it, pressed Enter in it, and in a few other cases; I did not check which other cases still count in 6.0 RC1. Saving
the file was not tried this time. If an entry is out of date, open the file again. In 5.9.8, pressing Enter in the file also worked.

### Scope

The box at the left of the buttons says where the pad looks. It showed **Solution**. The pad knows these scopes: solution,
project, all opened files, the current file, the namespace and the current class. Setting the scope to the current file kept
both entries, since both comments are in the file that was open. I set it by a test command. Opening the list with a click and
choosing an entry did not change the scope in my test, so I cannot say how it behaves with the mouse.
