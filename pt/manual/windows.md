# Janelas, painéis e disposições

A janela do IDE é composta por **painéis** à volta do editor. O painel Projetos, o painel Propriedades e o painel Saída são painéis. Uma **disposição** é uma organização deles.

Partes desta página vêm da leitura do código-fonte do OpenDevelop e não foram experimentadas no IDE. Essas partes dizem-no.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Conhecer o OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Mostrar e ocultar um painel {#show-and-hide-a-pad}

O menu **Ver** apresenta os painéis: Ferramentas, Estrutura, Erros, Lista de tarefas, Saída, Propriedades (F4), Projetos, Consola de gestão de pacotes e Vista de miniaturas do WPF Designer. O item **Ferramentas** por baixo contém mais: Resultados da pesquisa, Marcadores, Vista de definição, Testes de unidade e Consulta XPath. O item **Depurar** contém os painéis de depuração: Pontos de interrupção, Pilha de chamadas, Consola, Módulos carregados, Variáveis locais, Threads e Inspeção. **Terminal**, [C# Interactive e F# Interactive](interactive.md) também estão no menu Ver.

Um painel que não esteja aberto não aparece na janela. Escolha o respetivo item no menu Ver para o mostrar. O botão de fecho na barra de título de um painel oculta-o novamente. Um painel que tenha ocultado volta a abrir no seu próprio lado, como o Terminal em baixo. Numa janela nova, o painel Estrutura está oculto no lado esquerdo e os painéis Resultados da pesquisa, Marcadores e Vista de definição estão ocultos em baixo.

Pela leitura do código-fonte, a barra de título de um painel tem três botões:

- A seta abre um menu com os comandos Flutuar, Destacar para janela, Ancorar, Ocultar automaticamente e Ocultar. Confirme os nomes exatos no ecrã.
- O alfinete ativa e desativa a ocultação automática. Um painel que se oculta automaticamente recolhe-se na margem da janela.
- A cruz fecha o painel.

Arraste um painel para outro lado da janela ou deixe-o flutuar. A biblioteca de ancoragem suporta isto e nada no OpenDevelop o desativa; não foi experimentado. Não há nenhum comando que reponha um único painel.

No macOS e no Linux, também pode arrastar um painel ou um documento para uma janela flutuante, mover essa janela pelo seu único separador e voltar a ancorá-la, inclusive noutra janela flutuante. Com Wayland no Linux, um programa não pode escolher onde ficam as suas janelas. Por isso, um painel flutuante volta a abrir num local escolhido pelo sistema; o tamanho, a ancoragem e a ocultação automática são mantidos.

Quando fecha o último separador de um grupo ou de uma janela, o documento que utilizou antes fica ativo, pelo que os comandos do menu **Janela** continuam disponíveis.

## Disposições {#layouts}

Uma disposição é a organização dos painéis, guardada com um nome. As disposições estão no menu **Janela** do OpenDevelop 6.0:

| Item de menu | O que faz |
|---|---|
| **Guardar disposição da janela** | Guarda a organização atual com um nome que escreve. |
| **Aplicar disposição da janela** | Um submenu. Apresenta **Disposição predefinida**, **Disposição do descompilador** e **Apenas documentos**, e depois as disposições que guardou. |
| **Gerir disposições da janela** | Abre uma janela para as suas disposições guardadas. |
| **Repor disposição da janela** | Regressa à organização padrão. |

A partir da 6.0.1, para recuperar a sua própria disposição depois de **Apenas documentos** ou de um esquema guardado, escolha novamente o esquema assinalado. As alterações que fez nos painéis entretanto perdem-se.

A antiga lista da barra de ferramentas que dizia **Disposição predefinida**, e a entrada **&lt;Editar&gt;** com a respetiva janela **Edit layouts**, não estão nesta versão.

Estes passos foram experimentados com uma versão de teste da 6.0.0 em macOS através da automação do IDE, que faz o que os itens de menu fazem sem as respetivas janelas. Não abri **Guardar disposição da janela**, **Gerir disposições da janela** nem o submenu **Aplicar disposição da janela** com o rato; os nomes no submenu vêm da lista de menus da automação:

- Com os painéis Projetos, Propriedades e Lista de tarefas abertos, guardei a disposição como `Mine`. Depois ocultei todos os painéis. A janela mostrava apenas as barras de ferramentas e a área do editor. Aplicar `Mine` trouxe de volta os três painéis para onde estavam.
- **Apenas documentos** ocultou todos os painéis da mesma forma.
- Mudar o nome de uma disposição e eliminá-la funcionaram, e a lista guardada acompanhou. Aplicar um nome que não existe comunicou uma falha e não alterou nada.
- **Repor disposição da janela** voltou a colocar os separadores Projetos, Testes de unidade e Ferramentas à esquerda, o painel Propriedades à direita e manteve a Lista de tarefas em baixo, como na Disposição predefinida. O painel Lista de tarefas aberto permaneceu aberto.

Mais da mesma versão:

- Uma disposição que guardei continuava a ser apresentada depois de fechar o IDE e o arrancar novamente com a mesma pasta de definições, e aplicá-la comunicou êxito.
- Mudar para a **Disposição do descompilador** colocou os separadores Projetos, Caixa de ferramentas e Testes de unidade à esquerda, o painel Procurar acima do editor, os separadores Propriedades e Chat à direita e os painéis Analisar, Lista de erros, Saída e Lista de tarefas em baixo.
- Depurei um pequeno programa de consola até um ponto de interrupção. Durante a sessão, a disposição ativa chamava-se Debug, e depois de parar a sessão era novamente Default.

O que não experimentei: abrir **Guardar disposição da janela** e **Gerir disposições da janela** com o rato. Quando executei esses comandos a partir da automação do IDE, nenhuma janela apareceu, pelo que não pude ver o seu aspeto. Os próprios menus são janelas pop-up em que a minha ferramenta de teste não consegue clicar.

## Ecrã inteiro {#full-screen}

**Ver > Ecrã inteiro** faz com que a janela cubra todo o ecrã principal sem moldura. Escolha-o novamente para sair. Não tem atalho. Isto vem do código-fonte; o aspeto em macOS não foi verificado.

## Onde são armazenadas as disposições {#where-layouts-are-stored}

As disposições guardadas são ficheiros na pasta `layouts/saved` da pasta de definições. Um ficheiro, `Index.xml`, apresenta-as, e cada disposição é um ficheiro com um nome gerado, como `27bb7569974c484eadfeae97ace0019a.xml`. A organização incorporada é `layouts/Default.xml`.

| Sistema | Pasta de definições |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Vi os ficheiros apenas na pasta de definições de uma execução de teste em macOS; as pastas do Windows e do Linux vêm do código-fonte. A opção de arranque `-configdir:<folder>` move a pasta de definições completa.
