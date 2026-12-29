# Several projects in one solution

A real program is often more than one project: an app and a class library that it uses. This page builds exactly that and runs
it. For the other commands of the **Projects** pad, see [Projects and solutions](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Work with several projects](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Start with the app {#start-with-the-app}

Create a **Console App** named `App` as in [Your first project](first-project.md). Its solution is `App.slnx`.

## Add a class library {#add-a-class-library}

Right-click the solution in the **Projects** pad and choose **Add > New Project...** to add a second project, for example a
**Class Library** named `Lib`. **Add > Existing Project...** adds a project that is already on disk. For this page the library
was made outside the IDE and added to `App.slnx`; the **New Project** step was not run.

Give the library a class:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

The library must target the same .NET version as the app or an older one. If it targets a newer one, the build stops with
`NU1201: Project Lib is not compatible with net10.0`. Change `TargetFramework` in the library's project file to the version of
the app. The console app template offers .NET 10 if its runtime is installed, and the Class Library template can offer .NET 11, so check it.

## Add the reference {#add-the-reference}

1. Right-click the project `App` and choose **Add Reference**, or select it and choose **Project > Add Reference**.
2. In the window **Add Reference - App**, the **Projects** tab lists the other projects of the solution. Select the check box
   of `Lib`.
3. Choose **Add**.

`App.csproj` now has a line `<ProjectReference Include="../Lib/Lib.csproj" />`. The **Browse** tab adds an assembly from disk
instead. If the solution has no other project, the **Projects** tab says so.

## Use it and run {#use-it-and-run}

Replace the code of `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Choose **Build > Build Solution**. The build makes `Lib` first and then `App`, because `App` refers to it. Run `App` with
**Debug > Run without debugger**. The program prints `Hello, OpenDevelop!`.

## Which project starts {#which-project-starts}

Run and debug start the startup project, here `App`. A library cannot start. To change the startup project, or to start
several programs together, see [The startup project](projects.md#the-startup-project).
