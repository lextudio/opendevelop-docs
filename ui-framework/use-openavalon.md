# Use the OpenAvalon packages

This page switches a LibreWPF or LibreWinForms project from the packages on nuget.org to those of OpenAvalon. Why you might
want that is explained in [OpenAvalon](openavalon.md).

## Add the package source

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

## Turn on the XAML source generator

The source generator is one of the features that only OpenAvalon has. Add this to the project file:

```xml
<PropertyGroup>
  <UseLibreWpfXamlSourceGenerator>true</UseLibreWpfXamlSourceGenerator>
</PropertyGroup>
```

## Report a problem

Open an issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); see
[OpenAvalon](openavalon.md#report-a-problem).
