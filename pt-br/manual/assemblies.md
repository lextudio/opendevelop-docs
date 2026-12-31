# Ler um assembly sem o código-fonte {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

O OpenDevelop mostra um programa ou uma biblioteca .NET compilados como código C#. Use isso para ver como funciona uma biblioteca que você usa, ou para examinar um programa que você compilou. O descompilador é o mecanismo do [ILSpy](https://github.com/icsharpcode/ILSpy).

Um assembly abre como um projeto somente leitura no painel **Projetos**. O painel **Assemblies** das versões anteriores deixou de existir. Para mais funções do descompilador, como **Analisar**, tabelas de metadados e comparação, consulte [Usar o OpenDevelop no lugar do ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Ver código sem ter o código-fonte](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Abrir um assembly {#open-an-assembly}

1. Escolha **Arquivo > Abrir > Assembly...**.
2. Selecione um ou mais arquivos `.dll` ou `.exe`, um pacote NuGet (`.nupkg`) ou um programa publicado como arquivo único.

Você não precisa de solução para isso. Se houver uma aberta, o assembly aparece ao lado dos projetos dela.

Um pacote pode conter a mesma biblioteca para várias versões do .NET. O OpenDevelop então pergunta quais são os **Assemblies a abrir**, e o do .NET mais novo já vem selecionado. Se você abrir dois deles, ambos têm o mesmo nome no painel **Projetos**; as primeiras linhas de cada arquivo dizem de qual ele vem.

### Outras formas de abrir {#other-ways-in}

- **Arquivo > Abrir > Abrir de um processo em execução...** lista os programas .NET em execução na sua conta. Selecione um para ver os assemblies dele e depois adicione os que quiser, ou escolha **Adicionar Assembly de Entrada**.
- **Arquivo > Abrir > Abrir assembly do GAC...** existe apenas no Windows.
- **Ir para definição** em um tipo ou membro de uma biblioteca abre o código dele quando não há código-fonte.
- Durante a depuração, abra um quadro que não tem código-fonte. Consulte [Depurar código sem código-fonte](debugging.md#decompiled-code).

Os assemblies que você mesmo abriu são reabertos na próxima inicialização. Os que o OpenDevelop abriu para uma definição não são. Para fechar um, clique nele com o botão direito no painel **Projetos** e escolha **Fechar**.

## Localizar um tipo ou um membro {#find-a-type}

Expanda o assembly no painel **Projetos** para ver os namespaces. Expanda um namespace para ver os tipos, e um tipo para ver os membros. Um tipo também tem **Base Types** e, se outros tipos puderem derivar dele, **Derived Types**.

- Clique uma vez em um tipo ou membro para ver qual arquivo tem o código dele. A pasta **Código-fonte** se abre, e uma moldura marca o arquivo. O que você clicou permanece selecionado, e nenhum arquivo é aberto.
- Clique duas vezes em um tipo ou membro para abrir o código na linha certa.
- Clique nele com o botão direito e escolha **Mostrar no código-fonte** para ir até o arquivo no painel. O mesmo menu tem **Analisar**, **Decompile to new tab** e **Save Code...**.

A pasta **Código-fonte** tem todos os arquivos C# do assembly, um para cada tipo, e está fechada no início. O arquivo que você tem no editor também é marcado ali.

<a id="the-toolbar"></a>

## Ler o código {#read-the-code}

Abra um tipo, ou um arquivo em **Código-fonte**. A guia dele tem um cadeado e **[decompiled]** depois do nome. Você pode ler e copiar o código, mas não alterá-lo.

As primeiras linhas dizem de onde o código vem: o assembly e a versão, o arquivo ou o pacote, e as versões do mecanismo do descompilador e do OpenDevelop. Quando o assembly tem um PDB, as variáveis locais mantêm os nomes do código-fonte.

- **Ir para definição** e **Localizar Referências** funcionam como no seu próprio código. **Localizar Referências** também vai entre o seu código e um assembly aberto, nas duas direções.
- **Localizar símbolos base** e **Localizar símbolos derivados** listam os tipos acima e abaixo de um tipo.
- **Pesquisar no Microsoft Docs...** abre a documentação de um tipo ou membro .NET no seu navegador.
- **Mostrar IL** abre o [IL](ilspy.md#read-il) de um tipo ou método.

Esses itens estão no menu que o clique com o botão direito em um nome abre. Na primeira vez, o menu pode não ter **Ir para definição**, **Localizar Referências** e os dois seguintes, porque o OpenDevelop ainda está procurando o nome. Abra o menu de novo.

## Salvar como projeto {#save-as-a-project}

Clique com o botão direito no assembly no painel **Projetos**, escolha **Salvar como projeto C#...** e selecione uma pasta. O OpenDevelop cria nela uma pasta com o nome do assembly. Se essa pasta já existir e não estiver vazia, nada é salvo. Para salvar vários assemblies juntos, selecione-os e escolha **Salvar como solução...**.

Uma mensagem informa quantas partes não puderam ser descompiladas. Os recursos também são salvos, e o XAML compilado volta a ser arquivos `.xaml`.

O código salvo é um ponto de partida e pode não compilar sem alterações. O projeto de uma biblioteca .NET Standard pode fazer referência a arquivos do runtime do .NET no seu computador. Se ele não compilar, substitua essas referências pelos pacotes NuGet que a biblioteca usa.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Opções {#options}

**Ferramentas > Opções > Descompilador** define a versão do C# e o estilo do código. Depois de **OK**, os assemblies abertos são descompilados novamente. Consulte [as opções do descompilador](ilspy.md#options).

Desmarque **Descompilar código sem símbolos ao depurar** se você não quiser código descompilado durante uma sessão de depuração.

## Testado e não testado {#tried-and-not-tried}

Testei esses passos no macOS e no Linux com Newtonsoft.Json, Serilog, as bibliotecas do .NET e programas meus, principalmente por meio da automação do IDE. No Windows, os desenvolvedores testaram a abertura a partir do GAC e de um processo em execução.

Testei os tipos e membros no painel **Projetos** com Newtonsoft.Json em uma versão de teste da 6.0.0 no macOS, por meio da automação, não com um mouse de verdade.
