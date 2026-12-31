# Použití balíčků OpenAvalon

OpenAvalon publikuje balíčky verze Preview se sladěnými verzemi na [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Používejte stejnou verzi `OpenAvalon.Sdk` a všech balíčků `OpenAvalon.*`, na které odkazujete přímo.

## Nastavení zdroje balíčků {#add-the-package-source}

V konfiguraci NuGetu povolte nuget.org; ve standardních instalacích .NET je povolen ve výchozím nastavení. Pro veřejné balíčky není potřeba žádný token GitHubu. Verzi zvolte na [stránce balíčku OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Například:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Příklady cílící na desktop, iOS, Android a prohlížeč najdete v [ukázkách OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples). Pro mobilní zařízení a prohlížeč jsou potřeba úlohy platforem a další nástroje.

## Zapnutí generátoru zdrojového kódu XAML {#turn-on-the-xaml-source-generator}

Chcete-li kompilovat XAML generátorem zdrojového kódu OpenAvalon, přidejte:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Nahlášení problému {#report-a-problem}

Otevřete issue v [OpenDevelopu](https://github.com/lextudio/OpenDevelop/issues/new/choose); viz [OpenAvalon](openavalon.md#report-a-problem).
