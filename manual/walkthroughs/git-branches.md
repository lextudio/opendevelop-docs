<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Merge branches in Git

Work on two branches, merge them, and resolve a conflict.

This is the walkthrough **Merge branches in Git** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Open a repository for practice {#open}

Open a solution in a Git repository in which you can try things, with everything committed. The walkthrough "Keep versions with Git" shows how to make one.

## 2. Create a branch {#branch}

Right-click the newest commit, choose Create Branch and name the branch idea. OpenDevelop shows the branch that you are on in the graph.

Button in the IDE: **Open the Git Workbench**

## 3. Commit on the branch {#first}

Make sure that idea is checked out: double-click its name in the graph if it is not. Change one line of a file, save it and commit it in the Git Changes pad.

Then mark this step as done.

## 4. Change the same line on the main branch {#second}

Double-click the name of the main branch in the graph. The file has its old text again. Change the same line in another way, save and commit.

Then mark this step as done.

## 5. Merge {#merge}

Right-click idea in the graph and choose Merge into Current Branch. Both branches changed the same line, so Git cannot decide, and the Git Changes pad shows a conflict. Abort would go back to where you were.

Then mark this step as done.

## 6. Resolve the conflict {#resolve}

Double-click the file in the Git Changes pad. The two versions are at the top and the result is below. Choose Left, Right or Both, or write the line yourself. Then choose Mark as Resolved, and Continue in the Git Changes pad.

Then mark this step as done.

## 7. Look at the result {#look}

The graph shows how the two branches come together. You no longer need idea: right-click its name to delete it. Your commits stay.

Button in the IDE: **Open the Git Workbench**

## Read more {#read-more}

- [Git](../git.md)
