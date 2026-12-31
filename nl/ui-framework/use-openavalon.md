# De OpenAvalon-pakketten gebruiken

OpenAvalon publiceert op versie afgestemde previewpakketten op [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Gebruik dezelfde versie van `OpenAvalon.Sdk` en van alle `OpenAvalon.*`-pakketten waarnaar u rechtstreeks verwijst.

## De pakketbron configureren {#add-the-package-source}

Schakel nuget.org in uw NuGet-configuratie in; in standaardinstallaties van .NET is het standaard ingeschakeld. Voor de openbare pakketten is geen GitHub-token nodig. Kies een versie op de [pakketpagina van OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Bijvoorbeeld:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Zie de [OpenAvalon-voorbeelden](https://github.com/lextudio/openavalon/tree/main/samples) voor voorbeelden voor desktop, iOS, Android en de browser. Voor mobiele en browserdoelen zijn platformworkloads en aanvullende hulpprogramma’s vereist.

## De XAML-brongenerator inschakelen {#turn-on-the-xaml-source-generator}

Voeg het volgende toe om XAML met de OpenAvalon-brongenerator te compileren:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Een probleem melden {#report-a-problem}

Open een issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); zie [OpenAvalon](openavalon.md#report-a-problem).
