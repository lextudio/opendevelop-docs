# OpenAvalon

[OpenAvalon](https://github.com/lextudio/openavalon) is the distribution of LibreWPF, LibreWinForms and ProGPU that
LeXtudio builds. OpenDevelop is built with it, and it is treated as part of OpenDevelop.

## OpenAvalon or the packages on nuget.org?

The packages on nuget.org come from the main projects. Their last release is `0.1.0-preview.69`, from October 2026.
LibreWPF and LibreWinForms have been quiet since then:

- the last changes on the default branches of [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) and
  [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) are from mid-October 2026;
- our pull requests sent since November have had no review;
- a [question about the roadmap](https://github.com/wieslawsoltes/LibreWPF/discussions/316) from 27 November has no answer.

Their author now works mostly on ProGPU and on Rust projects, such as [FerroUI](https://github.com/wieslawsoltes/FerroUI).
That is the author's decision. But it means a new release on nuget.org may take a long time.

OpenAvalon has moved on since then. Among other things, it adds:

- native Wayland windows on Linux;
- docking windows that can be torn off and moved on X11 and Wayland;
- drag and drop out of a window on macOS, X11 and Wayland;
- input methods in text boxes;
- touch on Wayland.

Fixes are still sent to the main projects as small pull requests, but they arrive there only when they are accepted.

So, for now, OpenAvalon is the better choice if you need these fixes. The packages on nuget.org are the simpler start,
because they need no GitHub token; [Your first LibreWPF program](first-program.md) uses them.

OpenAvalon is not published to nuget.org. The package names there belong to the main projects, and we do not want to
compete with them. There are no plans to publish it under other names for now, so it stays on GitHub Packages. If we find
that LibreWPF and LibreWinForms are no longer updated for a long time, we will consider publishing OpenAvalon publicly as
packages of its own.

We test our own work, such as OpenDevelop and the changes we send to libraries like AvalonDock, with OpenAvalon only. We do
not test it with older packages from nuget.org.

## Features that are not in the main projects

These go further than fixes. They can still change or break.

| Feature | What it does | State |
|---|---|---|
| XAML source generator | Turns XAML into C# when you build. A wrong binding path becomes a build error if the XAML names its data type. | Works on request. The normal XAML compiler stays the default. |
| NativeAOT | Makes one native executable that needs no installed .NET and no just-in-time compiler. | A prototype on macOS with Apple silicon. Windows and Linux are planned. |
| F# | Uses the XAML source generator for F# projects. | Preview. C# expressions in XAML do not work. |
| Android and iOS | Runs a LibreWPF view in a mobile app. | A sample for the emulator and the simulator. |

To turn on the source generator, add this to the project file:

```xml
<PropertyGroup>
  <UseLibreWpfXamlSourceGenerator>true</UseLibreWpfXamlSourceGenerator>
</PropertyGroup>
```

The OpenAvalon repository has the details:

- [README](https://github.com/lextudio/openavalon#readme): what each feature can do now;
- [samples](https://github.com/lextudio/openavalon/tree/main/samples): `XsgMixed`, `XsgNativeAot` and `XsgApp`;
- [Porting a WPF program to NativeAOT](https://github.com/lextudio/openavalon/blob/main/doc/nativeaot-wpf-app-porting.md): notes
  from a real program.

## Get the packages

The packages are on GitHub Packages, not on nuget.org. GitHub asks for an account even for public packages, so this takes
some setup:

1. On GitHub, create a [personal access token (classic)](https://github.com/settings/tokens) with only the `read:packages`
   scope.
2. Add the package source to the NuGet settings of your user account:

   ```bash
   dotnet nuget add source https://nuget.pkg.github.com/lextudio/index.json --name lextudio_github --username YOUR_GITHUB_NAME --password YOUR_TOKEN --store-password-in-clear-text
   ```

3. Find a version on the [package page](https://github.com/orgs/lextudio/packages/nuget/package/LibreWPF.Sdk). It is longer
   than the ones on nuget.org, such as `0.1.0-preview.69.136.1`.
4. Use that version in the first line of the project file.

> [!WARNING]
> This stores the token as readable text in your user folder. Give it no other scope, and never write it into a
> `NuGet.config` in your repository.

Take all packages from the same version of OpenAvalon. Do not mix them with the ones from nuget.org.

To go back, write the version from nuget.org into the project file again.

## Report a problem

Open an issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose), also when the problem has nothing
to do with the IDE. The OpenAvalon repository does not take issues. Name the package version, the operating system and its
architecture, and attach a small program that shows the problem.
