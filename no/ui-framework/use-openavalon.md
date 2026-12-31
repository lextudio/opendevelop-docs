# Bruke OpenAvalon-pakkene

OpenAvalon publiserer forhåndspakker med samordnede versjoner på [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Bruk samme versjon av `OpenAvalon.Sdk` og eventuelle `OpenAvalon.*`-pakker du refererer direkte til.

## Konfigurere pakkekilden {#add-the-package-source}

Aktiver nuget.org i NuGet-konfigurasjonen din; det er aktivert som standard i vanlige .NET-installasjoner. Det trengs ikke noe GitHub-token for de offentlige pakkene. Velg en versjon fra [pakkesiden for OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). For eksempel:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

For eksempler rettet mot skrivebord, iOS, Android og nettleser, se [OpenAvalon-eksemplene](https://github.com/lextudio/openavalon/tree/main/samples). Mål for mobil og nettleser krever plattformens arbeidsbelastninger og flere verktøy.

## Slå på XAML-kildegeneratoren {#turn-on-the-xaml-source-generator}

For å kompilere XAML med kildegeneratoren i OpenAvalon legger du til:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Rapportere et problem {#report-a-problem}

Opprett en sak i [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); se [OpenAvalon](openavalon.md#report-a-problem).
