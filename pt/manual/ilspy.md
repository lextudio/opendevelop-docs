# Utilizar o OpenDevelop como substituto do ILSpy

O [ILSpy](https://github.com/icsharpcode/ILSpy) é o descompilador .NET de código aberto. O OpenDevelop tem o respetivo motor e a maior parte das suas funções dentro do IDE, pelo que pode estudar uma biblioteca compilada sem outro programa.

Comece por [Ler uma assemblagem sem o código-fonte](assemblies.md): diz como abrir uma assemblagem, ler o código e guardá-lo. Esta página é sobre as funções que conhece do ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Ver código sem ter o código-fonte](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## O que mudou de sítio na 6.0 {#moved}

Antes da 6.0, o descompilador do OpenDevelop tinha o seu próprio painel **Assemblagens**. Agora:

| No ILSpy e antes da 6.0 | A partir da 6.0.0 |
|---|---|
| A árvore de assemblagens | O painel **Projetos**. Cada assemblagem é um projeto só de leitura |
| Espaços de nomes, tipos e membros na árvore | [Abaixo da assemblagem](assemblies.md#find-a-type) no painel **Projetos** |
| Tipos base e tipos derivados na árvore | Abaixo de cada tipo. Também **Localizar símbolos base** e **Localizar símbolos derivados** no menu do editor |
| **Metadados**, **Referências** e **Recursos** | Abaixo da assemblagem no painel **Projetos** |
| O menu de uma assemblagem | O menu da assemblagem no painel **Projetos** |
| Os painéis **Procurar** e **Analisar** | Os mesmos painéis |

A barra de ferramentas do descompilador tem a pesquisa, as listas de assemblagens, a linguagem, a versão de C# e **Opções**. **Janela > Aplicar disposição da janela > Disposição do descompilador** coloca o painel **Procurar** acima do código e o painel **Analisar** abaixo.

## Procurar {#search}

Escolha o botão de pesquisa da barra de ferramentas do descompilador e escreva um nome. Um prefixo restringe a pesquisa:

| Prefixo | Encontra |
|---|---|
| `t:` | tipos, por exemplo `t:JsonConvert` |
| `m:` | membros |
| `n:` | espaços de nomes |
| `a:` | assemblagens |
| `c:` | constantes |
| `/.../` | nomes que correspondam a uma expressão regular |
| `inassembly:` e `innamespace:` | apenas nessa assemblagem ou espaço de nomes |

Para a última linha não precisa de escrever: clique com o botão direito no código e escolha **Limitar a pesquisa a esta assemblagem** ou **Limitar a pesquisa a este espaço de nomes**. Um duplo clique num resultado abre o ficheiro do projeto no sítio certo.

A pesquisa abrange as assemblagens abertas. Para incluir as bibliotecas que uma assemblagem utiliza, clique na assemblagem com o botão direito e escolha **Carregar dependências**.

## Ler IL {#read-il}

Clique com o botão direito num tipo ou método no código e escolha **Mostrar IL**. Num método, **Mostrar IL com C#** também coloca as instruções C# entre as instruções.

A lista de linguagens da barra de ferramentas do descompilador também tem **C#**, **IL** e **IL com C#**. Conta para o que o próprio descompilador mostra; os ficheiros de um projeto continuam em C#.

## Descobrir onde algo é utilizado {#find-where-something-is-used}

Clique com o botão direito num tipo ou membro no código e escolha **Analisar**. O painel **Analisar** mostra grupos como **Utilizado por**, **Utiliza**, **Implementa** e **Implementado por**; quais dependem do que escolheu. Abra um grupo para executar a respetiva pesquisa. O grupo mostra então o número de resultados e o tempo, como **Utilizado por (3 in 57ms)**. Um grupo que nada encontre fica vazio e não mostra número.

Um duplo clique num resultado abre o código. Para retirar um símbolo do painel, clique nele com o botão direito e escolha **Remover**.

## Metadados e recursos {#metadata}

Abra a assemblagem no painel **Projetos**. **Metadados** tem os cabeçalhos e tabelas do ficheiro, e cada um abre-se como uma grelha. **Referências** diz de que ficheiro cada biblioteca foi carregada. **Recursos** tem os ficheiros incorporados.

Um recurso XAML compilado (`.baml`) abre-se como XAML, também em macOS e Linux. Aí o SDK .NET fornece as assemblagens de referência da Microsoft para WPF, e pode transferi-las do NuGet da primeira vez. Precisa do SDK .NET, mas não de rede: sem as assemblagens de referência, o XAML abre-se na mesma, apenas com mais palavras do que o original.

Para guardar o que um item mostra, clique nele com o botão direito e escolha **Guardar código**. Para várias referências selecionadas, **Descompilar num novo separador** mostra-as num único documento.

**Guardar código** no menu de um recurso `.baml` guarda o ficheiro compilado, não o XAML. Guarde a assemblagem como projeto para obter ficheiros `.xaml`.

## Mais no menu de uma assemblagem {#assembly-menu}

| Item de menu | O que faz |
|---|---|
| **Comparar com** | Compara a assemblagem com outro ficheiro. Para duas assemblagens abertas, selecione ambas e escolha **Comparar** |
| **Criar diagrama** | Escreve um diagrama dos tipos como página Web |
| **Gerar PDB portátil** | Escreve símbolos para uma assemblagem que não os tenha |
| **Selecionar PDB** | Utiliza o PDB que escolher, e as variáveis locais recebem os respetivos nomes |
| **Definir framework de destino** e **Repor framework de destino** | Indica para que framework são procuradas as referências da assemblagem |
| **Extrair todas as entradas do pacote** | Escreve os ficheiros contidos num programa de ficheiro único numa pasta. **Extrair entrada do pacote** escreve um |
| **Abrir pasta contentora no Explorador** e **Abrir no Terminal** | Vão para a pasta do ficheiro |
| **Recarregar** | Lê novamente o ficheiro, por exemplo após uma compilação |

## Listas de assemblagens e opções {#toolbar}

Uma lista de assemblagens é um conjunto com nome de assemblagens abertas. Escolha uma na barra de ferramentas do descompilador e o OpenDevelop fecha as assemblagens que não estejam nela. **Gerir listas de assemblagens** adiciona e remove listas.

**Opções** abre **Ferramentas > Opções** na página **Descompilador**.

## Opções do descompilador {#options}

**Ferramentas > Opções > Descompilador** tem a versão de C# e todas as opções do descompilador, em grupos pela versão de C# que introduziu a funcionalidade, seguidos de outros grupos. Escreva na caixa **Filtro** para encontrar uma opção. **Repor predefinições** coloca as predefinições do descompilador na página, e **OK** armazena-as. Depois de **OK**, as assemblagens abertas são descompiladas novamente.

**Ferramentas > Opções > Descompilador > Apresentação** tem:

- **Avanço**: tabulações ou espaços, o tamanho da tabulação e o tamanho do avanço;
- **Opções da vista de descompilação**: informação dos símbolos de depuração, os deslocamentos e bytes brutos antes de cada instrução e blobs de atributos personalizados descodificados;
- **Opções da vista de árvore**: tokens de metadados, tabelas de metadados vazias e espaços de nomes aninhados;
- **Outras opções**: ordenação dos resultados da pesquisa por relevância.

Os números de linha, a mudança de linha automática e definições semelhantes do ILSpy não estão lá. O código descompilado abre-se no editor do IDE, que tem as suas próprias opções.

## Escolher a língua da interface {#language}

O OpenDevelop obtém a língua do seu sistema; também a pode escolher em **Ferramentas > Opções**. As funções do descompilador seguem-na. As traduções são feitas por máquina e nenhum falante nativo as reviu.

## Não experimentado {#not-tried}

Experimentei as funções em macOS e Linux, sobretudo através da automação do IDE. Não experimentados: os botões das listas de assemblagens e as tabelas de metadados em Windows.

## Consulte também {#see-also}

- [Ler uma assemblagem sem o código-fonte](assemblies.md)
- [Depurar código sem código-fonte](debugging.md#decompiled-code)
