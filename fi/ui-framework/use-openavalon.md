# Käytä OpenAvalon-paketteja

OpenAvalon julkaisee versioiltaan yhtenäisiä esiversiopaketteja [nuget.orgissa](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Käytä samaa versiota `OpenAvalon.Sdk`:sta ja kaikista `OpenAvalon.*`-paketeista, joihin viittaat suoraan.

## Määritä pakettilähde {#add-the-package-source}

Ota nuget.org käyttöön NuGet-asetuksissasi; se on oletuksena käytössä tavallisissa .NET-asennuksissa. Julkisiin paketteihin ei tarvita GitHub-tokenia. Valitse versio [OpenAvalon.Sdk-paketin sivulta](https://www.nuget.org/packages/OpenAvalon.Sdk). Esimerkiksi:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Esimerkit työpöydälle, iOS:lle, Androidille ja selaimelle ovat [OpenAvalonin esimerkeissä](https://github.com/lextudio/openavalon/tree/main/samples). Mobiili- ja selainkohteet vaativat alustatyökuormia ja lisätyökaluja.

## Ota XAML-lähdekoodigeneraattori käyttöön {#turn-on-the-xaml-source-generator}

Käännä XAML OpenAvalonin lähdekoodigeneraattorilla lisäämällä:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Ilmoita ongelmasta {#report-a-problem}

Avaa issue säilössä [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); katso [OpenAvalon](openavalon.md#report-a-problem).
