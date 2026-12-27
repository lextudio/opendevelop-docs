---
description: Use the free OpenDevelop IDE in Chrome or Edge without installing it. What works, what does not, where the browser keeps your files, and how not to lose them.
---

# OpenDevelop in the browser

The web version is the IDE in a web page: [ide.opendevelop.net](https://ide.opendevelop.net/). There is nothing to install, not even .NET. The
server only sends files. The editor, the compiler and your programs run in the browser, on your computer.

::: warning This is a preview
It is a development build, newer than OpenDevelop 6.0.0 RC11, and not as stable as the desktop version. Keep projects that matter in
[a folder of your computer](#where-your-files-are). For daily work, [install OpenDevelop](installation.md).
:::

## Open source, with no hidden server {#open-source}

- **Anyone can get the code.** OpenDevelop is open source under the MIT License, the web version included: here is [its source](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), and here is
  [the finished site](https://github.com/lextudio/opendevelop-web). You can read it, build it, change it and [put it on your own server](web-server.md). The history of the site's
  repository names the OpenDevelop commit that each update was built from.
- **The whole work on a program, in one page.** Create a project, edit it, design its windows, build, run and debug it. [The table below](#project-types) says what works for
  which project.
- **Everything runs in the browser's sandbox.** The IDE, the compilers and your programs are WebAssembly in Chrome or Edge. The server sends files and does nothing
  else: there is no account, and no service behind the page that gets your code.

You need not take our word for it. Open the browser's developer tools and look at the **Network** tab. Apart from the site itself, the IDE contacts nuget.org and
the package sources that you added, when you search or restore packages. A program that you run can contact other servers itself. See the
[privacy page](../privacy.md#opendevelop-in-the-browser).

## What you need

- A current Chrome or Edge on a computer, with graphics acceleration on. Firefox, Safari and phones do not work.
- A good connection for the first visit: about 90 MB before the window shows, and about 130 MB more when you open the first project, for the
  .NET SDK, the build and the C# service. These numbers are calculated from the files of the site. The browser keeps the files, so later visits start faster.

If the browser lacks something, the page says what, before the large download starts.

## Try a sample

1. Choose **File > Open > Project/Solution**. The window starts in the folder `samples`.
2. Open `Menu` and select `Menu.csproj`. OpenDevelop asks whether you trust the folder; choose **Trust Folder**.
3. Press Ctrl+F5. The program is built and runs in the **Terminal** pad, where it asks for your name.
4. To debug it, set a breakpoint in `Program.cs` and press F5. See [Debugging](debugging.md).

The other samples are `FSharp`, `VisualBasic` and `Mouse`.

## Which projects work {#project-types}

**File > New > Solution** offers the first four types, and **Node Project**, which does not work here. A new console program or library is for .NET 11, and a new WPF program for .NET 10
unless you choose another **Framework**. Both kinds run.

| Project | Edit | Build | Design | Run | Debug |
|---|---|---|---|---|---|
| **Console App** in C#, Visual Basic or F# | Yes | Yes | | Yes, in the **Terminal** pad | Yes |
| **Class Library** in C#, Visual Basic or F# | Yes | Yes | | From a program that uses it | From a console program that uses it |
| **OpenAvalon WPF Application** in C# or Visual Basic | Yes | Yes | Yes | Yes, in [a tab of its own](#run-a-wpf-program) | [Yes](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** in F# | Yes | Yes | Not tried | Yes, in [a tab of its own](#run-a-wpf-program) | [Yes](#debug-a-wpf-program) |
| OpenAvalon Windows Forms | Yes, as text | Yes | No | No | No |
| Test projects (xUnit, NUnit, MSTest) | Yes | Yes | | No | No |
| ASP.NET Core and Node.js | As text | No | | No | No |

You can open existing projects of the last three types, but use the [desktop version](installation.md) to run them.

## Make your first project {#make-a-project}

These steps differ from [those of the desktop version](first-project.md).

1. Choose **File > New > Solution**, select **Console App** and choose **Next**. If the list is short, it has only the templates that you used before: choose **All project types**.
2. Enter the name `HelloWorld`. Keep the location `/home/OpenDevelop Projects`, which is in the browser, or enter a folder of your computer below `/folders`: see
   [below](#open-a-folder-of-your-computer).
3. Leave **Create directory for solution** selected, and choose **Create**. A project that lies directly in `/home` or `/folders` does not build.
4. With the first project, the page downloads the .NET SDK and says **Loading the .NET SDK…**. Wait until the project is in the **Projects** pad.
5. Press Ctrl+F5. The program is built and runs in the **Terminal** pad, as there is no console window.
6. Press F5 to debug it. The debugger is one made for the browser, and it [can do less](#what-does-not-work) than the one of the desktop version.

Chrome and Edge keep some shortcuts for themselves, such as Ctrl+N, Ctrl+T and Ctrl+W. Use the menus for those commands.

## Run a WPF program

Press Ctrl+F5, or choose **Debug > Run without debugger**. The program opens in a new tab of the browser.

- If no tab opens, the browser has blocked it. Click the link **Show** with the name of the program, which then appears in the page of the IDE.
- All windows of the program are in that one tab. The program ends when you close its last window or the tab.
- Files that the program changed come back to the IDE when it ends that way. If you stop it from the IDE, those changes are lost.
- A tab in the background stands still, so a program that you do not debug waits while you look at the IDE.
- The page's own version of OpenAvalon draws the windows, not the version that your project names.

### Debug a WPF program {#debug-a-wpf-program}

Press F5. The program opens in a browser window of its own, so that you can place it beside the IDE. Breakpoints, local variables and steps work as in a console
program, and the program's window takes no input while the program is stopped. Shift+F5 ends the program and closes its window.

**Debug > Break** stops a WPF program only when something happens in its window, for example when you click a button.

In an F# project, an error in the XAML is only in the output of the build. The **Error List** pad just says that the build failed.

## Open a folder of your computer

1. Choose **File > Open > Project/Solution**, and then **Open a folder of this computer...**. You can also drop the folder on the page.
2. The browser asks whether the page may see and change the files. Allow it.
3. The folder is now in `/folders`, under its own name. Open your project there.

What you save goes to your disk, and what other programs change there comes to the page. If a file changed on both sides, OpenDevelop asks which one to keep. If you delete
more than ten files, it asks before it deletes them on the disk.

- `bin`, `obj`, `.git` and `node_modules` are not exchanged.
- A folder can have up to 20,000 files and 1 GB. Files of more than 100 MB are left out.
- At the next visit, the browser may ask for the permission again.

## Where your files are

| Files | Where | When they are gone |
|---|---|---|
| A folder of your computer that you opened | On your disk | As with any other program |
| Everything else: new projects, packages, settings | In this browser, on this computer, for this address | When you delete the browser's data for `ide.opendevelop.net`, or close a private window |

Nothing is stored on a server, so nobody can bring lost files back, and another browser or computer does not show them. To move a project from the browser to your disk, open a folder of your
computer and copy the project in the **Terminal** pad, for example with `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Use one tab. A second one says that OpenDevelop is open in another tab, and does not keep your changes.

## What works

- Edit C# and Visual Basic with completion and error marks. F# has colors only.
- Build, run and debug console programs in C#, Visual Basic and F#, with conditional breakpoints, steps, the call stack, variables and exceptions.
- Design WPF windows of projects that use [OpenAvalon](../ui-framework/use-openavalon.md), and [run and debug these programs](#run-a-wpf-program) in C#, Visual Basic and F#. The designer was not tried with F# projects.
- Restore NuGet packages from nuget.org. Another package source works only if it lets web pages read it (CORS).
- Look into assemblies with the [decompiler](assemblies.md).
- Use the **Terminal** pad with a small set of commands, `dotnet build` and `dotnet run` among them. Type `help` to see the others.
  Give `dotnet build` the full path of the project, such as `dotnet build /home/Projects/Hello/Hello.csproj`. Without it, the command fails with `DllNotFoundException: libc`.

## What the desktop version has and this one lacks {#what-does-not-work}

- **Your program:** Windows Forms and ASP.NET Core programs do not run. A program cannot start others or open network sockets. There is no `dotnet publish`: to publish a program, use the desktop version. C# files without a project do not run.
- **Designers:** no Windows Forms designer. Forms open as text.
- **Debugger:** no Hot Reload, no attaching, no memory dumps, no **Set Next Statement**, no lambdas in watches, and no stepping into code without symbols, such as .NET itself.
- **Tests:** the **Unit Tests** pad does not run them.
- **Tools:** no Git, Chat, C# and F# Interactive, Android and iOS tools, or language servers for other languages. You cannot install AddIns.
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

## Only run code that you trust

A program gets only the files of the open solution. But it runs at the same address as the IDE, and code in it that uses the browser's own functions can read and change everything that the browser keeps
for that address: your other projects there and the settings. So look at a project from someone else before you run it, as you would on the
desktop. See [Why OpenDevelop asks whether you trust a folder](workspace-trust.md).

## If it stops

- When OpenDevelop stops because of an error, the page starts again by itself. If that happens twice within three minutes, it offers **Start again** and **Start with nothing open**.
- A console program that waits for input can end by itself with the code 134. This happened to me in two of four starts. Start it again.
- Saved files are kept. Text that you had not saved comes back too, also after you closed the tab. Text that could not be brought back is in a
  folder `/home/unsaved-` with the time in its name.
- When there is a new version of the site, the page says so. **Load it now** keeps your files.

## Use your own server

You can [put the web version on your own server](web-server.md), for example to decide yourself when it changes.

## Licenses and privacy

See the [licenses](https://ide.opendevelop.net/licenses/) of everything that the page sends, and the [privacy page](../privacy.md#opendevelop-in-the-browser).

## What was tried

On 23 December 2026, I tried a development build in Chrome on macOS: the sample, building, running and breakpoints in the three languages, a folder of the computer, the decompiler,
a package update, saved files after a reload, and the second tab. On 26 December 2026, I tried the public site on macOS, in a browser based on Chromium that is part of another program: the C# sample with a breakpoint and steps, a new console project, commands in the **Terminal** pad, and a new WPF project in C#. I changed its window in the XAML, saw the change in the designer, ran the program, and debugged it with a breakpoint in the click handler of a button. The files were still there after a reload. That browser cannot open folders of the computer and did not open the tab of the program by itself, so I did not try these two on the public site.

The developers also ran and debugged a C# WPF program on the public site, in Ardia, another browser based on Chromium. In F#, they ran and debugged such a program on the finished site before it was published. They did not debug a WPF program in Visual Basic. The rest of this page comes from the source of the web version and from its developers, whose automatic
tests also cover the WPF designer and running a WPF program. Edge, Windows and Linux were not tried.
