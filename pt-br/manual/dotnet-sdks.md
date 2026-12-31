# O runtime do .NET e o SDK do .NET

O OpenDevelop usa o .NET em duas funções separadas. Esta página as explica, para que você saiba de qual instalação vem um problema. Para escolher um SDK, consulte [Instalar o OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Abrir um projeto que você já tem](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## O runtime executa o IDE {#the-runtime-runs-the-ide}

O próprio OpenDevelop é um programa .NET. Ele precisa do runtime do .NET 11 e escolhe esse runtime quando é iniciado. Essa escolha decide apenas como o IDE é executado. Ela não decide como os seus projetos são compilados.

## O SDK compila os seus projetos {#the-sdk-builds-your-projects}

Restaurar, compilar, executar, depurar e testar usam o SDK selecionado em **Ferramentas > Opções > Geral > .NET SDK**. Se você não selecionou nenhum, o OpenDevelop usa o SDK da instalação do .NET com a qual foi iniciado.

O OpenDevelop não vai procurar outro SDK quando uma compilação falha. Se um projeto precisa de um SDK mais novo, selecione um nas opções; esse é o único lugar em que a escolha é feita. Variáveis de ambiente como `DOTNET_ROOT` também não a sobrepõem.

## Por que os dois são mantidos separados {#why-the-two-are-kept-apart}

Uma compilação usa um único SDK do começo ao fim. Quando partes de duas instalações são misturadas em uma compilação, o MSBuild pode falhar com erros que não apontam para perto da causa, como `MSB4018` ou `MSB4216`. Manter a compilação no SDK selecionado evita isso e faz uma compilação no OpenDevelop se comportar como `dotnet build` com o mesmo SDK.
