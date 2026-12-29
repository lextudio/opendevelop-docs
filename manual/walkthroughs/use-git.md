<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Keep versions with Git

See what you changed, commit it, and find it again in the history.

This is the walkthrough **Keep versions with Git** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done.

## 1. Open a repository {#open}

Open a solution whose folder is a Git repository. For a new solution, run these commands in the Terminal pad first:

```bash
git init
dotnet new gitignore
```

## 2. Change a file {#change}

Change some lines in the editor and save the file. The margin shows which lines are new or changed.

## 3. Look at your changes {#changes}

The Git Changes pad lists the files you changed. Double-click one to compare it with the last commit.

Button in the IDE: **Show Git Changes**

## 4. Commit {#commit}

In the Git Changes pad, stage the files that belong together with the plus button. Write in a few words what you did, and choose Commit. Then mark this step as done.

## 5. See the history {#history}

The Git Workbench shows all commits and branches. Select a commit to see what it changed.

Button in the IDE: **Open the Git Workbench**

## 6. Work on a branch {#branch}

On a branch you can try something without touching the main version. In the Git Workbench, right-click the newest commit and create a branch. To go back to another branch, double-click its name. Then mark this step as done.

## Read more {#read-more}

- [Git](../git.md)
