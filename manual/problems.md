# Errors and tasks

Two pads list the problems and the open work in your code: **Error List** for what the compiler found, and **Task List** for
comments such as `TODO`. For the build itself, see [Building](building.md).

These steps were tried on macOS in OpenDevelop 5.9.8 with the TipCalculator sample of
[Your first LibreWPF program](../ui-framework/first-program.md).

## Error List

![The Error List pad with its three buttons](images/error-list-pad.png)

The pad has three buttons at the top. Each shows how many entries there are: **Errors**, **Warnings** and **Messages**. The
table below them has the columns `!` (the kind of entry), **Line**, **Description**, **File** and **Path**.

In the test the pad showed "0 Errors, 1 Warnings, 0 Messages". The warning said that the references of the project could not be
resolved, because the sample targets Windows (NETSDK1100) and the test ran on macOS. This is the warning text that the project
gave after a build, not an error in the sample code. A line number of 0 means that the entry is about the whole project and not
about a line.

A wrong line in the editor, such as `int broken = "text";`, is underlined in red as you type. A build lists the errors of the
build in the pad. In the test the build stopped at the missing Windows reference before it reached the code, so the pad did not
list the wrong line, and I do not show that case here.

Open the pad with **View > Errors**. Double-clicking an entry goes to the code; this is described in
[Building](building.md#errors-and-output) and was not tried again for this page.

## Task List

![The Task List pad with a TODO and a HACK](images/task-list.png)

The **Task List** pad collects comments that start with a tag. I put these two lines in `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

The pad listed both with their line (7 and 8), the text and the file. The columns are `!`, **Line**, **Description**, **File**
and **Path**.

### Tags

There is one button for each tag at the top of the pad: `TODO`, `HACK`, `FIXME`, `UNDONE` and `NOTE`. A pressed button shows the
comments of that tag. With `TODO` switched off, the list kept only the `HACK` entry. **Tools > Options** has a **Task list**
page for the tags themselves; see [Options](options.md). Changing the tags there was not tried.

### Scope

The box at the left of the buttons says where the pad looks. It showed **Solution**. The pad knows these scopes: solution,
project, all opened files, the current file, the namespace and the current class. Setting the scope to the current file kept
both entries, since both comments are in the file that was open. Choosing a scope with the mouse was not tried.
