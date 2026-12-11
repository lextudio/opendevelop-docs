# Bookmarks

A bookmark marks a line that you want to come back to. The **Bookmarks** pad lists all of them, and its buttons jump from one
to the next.

These steps were tried on macOS in OpenDevelop 5.9.8 with the TipCalculator sample of
[Your first LibreWPF program](../ui-framework/first-program.md).

## Set a bookmark

Put the caret on a line and press Ctrl+M, or choose **Search > Toggle Bookmark**. A bookmark icon appears in the margin left of
the line number. Press Ctrl+M again on the same line to remove it.

![Two bookmarks in Tip.cs and the Bookmarks pad](images/bookmarks.png)

In the test, bookmarks were set on lines 10 and 21 of `Tip.cs` with Ctrl+M. The icon showed on line 10 and the **Bookmarks** pad listed
`Tip.cs @line 10` and `Tip.cs @line 21`.

## The Bookmarks pad

The pad opens from the **Tools** item of the Window menu. Its toolbar has five buttons, from left to right:

| Button | What it does |
|---|---|
| Set/unset bookmark at current line | The same as Ctrl+M. |
| Goto previous bookmark | Moves the caret to the previous bookmark. |
| Goto next bookmark | Moves the caret to the next bookmark. |
| Delete bookmark | Removes the selected bookmark. |
| Delete all bookmarks in all buffers | Removes every bookmark, in all open files. |

With the caret on line 1, **Goto next bookmark** moved it to line 10 and then to line 21, and **Goto previous bookmark** moved it
back to line 10. The status bar showed the line. **Delete all bookmarks in all buffers** emptied the list. **Delete bookmark**
and the first button of the toolbar were not tried.

The **Search** menu has the same commands: **Toggle Bookmark**, **Prev Bookmark**, **Next Bookmark** and **Clear All
Bookmarks**. The menu shows Ctrl+comma and Ctrl+period for the previous and the next bookmark. These two keys were not tried; a
test that sent them as keystrokes typed the characters into the file instead.
