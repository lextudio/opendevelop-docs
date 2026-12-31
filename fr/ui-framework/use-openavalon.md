# Utiliser les packages OpenAvalon

OpenAvalon publie sur [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242) des packages préliminaires aux versions alignées. Utilisez la même version de `OpenAvalon.Sdk` et de tous les packages `OpenAvalon.*` que vous référencez directement.

## Configurer la source de packages {#add-the-package-source}

Activez nuget.org dans votre configuration NuGet ; il est activé par défaut dans les installations .NET standard. Aucun jeton GitHub n'est nécessaire pour les packages publics. Choisissez une version sur la [page du package OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Par exemple :

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Pour des exemples visant le bureau, iOS, Android et le navigateur, voir les [exemples OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples). Des charges de travail de plateforme et des outils supplémentaires sont nécessaires pour les cibles mobiles et navigateur.

## Activer le générateur de source XAML {#turn-on-the-xaml-source-generator}

Pour compiler le XAML avec le générateur de source d'OpenAvalon, ajoutez :

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Signaler un problème {#report-a-problem}

Ouvrez une issue dans [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) ; voir [OpenAvalon](openavalon.md#report-a-problem).
