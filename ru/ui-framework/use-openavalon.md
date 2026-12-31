# Использование пакетов OpenAvalon

OpenAvalon публикует согласованные по версии предварительные пакеты на [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Используйте одну и ту же версию `OpenAvalon.Sdk` и всех пакетов `OpenAvalon.*`, на которые ссылаетесь напрямую.

## Настройка источника пакетов {#add-the-package-source}

Включите nuget.org в конфигурации NuGet; в стандартных установках .NET он включён по умолчанию. Для общедоступных пакетов токен GitHub не нужен. Выберите версию на [странице пакета OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Например:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Примеры для настольных систем, iOS, Android и браузера см. в [примерах OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples). Для мобильных и браузерных целей нужны рабочие нагрузки платформ и дополнительные инструменты.

## Включение генератора исходного кода XAML {#turn-on-the-xaml-source-generator}

Чтобы компилировать XAML генератором исходного кода OpenAvalon, добавьте:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Сообщить о проблеме {#report-a-problem}

Откройте задачу в [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); см. [OpenAvalon](openavalon.md#report-a-problem).
