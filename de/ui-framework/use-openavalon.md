# Die OpenAvalon-Pakete verwenden

OpenAvalon veröffentlicht versionsgleiche Vorschaupakete auf [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Verwenden Sie dieselbe Version von `OpenAvalon.Sdk` und aller `OpenAvalon.*`-Pakete, auf die Sie direkt verweisen.

## Die Paketquelle konfigurieren {#add-the-package-source}

Aktivieren Sie nuget.org in Ihrer NuGet-Konfiguration; in Standardinstallationen von .NET ist es standardmäßig aktiviert. Für die öffentlichen Pakete ist kein GitHub-Token nötig. Wählen Sie eine Version auf der [Paketseite von OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Zum Beispiel:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Beispiele für Desktop, iOS, Android und den Browser finden Sie in den [OpenAvalon-Beispielen](https://github.com/lextudio/openavalon/tree/main/samples). Für Mobil- und Browserziele sind Plattform-Workloads und zusätzliche Werkzeuge erforderlich.

## Den XAML-Quellgenerator einschalten {#turn-on-the-xaml-source-generator}

Um XAML mit dem XAML-Quellgenerator von OpenAvalon zu kompilieren, fügen Sie hinzu:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Ein Problem melden {#report-a-problem}

Eröffnen Sie ein Issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); siehe [OpenAvalon](openavalon.md#report-a-problem).
