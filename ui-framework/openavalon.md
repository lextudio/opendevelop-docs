# OpenAvalon

[OpenAvalon](https://github.com/lextudio/openavalon) is the testbed of LeXtudio for LibreWPF, LibreWinForms and ProGPU. New
ideas are tried there first, and the results are sent back to the main projects regularly. OpenDevelop is built with it.

For your own program, start with the packages from nuget.org, as in [Your first LibreWPF program](first-program.md). Use
OpenAvalon if you want to try one of the features below, and accept that they can change or break.

## What you can try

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

Try the same program with the packages from nuget.org first. If it fails there too, open the issue in the main project; if
not, open it in [OpenAvalon](https://github.com/lextudio/openavalon/issues). See [Getting help](README.md#getting-help).
