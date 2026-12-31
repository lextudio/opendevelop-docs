# Git

OpenDevelop shows the Git status of your files. It also has two views for a repository:

- **[Git Changes](#stage-and-commit)** stages and commits your changes.
- **[Git Workbench](#git-workbench)** shows the graph of all commits, and works with branches, tags and stash entries.

They use the `git` of your computer, with your settings, your sign-in and your hooks. If OpenDevelop does not find it, [set its path](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Keep versions with Git](walkthroughs/use-git.md), [Merge branches in Git](walkthroughs/git-branches.md), [Work with GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## What the Projects pad shows {#what-the-projects-pad-shows}

When the folder of a solution is a Git repository, a file that you changed has a small mark on its icon in the **Projects**
pad.

![A changed file marked in the Projects pad](images/git.png)

## Changed lines in the editor {#changed-lines-in-the-editor}

In a file that Git tracks, a bar in the margin left of the code marks the lines that differ from the last commit:

| Color | Meaning |
|---|---|
| Green | Lines you added |
| Blue | Lines you changed, and the line above lines you removed |
| Yellow | Lines you changed since you last saved the file |

An added line next to a changed line is marked blue, as part of the change. The bars also appear for a file that is not in
the open solution.

Pointing at a bar is meant to show the committed version of those lines in a popup; this was not tried.

## Commands {#commands}

Right-click a solution, project, folder or file in the **Projects** pad. These commands are at the end of the menu:

| To do this | Command | What opens |
|---|---|---|
| Commit your changes | **Git Commit** | **Git Changes** |
| See what changed | **Git Diff** | The [comparison](#compare-a-file) of a file, or **Git Changes** for a folder |
| Read the history | **Git Show Log** | The log in the **Output** pad |
| See the graph of the repository | **Show in Git Workbench** | **Git Workbench** |

## Stage and commit {#stage-and-commit}

Open **View > Git Changes**. The pad is at the right.

From 6.0.1, if the solution or the open folder is not in a Git repository, choose **Create Git Repository** in the pad. It makes
the repository in that folder, adds a `.gitignore` for .NET if there is none, and commits nothing. The first branch is named as
your Git setting `init.defaultBranch` says. The workspace must be [trusted](first-project.md#open-a-project-you-already-have).

1. Point at a file in **Not staged** and choose **Stage**, or **Stage All** above the list.
2. Write the commit message.
3. Choose **Commit**, or press Ctrl+Enter in the message.

To correct the last commit, select **Amend** first. If the message is empty, OpenDevelop fills in the one of the last commit.

**Discard Changes** throws away what is not staged. OpenDevelop asks you twice. New files are deleted. You cannot undo this.

The buttons at the top fetch, pull, push and stash. A number on **Pull** or **Push** says how many commits wait.

From 6.0.1, after a commit the pad shows its hash and subject. In a repository without a remote, **Fetch**, **Pull** and **Push**
are gray.

A file appears in the list as soon as you save, create, delete or rename it in OpenDevelop.

## Compare a file {#compare-a-file}

Double-click a file in **Git Changes** or in the details of a commit. A tab shows the whole file before and after, side by side. Alt+Down and Alt+Up go to the next and the previous change.

![Git Changes on the right, and the comparison of Program.cs](images/git-changes.png)

For changes that are not committed, you need not take the whole file:

- **One change:** use the buttons between the two sides to stage, unstage or discard it.
- **Some lines:** select them, right-click, and choose **Stage Selected Lines**, **Unstage Selected Lines** or **Discard Selected Lines**.

A file that is not UTF-8 text can only be staged as a whole.

## Git Workbench {#git-workbench}

Open **View > Git Workbench**. A tab shows the newest 300 commits with their branches, tags and stash entries. **Load More** gets older ones.

![The graph of a small repository in Git Workbench](images/git-workbench.png)

| To do this | How |
|---|---|
| See a commit and its files | Select it |
| Compare two commits | Select both |
| Find a commit | Type a message, author, branch, tag or hash in **Find commits**, and press Enter. It looks only at the loaded commits |
| Show one branch, or hide the remote ones | Use the list of branches and **Show remote branches** in the tool bar |
| Create a branch or a tag, cherry-pick, revert, check out or reset | Right-click a commit |
| Check out, merge, rebase, push, rename or delete a branch | Right-click its name in the graph. A double-click checks it out |
| Apply or drop a stash entry | Right-click it |

Before a command loses work, rewrites commits or changes a remote, OpenDevelop asks you.

If an open file has text that you did not save, a checkout and a hard reset ask you first. **Cancel** keeps the text.

If the repository has submodules, choose one of them in the list of repositories.

### See which tags are pushed {#see-which-tags-are-pushed}

| The graph shows | The tag |
|---|---|
| `v1.0 \| origin` | Is on the remote `origin` |
| `v1.0 \| ↑` | Is on no remote |
| `v1.0 \| origin ≠` | Is on another commit on `origin` |
| `v1.0` | Not known. Choose **Refresh** to ask the remote |

When you push a branch, OpenDevelop offers the tags that the remote does not have, but does not select them: a tag can start a release. To push or delete a single tag, right-click it.

## Resolve conflicts {#resolve-conflicts}

When a merge, rebase, cherry-pick or revert stops at a conflict, **Git Changes** opens and shows **Continue** and **Abort**.

1. Double-click a file with a conflict. The two sides are at the top, and the result is below.
2. For each conflict, choose **Left**, **Right** or **Both** at the left of the result, or edit the result. Alt+Down goes to the next conflict, Alt+Up to the previous one.
3. When **Conflicts left** is 0, choose **Mark as Resolved**. This saves the file, stages it and closes the tab.
4. When all files are resolved, choose **Continue** in **Git Changes**. After a merge, this makes the merge commit.

![Three conflicts in Plant.cs, with Left, Right and Both beside each one](images/git-merge.png)

To take one side of a whole file, right-click it in **Git Changes** and choose **Use One Side**. This is also the way for pictures, and for a file that one side deleted.

**Abort** goes back to the state before. The conflicts that you resolved are lost.

## Options {#options}

In **Tools > Options > Git AddIn**:

| Option | Default |
|---|---|
| **Automatically add new files to Git** | On |
| **Automatically remove deleted files from Git** | On |
| **Path to git (empty: find it)** | Empty |
| **Git Workbench: commits to load at a time** | 300 |
| **Git Workbench: ask the remotes for their tags when a repository is opened, to show which are pushed** | On |

## Limits {#limits}

- In a folder that you do not [trust](workspace-trust.md), you can look at the repository, but not change it: `git` can start programs that the repository names.
- There is no interactive rebase, and you cannot add or edit remotes.
- The [web version](web.md) has these views too, for repositories of GitHub. It has [no hooks, no SSH and no Git LFS](web.md#git).

The developers tried these views on Windows and macOS, and the tab that [resolves conflicts](#resolve-conflicts) only on Windows. I have not tried them.

## Other Git work {#other-git-work}

For everything else, open the **Terminal** pad and use `git` there. **Git Workbench** shows the result by itself. The terminal
starts in the folder of the project you right-click with **Open in Terminal**.

To clone a repository of GitHub, see [GitHub](github.md).
