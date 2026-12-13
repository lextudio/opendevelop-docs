# Git

OpenDevelop shows the Git status of your files and has commands to commit, compare and read the history. For everything
else, use `git` in the [terminal](terminal.md).

## What the Projects pad shows

When the folder of a solution is a Git repository, a file that you changed has a small mark on its icon in the **Projects**
pad.

![A changed file marked in the Projects pad](images/git.png)

## Changed lines in the editor

In a file that Git tracks, a bar in the margin left of the code marks the lines that differ from the last commit:

| Color | Meaning |
|---|---|
| Green | Lines you added |
| Blue | Lines you changed, and the line above lines you removed |
| Yellow | Lines you changed since you last saved the file |

An added line next to a changed line is marked blue, as part of the change. The bars also appear for a file that is not in
the open solution.

Pointing at a bar is meant to show the committed version of those lines in a popup; this was not tried.

## Commands

Right-click a solution, project, folder or file in the **Projects** pad. These commands are at the end of the menu:

| To do this | Command |
|---|---|
| Commit your changes | **Git Commit** |
| See what changed | **Git Diff** |
| Read the history | **Git Show Log** |

## Other Git work

Branches, merges, pushing and pulling are not in the menus. Open the **Terminal** pad and use `git` there. The terminal
starts in the folder of the project you right-click with **Open in Terminal**.
