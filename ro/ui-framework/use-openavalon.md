# Folosiți pachetele OpenAvalon

OpenAvalon publică pachete preliminare cu versiuni aliniate pe [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Folosiți aceeași versiune pentru `OpenAvalon.Sdk` și pentru orice pachete `OpenAvalon.*` la care faceți referire direct.

## Configurați sursa de pachete {#add-the-package-source}

Activați nuget.org în configurația NuGet; este activat implicit în instalările .NET standard. Pentru pachetele publice nu este necesar un token GitHub. Alegeți o versiune de pe [pagina pachetului OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). De exemplu:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Pentru exemple care vizează desktop, iOS, Android și browser, consultați [exemplele OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples). Pentru țintele mobile și de browser sunt necesare workload-uri de platformă și instrumente suplimentare.

## Activați generatorul de cod sursă XAML {#turn-on-the-xaml-source-generator}

Pentru a compila XAML cu generatorul de cod sursă OpenAvalon, adăugați:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Raportați o problemă {#report-a-problem}

Deschideți o problemă (issue) în [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); consultați [OpenAvalon](openavalon.md#report-a-problem).
