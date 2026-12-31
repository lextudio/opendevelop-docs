# Usar los paquetes de OpenAvalon

OpenAvalon publica paquetes preliminares con versiones alineadas en [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Use la misma versión de `OpenAvalon.Sdk` y de los paquetes `OpenAvalon.*` a los que haga referencia directamente.

## Configurar el origen de paquetes {#add-the-package-source}

Active nuget.org en su configuración de NuGet; está activado de forma predeterminada en las instalaciones estándar de .NET. No se necesita ningún token de GitHub para los paquetes públicos. Elija una versión en la [página del paquete OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Por ejemplo:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Para ver ejemplos para escritorio, iOS, Android y el navegador, consulte los [ejemplos de OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples). Los destinos móviles y de navegador requieren cargas de trabajo de plataforma y herramientas adicionales.

## Activar el generador de código fuente de XAML {#turn-on-the-xaml-source-generator}

Para compilar XAML con el generador de código fuente de OpenAvalon, agregue:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Notificar un problema {#report-a-problem}

Abra una incidencia en [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); consulte [OpenAvalon](openavalon.md#report-a-problem).
