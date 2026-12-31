# Usar os pacotes OpenAvalon

O OpenAvalon publica pacotes de versão prévia com versões alinhadas no [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk/12.0.0-preview.242). Use a mesma versão do `OpenAvalon.Sdk` e de quaisquer pacotes `OpenAvalon.*` que você referencie diretamente.

## Configurar a origem de pacotes {#add-the-package-source}

Habilite o nuget.org na sua configuração do NuGet; ele vem habilitado por padrão nas instalações padrão do .NET. Nenhum token do GitHub é necessário para os pacotes públicos. Escolha uma versão na [página do pacote OpenAvalon.Sdk](https://www.nuget.org/packages/OpenAvalon.Sdk). Por exemplo:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <UseWPF>true</UseWPF>
  </PropertyGroup>
</Project>
```

Para exemplos voltados a desktop, iOS, Android e navegador, consulte os [exemplos do OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples). Cargas de trabalho de plataforma e ferramentas adicionais são necessárias para destinos móveis e de navegador.

## Ativar o gerador de código-fonte XAML {#turn-on-the-xaml-source-generator}

Para compilar XAML com o gerador de código-fonte do OpenAvalon, adicione:

```xml
<PropertyGroup>
  <UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
</PropertyGroup>
```

## Relatar um problema {#report-a-problem}

Abra uma issue no [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose); consulte [OpenAvalon](openavalon.md#report-a-problem).
