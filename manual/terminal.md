# The terminal

The **Terminal** pad is a command line inside OpenDevelop, so you can run `dotnet`, `git` and other tools without leaving the
IDE. Open it with **View > Terminal** (Ctrl and the backtick key). **View > New Terminal** (Ctrl+Shift and the backtick key) starts another one.

![The Terminal pad below the editor, started in the project folder](images/git.png)

## Start a terminal in a folder

Right-click a solution, project or file in the **Projects** pad and choose **Open in Terminal**. The terminal starts in that
folder.

From 6.0.0 RC8, the next release candidate, **Open command prompt here** in the context menu of a file tab opens the Terminal pad too. Before, it worked
only on Windows. I have not tried it.

## Work with several terminals

The toolbar of the pad has

- **New Terminal**, which adds a terminal; the list next to it switches between them;
- **Split Terminal Left and Right** and **Split Terminal Above and Below**, which show two terminals at once;
- **Kill Terminal**, which ends the current one;
- **Clear**, **Find** (Ctrl+Shift+F) and **Copy**.

## Send text to the terminal

Select text in the editor, right-click, and choose **Send to Terminal** to send it to the terminal.

## Use the mouse in a terminal program

From RC8, a program that uses the mouse also gets the right and the middle button, not only the left one and the wheel. Not tried.
