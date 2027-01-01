# Project types and languages

**File > New > Solution** opens the New Project window. Its templates come from the .NET SDK that is selected in
**Tools > Options > General > .NET SDK**, so the list is the one `dotnet new list` shows for that SDK. Templates that you
add with `dotnet new install` appear too.

The window has two steps: first you choose a template, then you name and set up the project. This page describes the window
of OpenDevelop 6.0 on macOS. Older versions had a single page.

## Step 1: choose a template {#step-1-choose-a-template}

![The first step of the New Project window, with the search narrowed to Console App](images/new-project.png)

Each template is listed with its icon, its description, and a line with its languages and tags, such as
`C# · F# · VB · Common · Console`. The line below the list says how many templates are shown.

- **Search box.** Type part of a name, a short name, a description or a tag, such as `console` or `blazor`. The box shows the
  shortcut Ctrl+E, which I did not try. With `console` the line read "1 of 238 template(s) match."
  When the IDE runs in another language, the SDK's templates have names in that language if the SDK has them. The box then does not find the
  English name, but still the short name, such as `console`, `classlib`, `xunit` or `webapi`.
- **Left side.** **Project type** narrows the list to one group: **Console**, **Desktop**, **Web**, **Mobile**, **Library**,
  **Test**, **Cloud and services**, **AI** or **Other**. **Platform** narrows it to the templates for **Windows**, **macOS**,
  **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** or **Tizen**. **All project types** shows everything; on
  the build used for this page that was 55 entries. After you have created a project, a **Recent** entry at the top lists the
  templates you used. The window also remembers the group you chose last.
- **Language box.** The box next to the search field filters by language. It starts at **All languages**. I could not
  check which choices it offers, because the test tool cannot read its open list.

Select a template and choose **Next**.

## Step 2: set up the project {#step-2-set-up-the-project}

![The second step of the New Project window for Console App](images/new-project-configure.png)

The title names the template and its language, for example "Configure your new project: Console App (C#)".

1. Enter the **Project name** and check the **Location**, especially the first time. The **Solution name** follows the project
   name unless you change it. The line at the bottom, **Create in**, shows the folder that will be created.
2. Leave **Create directory for solution** selected to put the solution file in a folder of its own.
3. **Language** shows the language of the template, with the .NET version, such as `C# (.NET 10)`.
4. Set the **Template options** if you need to. They are the options of the template itself. Console App, for example, offers
   **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** and
   **Enable native AOT publish**. **Additional template options (advanced)** takes any other options as you would type them
   after `dotnet new`.
5. Choose **Create**. With an empty project name the button is disabled. **Back** returns to the first step.

When I chose **Create**, OpenDevelop wrote `HelloWorld.slnx` and the project folder. Before it opened the solution, it asked
whether I trust the folder; see [Your first project](first-project.md#open-a-project-you-already-have).

## Projects that are not .NET {#folder-projects}

From 6.0.1, New Project can also make a project that a solution cannot hold, such as one of Lazarus. OpenDevelop itself has no
such template; it comes from an extension, or it is one that you added with `dotnet new install`.

For such a template, OpenDevelop writes no solution and hides the fields of the solution. The new project opens as a folder, as
with [Open a folder](projects.md#open-a-folder). Leave **Create directory for project** selected to put the project in a folder
named after it; without it, the files go into the location itself. These templates are not listed while you add a project to
an open solution.

If you write such a template, give it the tag `"opens": "folder"` in its `template.json`.

## Which template for which job {#which-template-for-which-job}

| You want | Look for |
|---|---|
| A command-line program | **Console App** |
| A library to share code | **Class Library** |
| A Windows desktop app | **WPF Application** or **Windows Forms App**; see [UI frameworks](../ui-framework/README.md) |
| A WPF app for Windows, macOS and Linux | **WPF Application (OpenAvalon)**. Tried on macOS: it builds, starts with F5 and opens in the designer |
| A web site or service | **ASP.NET Core** templates, **Blazor Web App**, **Web API**, **Worker Service** |
| Tests | **xUnit**, **MSTest** or **NUnit** test projects; see [Unit testing](unit-testing.md) |
| A phone or cross-platform app | **.NET MAUI**, **Avalonia**, **Uno Platform** |

From 6.0.1, on macOS and Linux the templates of Microsoft's WPF and Windows Forms stand last in the list, are marked
**Windows only**, and name the OpenAvalon template that runs everywhere. When you create such a project there, OpenDevelop asks
whether to add `EnableWindowsTargeting`, which the project needs to build outside Windows. **Cancel** goes back to the window.

The designers for WPF and Windows Forms are described in [Visual designers](designers.md).
