# Używanie pakietów OpenAvalon

OpenAvalon publikuje pakiety zapoznawcze o zgodnych wersjach na [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Używaj tej samej wersji `OpenAvalon.Sdk` i wszystkich pakietów `OpenAvalon.*`, do których odwołujesz się bezpośrednio.

## Konfigurowanie źródła pakietów {#add-the-package-source}

Włącz nuget.org w konfiguracji NuGet; w standardowych instalacjach .NET jest włączony domyślnie. Do publicznych pakietów nie jest potrzebny token GitHub. Wybierz wersję na [stronie pakietu OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Na przykład:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Przykłady dla komputerów, iOS, Android i przeglądarki znajdziesz w [przykładach OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples). Dla platform mobilnych i przeglądarki potrzebne są pakiety robocze platformy i dodatkowe narzędzia.

## Włączanie generatora źródeł XAML {#turn-on-the-xaml-source-generator}

Aby kompilować XAML generatorem źródeł OpenAvalon, dodaj:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Zgłaszanie problemu {#report-a-problem}

Otwórz zgłoszenie w [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); zobacz [OpenAvalon](openavalon.md#report-a-problem).
