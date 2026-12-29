# GitHub

OpenDevelop can show your repositories at GitHub, and clone and open one of them. This page is about the desktop version. The [web version](web.md#git) signs in differently.

You need no account at GitHub to use OpenDevelop, and it never asks you to sign in by itself.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Work with GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## What a sign-in adds {#what-a-sign-in-adds}

| To do this | Without a sign-in | Signed in |
|---|---|---|
| Create, edit, build and debug projects | Yes | Yes |
| Clone public repositories | Yes | Yes |
| See and search your repositories | No | Yes |
| Clone private repositories | If Git can sign in | Yes |
| Push changes to GitHub | If Git can sign in | If Git can sign in |

The sign-in is for the list and for cloning. When you pull or push later, `git` uses its own sign-in, as in a terminal.

## Clone and open a repository {#clone-and-open-a-repository}

You need `git` on your computer.

1. Choose **File > Open GitHub Repository**, or the button on the Start Page.
2. Select one of your repositories. **Search repositories** and the list of owners make the list shorter. For any other repository, enter `owner/name` or its address at github.com in **Repository**.
3. Choose another **Branch** or **Folder** if you want to.
4. Choose **Clone**.

**Cancel** stops a running clone and removes its new folder.

OpenDevelop also gets the submodules. Then it opens the solution, or else a project or the `README.md`. If the repository is already in the folder, the button is **Open**.

A folder that is new to OpenDevelop may ask for your [trust](workspace-trust.md) first.

## Sign in {#sign-in}

1. Choose **Sign In** at the right end of the menu row. A table shows what the sign-in adds.
2. Choose **Sign In** there. OpenDevelop shows a code.
3. Choose **Copy Code and Open GitHub**. Your browser opens.
4. Enter the code at GitHub, and allow the app **OpenDevelop Desktop**. It may only read your repositories. The web version uses another app.

Your picture and name then replace **Sign In**. Enter only a code that OpenDevelop shows you, never one that somebody sends you.

OpenDevelop never gets your password. It keeps the sign-in in the store for secrets of your system, so you stay signed in after a restart:

| System | Store |
|---|---|
| Windows | Credential Manager |
| macOS | Keychain |
| Linux | The keyring of your desktop, through the program `secret-tool`. Without that program, the sign-in ends with OpenDevelop |

## If a private repository is missing {#if-a-private-repository-is-missing}

OpenDevelop sees only the private repositories to which you have given the app access:

1. Click your name in the menu row, and choose **Manage Repository Access**.
2. At GitHub, choose the account or organization, and then the repositories. An organization may have to approve this.
3. Go back to **Open GitHub Repository**, and choose **Refresh**.

## Sign out {#sign-out}

Click your name, and choose **Sign Out**. This deletes the sign-in from your computer. To take the permission back as well, remove **OpenDevelop Desktop** in [your settings at GitHub](https://github.com/settings/apps/authorizations).

This page was written from the source code. Nobody has signed in with a real account in the desktop version yet, and I have not tried the other steps either.
