# O runtime .NET e o SDK .NET

O OpenDevelop utiliza o .NET em duas funções separadas. Esta página explica-as, para que saiba de que instalação vem um problema. Para escolher um SDK, consulte [Instalar o OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Abrir um projeto que já tem](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## O runtime executa o IDE {#the-runtime-runs-the-ide}

O próprio OpenDevelop é um programa .NET. Precisa do runtime .NET 11 e escolhe esse runtime quando arranca. Esta escolha só decide como o IDE é executado. Não decide como os seus projetos são compilados.

## O SDK compila os seus projetos {#the-sdk-builds-your-projects}

O restauro, a compilação, a execução, a depuração e os testes utilizam o SDK selecionado em **Ferramentas > Opções > Geral > SDK .NET**. Se não selecionou nenhum, o OpenDevelop utiliza o SDK da instalação .NET com que arrancou.

O OpenDevelop não vai à procura de outro SDK quando uma compilação falha. Se um projeto precisar de um SDK mais recente, selecione um nas opções; é o único sítio onde se faz a escolha. Variáveis de ambiente como `DOTNET_ROOT` também não a sobrepõem.

## Porque os dois são mantidos separados {#why-the-two-are-kept-apart}

Uma compilação utiliza um único SDK do princípio ao fim. Quando se misturam partes de duas instalações numa compilação, o MSBuild pode falhar com erros que não apontam para a causa, como `MSB4018` ou `MSB4216`. Manter a compilação no SDK selecionado evita isso e faz com que uma compilação no OpenDevelop se comporte como o `dotnet build` com o mesmo SDK.
