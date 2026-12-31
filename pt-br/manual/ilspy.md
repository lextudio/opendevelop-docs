# Usar o OpenDevelop no lugar do ILSpy

O [ILSpy](https://github.com/icsharpcode/ILSpy) é o descompilador .NET de código aberto. O OpenDevelop tem o mecanismo dele e a maioria das funções dele dentro do IDE, portanto você pode estudar uma biblioteca compilada sem outro programa.

Comece por [Ler um assembly sem o código-fonte](assemblies.md): ele explica como abrir um assembly, ler o código e salvá-lo. Esta página trata das funções que você conhece do ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Ver código sem ter o código-fonte](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## O que mudou de lugar na 6.0 {#moved}

Antes da 6.0, o descompilador do OpenDevelop tinha o próprio painel **Assemblies**. Agora:

| No ILSpy e antes da 6.0 | A partir da 6.0.0 |
|---|---|
| A árvore de assemblies | O painel **Projetos**. Cada assembly é um projeto somente leitura |
| Namespaces, tipos e membros na árvore | [Abaixo do assembly](assemblies.md#find-a-type) no painel **Projetos** |
| Tipos base e tipos derivados na árvore | Abaixo de cada tipo. Também **Localizar símbolos base** e **Localizar símbolos derivados** no menu do editor |
| **Metadata**, **Referências** e **Recursos** | Abaixo do assembly no painel **Projetos** |
| O menu de um assembly | O menu do assembly no painel **Projetos** |
| Os painéis **Pesquisar** e **Analisar** | Os mesmos painéis |

A barra de ferramentas do descompilador tem a pesquisa, as listas de assemblies, a linguagem, a versão do C# e **Opções...**. **Janelas > Aplicar Layout da Janela > Layout do descompilador** coloca o painel **Pesquisar** acima do código e o painel **Analisar** abaixo dele.

## Pesquisa {#search}

Escolha o botão de pesquisa da barra de ferramentas do descompilador e digite um nome. Um prefixo restringe a pesquisa:

| Prefixo | Localiza |
|---|---|
| `t:` | tipos, por exemplo `t:JsonConvert` |
| `m:` | membros |
| `n:` | namespaces |
| `a:` | assemblies |
| `c:` | constantes |
| `/.../` | nomes que correspondem a uma expressão regular |
| `inassembly:` e `innamespace:` | apenas nesse assembly ou namespace |

Para a última linha, você não precisa digitar: clique com o botão direito no código e escolha **Limitar a pesquisa a este assembly** ou **Limitar a pesquisa a este namespace**. Um clique duplo em um resultado abre o arquivo do projeto no lugar certo.

A pesquisa abrange os assemblies que estão abertos. Para incluir as bibliotecas que um assembly usa, clique com o botão direito no assembly e escolha **Carregar dependências**.

## Ler IL {#read-il}

Clique com o botão direito em um tipo ou método no código e escolha **Mostrar IL**. Para um método, **Mostrar IL com C#** também coloca as instruções C# entre as instruções IL.

A lista de linguagens da barra de ferramentas do descompilador também tem **C#**, **IL** e **IL with C#**. Ela vale para o que o próprio descompilador mostra; os arquivos de um projeto continuam em C#.

## Descobrir onde algo é usado {#find-where-something-is-used}

Clique com o botão direito em um tipo ou membro no código e escolha **Analisar**. O painel **Analisar** mostra grupos como **Used By**, **Uses**, **Implements** e **Implemented By**; quais aparecem depende do que você escolheu. Abra um grupo para executar a pesquisa dele. O grupo então mostra o número de resultados e o tempo, como **Used By (3 in 57ms)**. Um grupo que não encontra nada fica vazio e não mostra número.

Um clique duplo em um resultado abre o código. Para tirar um símbolo do painel, clique nele com o botão direito e escolha **Remover**.

## Metadados e recursos {#metadata}

Abra o assembly no painel **Projetos**. **Metadata** tem os cabeçalhos e as tabelas do arquivo, e cada um abre como uma grade. **Referências** diz de qual arquivo cada biblioteca foi carregada. **Recursos** tem os arquivos incorporados.

Um recurso XAML compilado (`.baml`) abre como XAML, também no macOS e no Linux. Neles, o SDK do .NET fornece os assemblies de referência da Microsoft para o WPF e pode baixá-los do NuGet na primeira vez. Você precisa do SDK do .NET, mas não de rede: sem os assemblies de referência, o XAML ainda abre, apenas com mais palavras do que o original.

Para salvar o que um item mostra, clique nele com o botão direito e escolha **Save Code...**. Para várias referências selecionadas, **Decompile to new tab** as mostra em um único documento.

**Save Code...** no menu de um recurso `.baml` salva o arquivo compilado, não o XAML. Salve o assembly como projeto para obter arquivos `.xaml`.

## Mais no menu de um assembly {#assembly-menu}

| Item de menu | O que faz |
|---|---|
| **Comparar com...** | Compara o assembly com outro arquivo. Para dois assemblies abertos, selecione os dois e escolha **Comparar** |
| **Criar diagrama...** | Grava um diagrama dos tipos como uma página web |
| **Gerar PDB portátil** | Grava símbolos para um assembly que não tem nenhum |
| **Selecionar PDB...** | Usa o PDB que você escolher, e as variáveis locais recebem os nomes dele |
| **Definir estrutura de destino...** e **Redefinir estrutura de destino** | Informa para qual framework as referências do assembly são procuradas |
| **Extrair todas as entradas do pacote** | Grava em uma pasta os arquivos contidos em um programa de arquivo único. **Extract package entry** grava um |
| **Abrir pasta no Explorador de Arquivos** e **Abrir no Terminal** | Vão até a pasta do arquivo |
| **Recarregar** | Lê o arquivo novamente, por exemplo depois de uma compilação |

## Listas de assemblies e opções {#toolbar}

Uma lista de assemblies é um conjunto nomeado de assemblies abertos. Escolha uma na barra de ferramentas do descompilador, e o OpenDevelop fecha os assemblies que não estão nela. **Gerenciar listas de assemblies** adiciona e remove listas.

**Opções...** abre **Ferramentas > Opções** na página **Descompilador**.

## Opções do descompilador {#options}

**Ferramentas > Opções > Descompilador** tem a versão do C# e cada opção do descompilador, em grupos pela versão do C# que introduziu o recurso, seguidos de outros grupos. Digite na caixa **Filtro** para localizar uma opção. **Restaurar padrões** coloca os padrões do descompilador na página, e **OK** os armazena. Depois de **OK**, os assemblies abertos são descompilados novamente.

**Ferramentas > Opções > Descompilador > Exibição** tem:

- **Recuo**: tabulações ou espaços, o tamanho da tabulação e o tamanho do recuo;
- **Opções de exibição da descompilação**: informações dos símbolos de depuração, os deslocamentos e bytes brutos antes de cada instrução e os blobs de atributos personalizados decodificados;
- **Opções da exibição em árvore**: tokens de metadados, tabelas de metadados vazias e namespaces aninhados;
- **Outras opções**: ordenação dos resultados de pesquisa por relevância.

Números de linha, quebra de linha e configurações semelhantes do ILSpy não existem. O código descompilado abre no editor do IDE, que tem as próprias opções.

## Escolher o idioma da interface {#language}

O OpenDevelop toma o idioma do seu sistema; você também pode escolhê-lo em **Ferramentas > Opções**. As funções do descompilador o seguem. As traduções são automáticas, e nenhum falante nativo as revisou.

## Não testado {#not-tried}

Testei as funções no macOS e no Linux, principalmente por meio da automação do IDE. Não testados: os botões das listas de assemblies e as tabelas de metadados no Windows.

## Consulte também {#see-also}

- [Ler um assembly sem o código-fonte](assemblies.md)
- [Depurar código sem código-fonte](debugging.md#decompiled-code)
