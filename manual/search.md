# Search

**Search > Find...** (Ctrl+Shift+F) opens the **Find in Files** window. It searches text in the files of your solution, and it
shows the matches in the **Search Results** pad. For renaming a symbol, see [Editing code](editor.md).

These steps were tried on macOS with the TipCalculator sample of [Your first OpenAvalon program](../ui-framework/first-program.md). The window and the options were tried again in a test version of 6.0.0, as noted below; earlier tests were done in 5.9.8.

## The Find in Files window {#the-find-in-files-window}

![The Find in Files window](images/find-in-files.png)

| Field | What it does |
|---|---|
| **Find what** | The text to look for. The list remembers earlier searches. |
| **Look in** | Where to look: **Current Document**, **Current Selection**, **All Open Documents**, **Whole Project** or **Whole Solution**. |
| **File types** | A file name pattern, `*.*` at the start. |
| **Match case** | Tells `Percent` from `percent`. Without it both match. |
| **Match whole word** | Finds the text only as a whole word. |
| **Use regular expressions** | Reads the text as a regular expression. |

**Find All** runs the search and lists every match. **Find Next** is not available until you have typed text. In 6.0 I typed `Percent` and pressed **Find Next** three times. Each time the editor selected the next match, without Match case: `percent` on
line 8, `Percent` on line 18 and `percent` on line 20 of `Tip.cs`. The window stayed open meanwhile. I sent F3 once from a test tool after closing
the window; the selection did not move, but the tool may not send the key the way a keyboard does, so F3 and **Search > Find Next** are not confirmed.

The names in **Look in** come from the source of OpenDevelop; the window showed five entries and the search of the whole
solution was tried. The options were tried with a test command that runs the same search on the open files, with a copy of the sample that had a file
`Words.cs` whose first line is `// Percent percent PERCENT PercentX xPercent`:

- Without **Match case**, a search for `Percent` found all spellings, including `PercentX` and `xPercent`. With it, only the exact spelling.
- **Match whole word** left out `PercentX` and `xPercent`. With **Match case** also on, only the exact whole word was found.
- With **Use regular expressions**, `a.b` found `a.b`, `a1b` and `a+b`. Without it, only `a.b`. A pattern with a missing
  bracket, `(`, gave the error "Invalid pattern '(' at offset 1. Not enough )'s." and no results.
- **File types**: in 5.9.8 this field had no effect in the test. In 6.0 the same test command, run for the whole solution and for the open files,
  found matches in `.cs` and `.xaml` files with `*.*` and with `*.cs;*.xaml`, only in `.cs` files with `*.cs`, only in `.xaml` files with `*.xaml`,
  and nothing with `*.txt`. I then put the same patterns into the **File types** field of the window itself and pressed **Find All**. The Search Results
  pad showed 6 matches for `*.cs`, 2 for `*.xaml`, 8 for `*.cs;*.xaml` and none for `*.txt`.


## The Search Results pad {#the-search-results-pad}

Press **Find All** and the **Search Results** pad opens at the bottom of the window.

![The Search Results pad with the matches of Percent](images/search-results.png)

The top line says what was searched and how many matches there are in how many files, for example "Occurrences of 'Percent' (8
occurrences in 2 files)". Each match is a line with its line and column in brackets, the text of the line with the match in
bold, and the file. Without **Match case** the search for `Percent` also found `percent`.

The **Tools** item of the Window menu lists the Search Results pad (not tried on this version). The two buttons with an arrow at the end of the toolbar of the pad
expand and collapse all the groups. The two buttons with a search icon at the start were not tried.

## Replace {#replace}

**Search > Replace...** (Ctrl+H) is the same window for changing text. I tried the replacement with a test command, which does
the same work on the open editor text and does not save the file:

- A regular expression with a group, `foo\((\d+)\)` replaced by `bar[$1]`, changed `foo(1)` into `bar[1]` and `foo(22)` into
  `bar[22]`.
- With **Match case** and **Match whole word**, replacing `Percent` by `Q` changed only the one standalone `Percent`, not `percent`,
  `PERCENT`, `PercentX` or `xPercent`.

The window itself, with its **Replace** and **Replace All** buttons, was not opened for this page.
