# Use the OpenAvalon packages

OpenAvalon publishes version-aligned packages to GitHub Packages. Use the same version of `OpenAvalon.Sdk` and any
`OpenAvalon.*` packages you reference directly. The packages are preview releases.

## Add the package source

1. Create a [GitHub personal access token (classic)](https://github.com/settings/tokens) with the `read:packages` scope.
2. Add the source to your user-level NuGet configuration:

   ```bash
   dotnet nuget add source https://nuget.pkg.github.com/lextudio/index.json --name lextudio_github --username YOUR_GITHUB_NAME --password YOUR_TOKEN --store-password-in-clear-text
   ```

3. Choose a release from the [OpenAvalon.Sdk package page](https://github.com/orgs/lextudio/packages/nuget/package/OpenAvalon.Sdk).
   For example, the following project uses the packages from publication run 188:

   ```xml
   <Project Sdk="OpenAvalon.Sdk/12.0.0-preview.188">
     <PropertyGroup>
       <OutputType>WinExe</OutputType>
       <TargetFramework>net10.0</TargetFramework>
       <UseWPF>true</UseWPF>
     </PropertyGroup>
   </Project>
   ```

> [!WARNING]
> The command stores the token as readable text in your user folder. Give it no other scope, and do not put it in a
> `NuGet.config` committed to a repository.

For examples targeting desktop, iOS, Android and the browser, see the
[OpenAvalon samples](https://github.com/lextudio/openavalon/tree/main/samples). Platform workloads and additional tools
are required for mobile and browser targets.

## Turn on the XAML source generator

To compile XAML with the OpenAvalon source generator, add:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Report a problem

Open an issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); see
[OpenAvalon](openavalon.md#report-a-problem).
