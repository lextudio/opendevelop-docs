# Search

**Search > Find...** (Ctrl+Shift+F) opens the **Find in Files** window. It searches text in the files of your solution, and it
shows the matches in the **Search Results** pad. For renaming a symbol, see [Editing code](editor.md).

These steps were tried on macOS with the TipCalculator sample of [Your first LibreWPF program](../ui-framework/first-program.md).

## The Find in Files window

![The Find in Files window](images/find-in-files.png)

| Field | What it does |
|---|---|
| **Find what** | The text to look for. The list remembers earlier searches. |
| **Look in** | Where to look: **Current Document**, **Current Selection**, **All Open Documents**, **Whole Project** or **Whole Solution**. |
| **File types** | A file name pattern, `*.*` at the start. |
| **Match case** | Tells `Percent` from `percent`. Without it both match. |
| **Match whole word** | Finds the text only as a whole word. |
| **Use regular expressions** | Reads the text as a regular expression. |

**Find All** runs the search and lists every match. **Find Next** is not available until you have typed text. Going to the next match with **Find Next**, F3
(**Search > Find Next**) and keeping the window open while you work were not tried.

The names in **Look in** come from the source of OpenDevelop; the window showed five entries and the search of the whole
solution was tried. **File types**, **Match case**, **Match whole word** and the regular expressions were not tried.

## The Search Results pad

Press **Find All** and the **Search Results** pad opens at the bottom of the window.

![The Search Results pad with the matches of Percent](images/search-results.png)

The top line says what was searched and how many matches there are in how many files, for example "Occurrences of 'Percent' (8
occurrences in 2 files)". Each match is a line with its line and column in brackets, the text of the line with the match in
bold, and the file. Without **Match case** the search for `Percent` also found `percent`.

The **Tools** item of the Window menu lists the Search Results pad (not tried on this version). The two buttons with an arrow at the end of the toolbar of the pad
expand and collapse all the groups. The two buttons with a search icon at the start were not tried.

## Replace

**Search > Replace...** (Ctrl+H) is the same window for changing text. It was not tried for this page.
