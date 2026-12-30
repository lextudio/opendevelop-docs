# Use the OpenAvalon packages

OpenAvalon publishes version-aligned preview packages on [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Use the same version of `OpenAvalon.Sdk` and any `OpenAvalon.*` packages you reference directly.

## Configure the package source {#add-the-package-source}

Enable nuget.org in your NuGet configuration; it is enabled by default in standard .NET installations. No GitHub token is needed for the public packages. Choose a version from the [OpenAvalon.Sdk package page](https://www.nuget.org/packages/OpenAvalon.Sdk). For example:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

For examples targeting desktop, iOS, Android and the browser, see the
[OpenAvalon samples](https://github.com/lextudio/openavalon/tree/main/samples). Platform workloads and additional tools
are required for mobile and browser targets.

## Turn on the XAML source generator {#turn-on-the-xaml-source-generator}

To compile XAML with the OpenAvalon source generator, add:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Report a problem {#report-a-problem}

Open an issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); see
[OpenAvalon](openavalon.md#report-a-problem).
