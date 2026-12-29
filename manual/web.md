---
description: Use the free OpenDevelop IDE in Chrome or Edge without installing it. What works, what does not, where the browser keeps your files, and how not to lose them.
---

# OpenDevelop in the browser

The web version is the IDE in a web page: [ide.opendevelop.net](https://ide.opendevelop.net/). There is nothing to install, not even .NET. The
editor, the compiler and your programs run in the browser, on your computer. [Make a new project](#make-a-project) whenever you want to try an idea. You can also [open a repository of GitHub](#open-a-repository) by its address.

::: warning This is a preview
It is a development build. It can be newer than the latest release, and it is not as stable as the desktop version. Keep projects that matter in
[a folder of your computer](#where-your-files-are) or push them to GitHub. For daily work, [install OpenDevelop](installation.md).
:::

## When to use the desktop version {#desktop-version}

The web version is good for trying an idea in a new project at any time, for looking into a repository, and for small programs. [Install the desktop version](installation.md) when you want to:

- run ASP.NET Core programs, or run unit tests
- change code while the program runs, with Hot Reload
- publish a program
- work with coding agents in the **Chat** pad, or install AddIns
- use a Git server other than GitHub

[This table](../features/mobile-and-web.md#at-a-glance) compares all versions, and [the list below](#what-does-not-work) has the details.

## Open source, with no hidden server {#open-source}

- **Anyone can get the code.** OpenDevelop is open source under the MIT License, the web version included: here is [its source](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), and here is
  [the finished site](https://github.com/lextudio/opendevelop-web). You can read it, build it, change it and [put it on your own server](web-server.md). The history of the site's
  repository names the OpenDevelop commit that each update was built from.
- **The whole work on a program, in one page.** Create a project or clone one, edit it, design its windows, build, run and debug it, and push your changes. [The table below](#project-types) says what works for
  which project.
- **Everything runs in the browser's sandbox.** The IDE, the compilers and your programs are WebAssembly in Chrome or Edge. There is no account of ours.
- **The server does two things.** It sends the files of the site. And when you use Git with GitHub, it passes Git's requests on, because GitHub does not answer pages of other sites.
  What you clone or push goes through it then, but it has no code that stores it. The [privacy page](../privacy.md#opendevelop-in-the-browser) says what Cloudflare may log. You can read [its program](https://github.com/lextudio/opendevelop-web/blob/master/server.js) too.

You need not take our word for it. Open the browser's developer tools and look at the **Network** tab. Apart from the site itself, the IDE contacts nuget.org and
the package sources that you added, when you search or restore packages. Git's requests go to the site, at addresses that start with `/github/`. A program that you run can contact other servers itself. See the
[privacy page](../privacy.md#opendevelop-in-the-browser).

## What you need {#what-you-need}

- A current Chrome or Edge on a computer, with graphics acceleration on. Firefox, Safari and phones do not work.
- A screen of 1440 × 900 or more. For the designers, 1920 × 1080 is better. These are the sizes after the scaling of your system: a screen of 2880 × 1800 at 200 % counts as 1440 × 900.
  The page does not start on a screen whose shorter side is below 500.
- A good connection for the first visit: about 90 MB before the window shows, and about 130 MB more when you open the first project, for the
  .NET SDK, the build and the C# service. These numbers are calculated from the files of the site. The browser keeps the files, so later visits start faster.

On a smaller screen, make room for the designer: turn on [auto hide](windows.md) for pads such as **Output** and **Git Changes**, or close them.

If the browser or the screen cannot run OpenDevelop, the page says what is missing before the large download starts, and links to the desktop version.

## Try an idea in a new project {#make-a-project}

When you want to try something, make a new project. It needs no sign-in, no installation and no folder of your computer. Choose the template that fits:

| To try | Template |
|---|---|
| A piece of code, an algorithm, or a NuGet package | **Console App** |
| A window with XAML | **OpenAvalon WPF Application** |
| A form with controls | **OpenAvalon Windows Forms App** |
| Code that several programs share | **Class Library** |

Each one is there for C#, Visual Basic and F#. [This table](#project-types) says what works for which.

For a console program, these are the steps. They differ from [those of the desktop version](first-project.md).

1. Choose **File > New > Solution**, select **Console App** and choose **Next**. If the list is short, it has only the templates that you used before: choose **All project types**.
2. Enter the name `HelloWorld`. Keep the location `/home/OpenDevelop Projects`, which is in the browser, or enter a folder of your computer below `/folders`: see
   [below](#open-a-folder-of-your-computer).
3. Leave **Create directory for solution** selected, and choose **Create**. A project that lies directly in `/home` or `/folders` does not build.
4. With the first project, the page downloads the .NET SDK and says **Loading the .NET SDK…**. Wait until the project is in the **Projects** pad. Then its main source file opens.
5. Press Ctrl+F5. The program is built and runs in the **Terminal** pad, as there is no console window.
6. Press F5 to debug it. The debugger is one made for the browser, and it [can do less](#what-does-not-work) than the one of the desktop version.

Chrome and Edge keep some shortcuts for themselves, such as Ctrl+N, Ctrl+T and Ctrl+W. Use the menus for those commands.

A WPF or Windows Forms project starts the same way. Its window or form opens in the designer, except for a form in F#, and [the program runs in a tab of its own](#run-a-wpf-program).

To try a package, choose **Project > Manage Packages...**. To keep the project, [copy it to your disk or push it](#where-your-files-are).

### If you are learning C# {#learn-csharp}

You can write and run your first program without setting up a computer for it. You need no Visual Studio, no Visual Studio Code, no .NET SDK and no account: open the page, make a **Console App**, and press Ctrl+F5.
Completion, error marks and a debugger with breakpoints are there from the start. This also helps on a computer where you may not install programs, if it has Chrome or Edge.

Visual Studio Code has a web version too, but it is made for reading and editing. Its [documentation](https://code.visualstudio.com/docs/setup/vscode-web) says that the terminal and the debugger are not available there, and recommends the desktop application, GitHub Codespaces or
a tunnel to another computer for running code. OpenDevelop builds, runs and debugs your program in the page itself, with no computer behind it.

Before you begin, know this: the first visit is [a large download](#what-you-need), and your programs are only in this browser until you [save them elsewhere](#where-your-files-are).

## Try a sample {#try-a-sample}

1. Choose **File > Open > Project/Solution**. The window starts in the folder `samples`.
2. Open `Menu` and select `Menu.csproj`. OpenDevelop asks whether you trust the folder; choose **Trust Folder**.
3. Press Ctrl+F5. The program is built and runs in the **Terminal** pad, where it asks for your name.
4. To debug it, set a breakpoint in `Program.cs` and press F5. See [Debugging](debugging.md).

The other samples are `FSharp`, `VisualBasic` and `Mouse`.

## Open a repository of GitHub {#open-a-repository}

### From the IDE {#from-the-ide}

1. Choose **File > Open GitHub Repository**, or the button on the Start Page.
2. [Sign in](#github-sign-in). The window then lists your repositories.
3. Select one, or enter `owner/name` or an address of github.com in **Repository**. You can choose another branch.
4. Choose **Clone**. OpenDevelop clones the repository with its submodules, and opens it.

### By an address {#by-an-address}

Put the owner and the name of the repository after `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Open that address in Chrome or Edge. While the IDE loads, the page asks you to sign in at GitHub. Choose **Sign in**, and allow the app **OpenDevelop Web** in the window that opens. See
   [Sign in at GitHub](#github-sign-in).
2. The repository is cloned with its submodules, and the page shows the progress. **Cancel** stops it.
3. OpenDevelop asks whether you trust the folder. Then it opens the solution. If there is none, it opens a project or the README.

The clone is in `/home/repos/<owner>/<repository>`, in the browser. If you open the same address again, OpenDevelop opens that clone with your changes and does not download it again. To get new commits, use `git pull`.

### Link to your own repository {#link-to-your-repository}

With such an address in your README, others can open your project without installing anything. Copy this line, and put in the owner and the name of your repository:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Visitors need Chrome or Edge on a computer, and have to sign in at GitHub, also for a public repository. Say so beside the link.
- Open the link yourself first, and build the project there. [Not every project works](#project-types).

## Use Git {#git}

[Git Changes and Git Workbench](git.md) work as in the desktop version: stage, commit, compare files and look at the history there. You can also type `git` commands in the **Terminal** pad. It is
[Git itself](https://github.com/lextudio/web-git), version 2.98, in the page. Before your first commit, tell Git who you are, and use the name and address that the commits should show:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Then, in the folder of the repository:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Branches, `merge`, `rebase`, `stash`, `tag`, `submodule` and clones with `--depth` work too. What needs another program does not: hooks, SSH, Git LFS, a pager, and an editor. So give the message of a commit with `-m`.

When you and somebody else have both made commits, `git pull` asks how to join them. Use `git pull --rebase` or `git pull --no-rebase`.

To use Git in a new project, type `git init` in its folder. New projects have no `.gitignore`, so make one with the lines `bin/`, `obj/` and `.od/` before the first `git add .`.

- Only repositories of github.com work, over HTTPS. An SSH address of GitHub is used as one for HTTPS.
- There is no Git in [a folder of your computer](#open-a-folder-of-your-computer), because its `.git` stays out of the page. Use the Git of your computer there.
- The whole repository must fit into the browser's memory, and one push can have about 100 MB at most.
- A repository that opens may still not build. With an Uno Platform project, the restore of the packages ran out of memory.

### Sign in at GitHub {#github-sign-in}

Everything that goes to GitHub needs a sign-in: cloning, also of a public repository, `git pull` and `git push`. The page asks for it when it is needed, and you sign in on GitHub's own page.
You can also sign in yourself: choose **Sign In** at the right end of the menu row. A table shows what works without a sign-in and with one. Afterwards, your picture and name are there, with a menu to manage the access and to sign out.

**OpenDevelop Web** is a GitHub App, and the site keeps no account and no password. The sign-in is only in the memory of the page. It ends when you close or reload the page, and after eight hours at most.

| To do this | You need |
|---|---|
| Clone a public repository | The sign-in |
| Clone a private repository | The sign-in, and the app installed for that repository |
| Push | The sign-in, the app installed for that repository, and the right to write to it |

When the app is not installed for a repository, choose **Manage Repository Access** in the menu below your name. The error message of `git` has the address too. GitHub lets you choose which repositories the app may use.
To change somebody else's repository, fork it at GitHub first, and open your fork.

You need no sign-in for new projects, for folders of your computer, for commits, or to edit, build, run and debug.

The developers tested **Sign In** and **Open GitHub Repository** with a program that stands in for GitHub, not yet with GitHub itself.

## Which projects work {#project-types}

**File > New > Solution** offers all types of this table but the last two. A new console program or library is for .NET 11, and a new WPF program for .NET 10
unless you choose another **Framework**. Both kinds run.

| Project | Edit | Build | Design | Run | Debug |
|---|---|---|---|---|---|
| **Console App** in C#, Visual Basic or F# | Yes | Yes | | Yes, in the **Terminal** pad | Yes |
| **Class Library** in C#, Visual Basic or F# | Yes | Yes | | From a program that uses it | From a console program that uses it |
| **OpenAvalon WPF Application** in C# or Visual Basic | Yes | Yes | Yes | Yes, in [a tab of its own](#run-a-wpf-program) | [Yes](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** in F# | Yes | Yes | Not tried | Yes, in [a tab of its own](#run-a-wpf-program) | [Yes](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** in C# or Visual Basic | Yes | Yes | [Yes](#design-a-form) | Yes, in [a tab of its own](#run-a-wpf-program) | [Yes](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** in F# | Yes | Yes | No, write the form in code | Yes, in [a tab of its own](#run-a-wpf-program) | [Yes](#debug-a-wpf-program) |
| Test projects (xUnit, NUnit, MSTest) | Yes | Yes | | No | No |
| ASP.NET Core and Node.js | As text | No | | No | No |

You can open existing projects of the last two types, but use the [desktop version](installation.md) to run them.

## Design a Windows Forms form {#design-a-form}

A new Windows Forms project opens its form in the [designer](designers.md#windows-forms-programs), with the source below it. Drag controls from the **Toolbox** pad onto the form, change them in the **Properties** pad, and double-click a button to write its
click handler.

- **Build a new project once.** Until then, a line below the form can say that the type `System.ComponentModel.Container` was not found. The build removes it.
- Controls of your own project show in the form after a build, too.

## Run a WPF or Windows Forms program {#run-a-wpf-program}

Press Ctrl+F5, or choose **Debug > Run without debugger**. The program opens in a new tab of the browser.

- If no tab opens, the browser has blocked it. Click the link **Show** with the name of the program, which then appears in the page of the IDE.
- All windows of the program are in that one tab. The program ends when you close its last window or the tab.
- Files that the program changed come back to the IDE when it ends that way. If you stop it from the IDE, those changes are lost.
- A tab in the background stands still, so a program that you do not debug waits while you look at the IDE.
- The page's own version of OpenAvalon draws the windows, not the version that your project names.
- For Windows Forms, the tab is the screen: each form has a title bar in it, and you can move, resize, maximize and minimize the form there, but not move it out. Drag and drop works within
  the program, not from or to other windows.

### Debug a WPF or Windows Forms program {#debug-a-wpf-program}

Press F5. The program opens in a browser window of its own, so that you can place it beside the IDE. Breakpoints, local variables and steps work as in a console
program, and the program's window takes no input while the program is stopped. Shift+F5 ends the program and closes its window.

**Debug > Break** stops such a program only when something happens in its window, for example when you click a button.

In an F# project for WPF, an error in the XAML is only in the output of the build. The **Error List** pad just says that the build failed.

## Open a folder of your computer {#open-a-folder-of-your-computer}

1. Choose **File > Open > Project/Solution**, and then **Open a folder of this computer...**. You can also drop the folder on the page.
2. The browser asks whether the page may see and change the files. Allow it.
3. The folder is now in `/folders`, under its own name. Open your project there.

What you save goes to your disk, and what other programs change there comes to the page. If a file changed on both sides, OpenDevelop asks which one to keep. If you delete
more than ten files, it asks before it deletes them on the disk.

- `bin`, `obj`, `.git` and `node_modules` are not exchanged. So there is [no Git](#git) in such a folder.
- A folder can have up to 20,000 files and 1 GB. Files of more than 100 MB are left out.
- At the next visit, the browser may ask for the permission again.

## Where your files are {#where-your-files-are}

| Files | Where | When they are gone |
|---|---|---|
| A folder of your computer that you opened | On your disk | As with any other program |
| Everything else: new projects, clones of repositories, packages, settings | In this browser, on this computer, for this address | When you delete the browser's data for `ide.opendevelop.net`, or close a private window |

**Clearing the data of the site deletes your projects and clones, with all commits that you did not push.** Nothing is stored on a server of ours, so nobody can bring them back, and another browser or computer does not show them.
Push your commits with `git push`, or copy the project to your disk in time. To move a project from the browser to your disk, open a folder of your
computer and copy the project in the **Terminal** pad, for example with `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Use one tab. A second one says that OpenDevelop is open in another tab, and does not keep your changes.

## What works {#what-works}

- Edit C# and Visual Basic with completion and error marks. F# has colors only.
- Build, run and debug console programs in C#, Visual Basic and F#, with conditional breakpoints, steps, the call stack, variables and exceptions.
- Design WPF windows of projects that use [OpenAvalon](../ui-framework/use-openavalon.md), and [run and debug these programs](#run-a-wpf-program) in C#, Visual Basic and F#. The designer was not tried with F# projects.
- [Design Windows Forms forms](#design-a-form) in C# and Visual Basic, and [run and debug the programs](#run-a-wpf-program) in C#, Visual Basic and F#, in projects that use OpenAvalon.
- [Clone a repository of GitHub](#open-a-repository), and [use Git](#git) in the IDE and in the **Terminal** pad.
- Restore NuGet packages from nuget.org. Another package source works only if it lets web pages read it (CORS).
- Look into assemblies with the [decompiler](assemblies.md). To get the code, right-click the **Source** folder of the assembly and choose **Download Source (.zip)**. The file has all C# files,
  but no project file and no resources, so you cannot build it as it is.
- Use the **Terminal** pad with a small set of commands, `dotnet build` and `dotnet run` among them. Type `help` to see the others.

## What the desktop version has and this one lacks {#what-does-not-work}

- **Your program:** ASP.NET Core programs do not run. A program cannot start others or open network sockets. There is no `dotnet publish`: to publish a program, use the desktop version. C# files without a project do not run.
- **Debugger:** no Hot Reload, no attaching, no memory dumps, no **Set Next Statement**, no lambdas in watches, and no stepping into code without symbols, such as .NET itself.
- **Tests:** the **Unit Tests** pad does not run them.
- **Git:** the only server is [GitHub](#git), and there are no hooks, no SSH and no Git LFS.
- **Tools:** no Chat, C# and F# Interactive, Android and iOS tools, or language servers for other languages. You cannot install AddIns.
- **SDK:** the page has one .NET 11 SDK. You cannot choose another one.

## Project files that ask for the system {#msbuild}

A project can have conditions for the operating system, and steps that start other programs. In the web version, MSBuild sees this:

| Expression | Value |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, also with `'Linux'` or `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

The directory separator is `/`. Do not rely on `$(NETCoreSdkRuntimeIdentifier)` here: its value says nothing about the browser and can change.

So a condition such as `'$(OS)' != 'Windows_NT'` is true, but there is no shell and no system command. An `Exec` task, or another task that starts a program such as Git or npm,
fails with the error MSB6003, which says that `sh` could not be run. With `ContinueOnError="true"` it is a warning, and the build goes on.

To leave such a step out in the web version only, ask for the browser:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

On the desktop, the step runs as before. I checked the values above, this condition and the error on the public site on 26 December 2026, with the .NET SDK 11.0.101, and the condition also on
macOS, where the step runs.

## Only run code that you trust {#only-run-code-that-you-trust}

A program gets only the files of the open solution. But it runs at the same address as the IDE, and code in it that uses the browser's own functions can read and change everything that the browser keeps
for that address: your other projects there and the settings. So look at a project from someone else before you run it, as you would on the
desktop. See [Why OpenDevelop asks whether you trust a folder](workspace-trust.md).

## If it stops {#if-it-stops}

- When OpenDevelop stops because of an error, the page starts again by itself. If that happens twice within three minutes, it offers **Start again** and **Start with nothing open**.
- Saved files are kept. Text that you had not saved comes back too, also after you closed the tab. Text that could not be brought back is in a
  folder `/home/unsaved-` with the time in its name.
- When there is a new version of the site, the page says so. **Load it now** keeps your files.

## Use your own server {#use-your-own-server}

You can [put the web version on your own server](web-server.md), for example to decide yourself when it changes.

## Licenses and privacy {#licenses-and-privacy}

See the [licenses](https://ide.opendevelop.net/licenses/) of everything that the page sends. Git has a license of its own, the GPL 2, and [its source is public](https://github.com/lextudio/web-git) too. See also the [privacy page](../privacy.md#opendevelop-in-the-browser).

## What was tried {#what-was-tried}

On 23 December 2026, I tried a development build in Chrome on macOS: the sample, building, running and breakpoints in the three languages, a folder of the computer, the decompiler,
a package update, saved files after a reload, and the second tab. On 26 December 2026, I tried the public site on macOS, in a browser based on Chromium that is part of another program: the C# sample with a breakpoint and steps, a new console project, commands in the **Terminal** pad, and a new WPF project in C#. I changed its window in the XAML, saw the change in the designer, ran the program, and debugged it with a breakpoint in the click handler of a button. The files were still there after a reload. That browser cannot open folders of the computer and did not open the tab of the program by itself, so I did not try these two on the public site.

The developers also ran and debugged a C# WPF program on the public site, in Ardia, another browser based on Chromium. In F#, they ran and debugged such a program on the finished site before it was published. They did not debug a WPF program in Visual Basic. The rest of this page comes from the source of the web version and from its developers, whose automatic
tests also cover the WPF designer and running a WPF program. Edge, Windows and Linux were not tried. On 27 December 2026, I tried the next version on the public site in the same browser: a public repository opened by its address, `git status`, `git log` and `git pull`, which did not need a sign-in at that time, `dotnet build` and `dotnet run`, and a new Windows Forms project in C#, which built and
showed its form. Later that day the sign-in at GitHub was switched on, and I saw the page ask for it. I did not sign in.

In the evening of that day, I tried the version with the Windows Forms designer and with Git itself on the public site: a new Windows Forms project in C# and one in Visual Basic, with a button dragged from the **Toolbox** pad, and in Visual Basic its click handler. In a new
repository in the browser, I tried commits, a tag, `git stash` and `git rebase` in the **Terminal** pad, a commit in **Git Changes**, and **Git Workbench**. I have not tried `git push`, submodules, pictures in a form, controls of the project in a form, debugging a Windows Forms program,
the download of decompiled code, or a complete sign-in: those parts follow the source and the developers' tests. They tried the sign-in and the push only with a simulated GitHub.

The screen sizes come from a test of the developers on 28 December 2026: a new WPF project with all pads open, on the public site in Ardia. The Windows Forms designer and a C# file on its own were not tested at different sizes.
