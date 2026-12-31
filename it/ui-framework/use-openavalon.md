# Usare i pacchetti OpenAvalon

OpenAvalon pubblica su [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242) pacchetti in versione preliminare con versioni allineate. Usa la stessa versione di `OpenAvalon.Sdk` e di tutti i pacchetti `OpenAvalon.*` a cui fai riferimento direttamente.

## Configurare l'origine dei pacchetti {#add-the-package-source}

Abilita nuget.org nella configurazione di NuGet; nelle installazioni standard di .NET è abilitato per impostazione predefinita. Per i pacchetti pubblici non serve un token GitHub. Scegli una versione dalla [pagina del pacchetto OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Ad esempio:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Per esempi destinati a desktop, iOS, Android e browser, vedi gli [esempi di OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples). Per le destinazioni mobili e browser servono i workload di piattaforma e strumenti aggiuntivi.

## Attivare il generatore di codice sorgente XAML {#turn-on-the-xaml-source-generator}

Per compilare lo XAML con il generatore di codice sorgente di OpenAvalon, aggiungi:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Segnalare un problema {#report-a-problem}

Apri un'issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); vedi [OpenAvalon](openavalon.md#report-a-problem).
