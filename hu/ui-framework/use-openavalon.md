# Az OpenAvalon-csomagok használata

Az OpenAvalon azonos verzióra igazított előzetes csomagokat tesz közzé a [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242) webhelyen. Az `OpenAvalon.Sdk` és a közvetlenül hivatkozott `OpenAvalon.*` csomagok azonos verzióját használja.

## A csomagforrás beállítása {#add-the-package-source}

Engedélyezze a nuget.org-ot a NuGet konfigurációjában; a szabványos .NET-telepítésekben alapértelmezés szerint engedélyezve van. A nyilvános csomagokhoz nem kell GitHub-token. Válasszon verziót az [OpenAvalon.Sdk csomag oldalán](https://www.nuget.org/packages/OpenAvalon.Sdk). Például:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Az asztali gépet, iOS-t, Androidot és böngészőt célzó példákért lásd az [OpenAvalon mintáit](https://github.com/lextudio/openavalon/tree/main/samples). A mobil- és böngészőcélokhoz platform-számításifeladatok és további eszközök szükségesek.

## Az XAML-forrásgenerátor bekapcsolása {#turn-on-the-xaml-source-generator}

Az XAML OpenAvalon-forrásgenerátorral való fordításához adja hozzá:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Probléma bejelentése {#report-a-problem}

Nyisson issue-t az [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) tárházban; lásd: [OpenAvalon](openavalon.md#report-a-problem).
