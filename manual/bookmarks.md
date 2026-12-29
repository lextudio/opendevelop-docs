# Bookmarks

A bookmark marks a line that you want to come back to. The **Bookmarks** pad lists all of them, and its buttons jump from one
to the next.

These steps were tried on macOS in OpenDevelop 5.9.8 with the TipCalculator sample of
[Your first OpenAvalon program](../ui-framework/first-program.md). Where the text says 6.0, I tried it again in a test version of 6.0.0.

## Set a bookmark {#set-a-bookmark}

Put the caret on a line and press Ctrl+M, or choose **Search > Toggle Bookmark**. A bookmark icon appears in the margin left of
the line number. Press Ctrl+M again on the same line to remove it.

![Two bookmarks in Tip.cs and the Bookmarks pad](images/bookmarks.png)

In the test, bookmarks were set on lines 10 and 21 of `Tip.cs` with Ctrl+M. The icon showed on line 10 and the **Bookmarks** pad listed
`Tip.cs @line 10` and `Tip.cs @line 21`.

## The Bookmarks pad {#the-bookmarks-pad}

The pad opens from the **Tools** item of the Window menu. Its toolbar has five buttons, from left to right:

| Button | What it does |
|---|---|
| Set/unset bookmark at current line | The same as Ctrl+M. |
| Goto previous bookmark | Moves the caret to the previous bookmark. |
| Goto next bookmark | Moves the caret to the next bookmark. |
| Delete bookmark | Removes the selected bookmark. |
| Delete all bookmarks in all buffers | Removes every bookmark, in all open files. |

With the caret on line 1, **Goto next bookmark** moved it to line 10 and then to line 21, and **Goto previous bookmark** moved it
back to line 10. The status bar showed the line. **Delete bookmark** removed the selected bookmark and kept the other.
**Delete all bookmarks in all buffers** emptied the list. Ctrl+M on a line that already has a bookmark removed it.

When I added three lines at the top of the file in 6.0, the icon in the margin moved down with its line. The **Bookmarks** pad followed:
bookmarks that were on lines 12 and 21 were listed as `@line 15` and `@line 24` after the edit. In 5.9.8 the pad kept the old line
numbers. In the test the pad listed the later line first, `@line 21` before `@line 12`, and `@line 24` before `@line 15`.
Double-clicking an entry in the pad was not tried after such an edit.

The **Search** menu has the same commands: **Toggle Bookmark**, **Prev Bookmark**, **Next Bookmark** and **Clear All
Bookmarks**. The menu shows Ctrl+comma and Ctrl+period for the previous and the next bookmark. In 6.0 I sent Ctrl+period twice and Ctrl+comma once as keystrokes from a test tool, with the caret on a line that had a
bookmark and another bookmark below it. The caret did not move to the other bookmark; the characters `.` and `,` were typed into the file. I
cannot say whether the keys work on a real keyboard, because the test tool may not send them the way a keyboard does.
