# OpenAvalon paketlerini kullanma

OpenAvalon, sürümleri hizalı önizleme paketlerini [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242) üzerinde yayınlar. `OpenAvalon.Sdk` ve doğrudan başvurduğunuz tüm `OpenAvalon.*` paketleri için aynı sürümü kullanın.

## Paket kaynağını yapılandırma {#add-the-package-source}

NuGet yapılandırmanızda nuget.org'u etkinleştirin; standart .NET kurulumlarında varsayılan olarak etkindir. Herkese açık paketler için GitHub belirteci gerekmez. [OpenAvalon.Sdk paket sayfasından](https://www.nuget.org/packages/OpenAvalon.Sdk) bir sürüm seçin. Örneğin:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Masaüstü, iOS, Android ve tarayıcıyı hedefleyen örnekler için [OpenAvalon örneklerine](https://github.com/lextudio/openavalon/tree/main/samples) bakın. Mobil ve tarayıcı hedefleri için platform iş yükleri ve ek araçlar gerekir.

## XAML kaynak üretecini açma {#turn-on-the-xaml-source-generator}

XAML'yi OpenAvalon kaynak üreteciyle derlemek için şunu ekleyin:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Sorun bildirme {#report-a-problem}

[OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) deposunda bir issue açın; [OpenAvalon](openavalon.md#report-a-problem) sayfasına bakın.
