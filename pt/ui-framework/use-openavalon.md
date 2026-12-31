# Utilizar os pacotes OpenAvalon

O OpenAvalon publica pacotes de pré-visualização com versões alinhadas no [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Utilize a mesma versão do `OpenAvalon.Sdk` e de quaisquer pacotes `OpenAvalon.*` a que faça referência diretamente.

## Configurar a origem de pacotes {#add-the-package-source}

Ative o nuget.org na sua configuração do NuGet; está ativado por predefinição nas instalações padrão do .NET. Não é necessário um token do GitHub para os pacotes públicos. Escolha uma versão na [página do pacote OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Por exemplo:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Para exemplos com destino ao ambiente de trabalho, iOS, Android e ao browser, consulte os [exemplos do OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples). São necessárias cargas de trabalho de plataforma e ferramentas adicionais para destinos móveis e de browser.

## Ativar o gerador de código-fonte XAML {#turn-on-the-xaml-source-generator}

Para compilar XAML com o gerador de código-fonte do OpenAvalon, acrescente:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Comunicar um problema {#report-a-problem}

Abra um issue no [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); consulte [OpenAvalon](openavalon.md#report-a-problem).
