---
description: Create, build and run your first C# console app in OpenDevelop, and open a project that you already have.
---

# Your first project

This page creates a console app, builds it and runs it.

It is about the version that you install. The [web version](web.md) runs fewer types of projects and has [steps of its own](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Open a project you already have](walkthroughs/open-existing-project.md), [Learn C#](walkthroughs/learn-csharp.md), [Your first console program](walkthroughs/first-console-program.md), [Learn Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Create the project {#create-the-project}

1. Choose **File > New > Solution**. The New Project window opens. It can take a moment until the list of templates is
   filled.
2. Type `console` in the search box, select **Console App** and choose **Next**. The templates come from the .NET SDK, so
   templates that you installed with `dotnet new install` are in the list too.
3. Enter the project name `HelloWorld` and choose a location. The solution gets the same name unless you change it.
4. Leave **Create directory for solution** selected, and choose **Create**.

OpenDevelop creates a solution file, `HelloWorld.slnx`, and a folder for the project, and opens the solution. The
**Projects** pad shows its contents, and `Program.cs` opens in the editor. If it does not, double-click it there; I have not tried this step in the final version.

![The new solution in the Projects pad, and Program.cs in the editor](images/first-project.png)

A template may have its own options, such as the framework to target. They are in the second step of the
window, next to the name. [Project types and languages](templates.md) describes both steps.

## Build and run {#build-and-run}

1. Choose **Build > Build Solution**, or press Ctrl+Shift+B (Cmd+Shift+B on macOS). The **Output** pad shows what the build does. If it finds mistakes in the
   code, the **Error List** pad lists them; double-click one to go to it.
2. Choose **Debug > Run without debugger**, or press Ctrl+F5 (Alt+F5 on macOS). The program starts.
3. Press F5 to run it in the debugger instead. [Debugging](debugging.md) shows what you can do there.

## Open a project you already have {#open-a-project-you-already-have}

Choose **File > Open > Project/Solution** and select a solution or a project file.
The projects have to be [SDK-style](projects.md#sdk-style); convert older ones first.

If the folder is new to OpenDevelop, it first asks whether you trust it. Building a project, opening a designer or running an
analyzer can execute code from that folder, so choose **Trust Folder** only if you know where it came from. Otherwise choose
**Restricted Mode**: you can read and edit the files, with basic coloring, but not build, run, debug or test.

**Tools > Workspace Trust** shows the folders you trust, and lets you trust the open folder or take trust back.

A solution that you create in OpenDevelop is trusted: I created a console project and built it at once.

## Add to the solution {#add-to-the-solution}

- A new file or folder: right-click the project in the **Projects** pad and use its **Add** menu.
- Another project: right-click the solution, and choose **Add**.
- A NuGet package: choose **Project > Manage Packages**.

If the solution has several projects that can run, select the one to start in the **Projects** pad and choose
**Project > Set as StartUp Project**.
