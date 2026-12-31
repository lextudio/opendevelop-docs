# Använd OpenAvalon-paketen

OpenAvalon publicerar versionssamordnade förhandspaket på [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Använd samma version av `OpenAvalon.Sdk` och av de `OpenAvalon.*`-paket som du refererar till direkt.

## Konfigurera paketkällan {#add-the-package-source}

Aktivera nuget.org i din NuGet-konfiguration; den är aktiverad som standard i vanliga .NET-installationer. Ingen GitHub-token behövs för de offentliga paketen. Välj en version på [paketsidan för OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Till exempel:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

För exempel med skrivbord, iOS, Android och webbläsaren som mål, se [OpenAvalon-exemplen](https://github.com/lextudio/openavalon/tree/main/samples). Plattformarnas arbetsbelastningar och ytterligare verktyg krävs för mobil- och webbläsarmål.

## Slå på XAML-källgeneratorn {#turn-on-the-xaml-source-generator}

För att kompilera XAML med OpenAvalons källgenerator lägger du till:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Rapportera ett problem {#report-a-problem}

Öppna ett ärende i [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); se [OpenAvalon](openavalon.md#report-a-problem).
