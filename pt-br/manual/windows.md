# Janelas, painéis e layouts

A janela do IDE é formada por **painéis** ao redor do editor. O painel Projetos, o painel Propriedades e o painel Saída são painéis. Um **layout** é uma disposição deles.

Partes desta página vêm da leitura do código-fonte do OpenDevelop e não foram testadas no IDE. Essas partes informam isso.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Conhecer o OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Mostrar e ocultar um painel {#show-and-hide-a-pad}

O menu **Exibir** lista os painéis: Ferramentas, Estrutura de Tópicos, Erros, Lista de Tarefas, Saída, Propriedades (F4), Projetos, Console do Gerenciador de Pacotes e Exibição de Miniaturas do Designer WPF. O item **Ferramentas** abaixo dele contém mais: Resultados da Pesquisa, Indicadores, Exibição de Definição, Testes de unidade e Consulta XPath. O item **Depurar** contém os painéis de depuração: Pontos de interrupção, Pilha de chamadas, Console, Módulos carregados, Variáveis Locais, Threads e Inspeção. **Terminal**, [C# Interactive e F# Interactive](interactive.md) também estão no menu Exibir.

Um painel que não está aberto não aparece na janela. Escolha o item dele no menu Exibir para mostrá-lo. O botão de fechar na barra de título de um painel o oculta novamente. Um painel que você ocultou abre de novo no próprio lado, como o Terminal na parte inferior. Em uma janela nova, o painel Estrutura de Tópicos fica oculto no lado esquerdo, e os painéis Resultados da Pesquisa, Indicadores e Exibição de Definição ficam ocultos na parte inferior.

Pela leitura do código-fonte, a barra de título de um painel tem três botões:

- A seta abre um menu com os comandos Flutuar, Detach to window, Encaixar, Ocultar automaticamente e Ocultar. Verifique os nomes exatos na tela.
- O alfinete ativa e desativa a ocultação automática. Um painel que se oculta automaticamente se recolhe para a borda da janela.
- O X fecha o painel.

Arraste um painel para outro lado da janela ou deixe-o flutuar. A biblioteca de encaixe suporta isso, e nada no OpenDevelop o desativa; isso não foi testado. Não há um comando que redefina um único painel.

No macOS e no Linux, você também pode arrastar um painel ou um documento para uma janela flutuante, mover essa janela pela sua única guia e encaixá-la novamente, inclusive em outra janela flutuante. Com Wayland no Linux, um programa não pode escolher onde ficam as suas janelas. Por isso, um painel flutuante reabre em um lugar escolhido pelo sistema; o tamanho, o encaixe e o ocultar automaticamente são mantidos.

Quando você fecha a última guia de um grupo ou de uma janela, o documento que você usou antes fica ativo, de modo que os comandos do menu **Janelas** continuam disponíveis.

## Layouts {#layouts}

Um layout é a disposição dos painéis, salva com um nome. Os layouts estão no menu **Janelas** do OpenDevelop 6.0:

| Item de menu | O que faz |
|---|---|
| **Salvar Layout da Janela...** | Salva a disposição atual com um nome que você digita. |
| **Aplicar Layout da Janela** | Um submenu. Ele lista **Disposição padrão**, **Layout do descompilador** e **Somente documentos**, e depois os layouts que você salvou. |
| **Gerenciar Layouts de Janela...** | Abre uma janela para os layouts salvos. |
| **Redefinir Layout da Janela** | Volta à disposição padrão. |

A partir da 6.0.1, para recuperar a sua própria disposição depois de **Somente documentos** ou de um layout salvo, escolha novamente o layout marcado. As alterações que você fez nos painéis nesse intervalo são perdidas.

A antiga lista da barra de ferramentas que dizia **Disposição padrão** e a entrada **&lt;Edit&gt;** com a janela **Edit layouts** não estão nesta versão.

Esses passos foram testados com uma versão de teste da 6.0.0 no macOS por meio da automação do IDE, que faz o que os itens de menu fazem, sem as janelas deles. Não abri **Salvar Layout da Janela...**, **Gerenciar Layouts de Janela...** nem o submenu **Aplicar Layout da Janela** com o mouse; os nomes no submenu vêm da lista de menus da automação:

- Com os painéis Projetos, Propriedades e Lista de Tarefas abertos, salvei o layout como `Mine`. Depois ocultei todos os painéis. A janela mostrava apenas as barras de ferramentas e a área do editor. Aplicar `Mine` trouxe os três painéis de volta para onde estavam.
- **Somente documentos** ocultou todos os painéis do mesmo modo.
- Renomear um layout e excluí-lo funcionou, e a lista salva acompanhou. Aplicar um nome que não existe informou uma falha e não mudou nada.
- **Redefinir Layout da Janela** colocou as guias Projetos, Testes de unidade e Ferramentas de volta à esquerda, o painel Propriedades à direita e manteve a Lista de Tarefas na parte inferior, como na Disposição padrão. O painel Lista de Tarefas aberto permaneceu aberto.

Mais da mesma versão:

- Um layout que salvei ainda estava listado depois que fechei o IDE e o iniciei novamente com a mesma pasta de configurações, e aplicá-lo informou êxito.
- Mudar para o **Layout do descompilador** colocou as guias Projetos, Caixa de Ferramentas e Testes de unidade à esquerda, o painel Pesquisar acima do editor, as guias Propriedades e Chat à direita e os painéis Analisar, Lista de Erros, Saída e Lista de Tarefas na parte inferior.
- Depurei um pequeno programa de console até um ponto de interrupção. Durante a sessão, o layout ativo se chamava Debug, e depois que parei a sessão voltou a ser Default.

O que não testei: abrir **Salvar Layout da Janela...** e **Gerenciar Layouts de Janela...** com o mouse. Quando executei esses comandos pela automação do IDE, nenhuma janela apareceu, portanto não pude ver como elas são. Os próprios menus são janelas pop-up em que minha ferramenta de teste não consegue clicar.

## Tela cheia {#full-screen}

**Exibir > Tela cheia** faz a janela cobrir toda a tela principal sem moldura. Escolha-o novamente para sair. Ele não tem atalho. Isso vem do código-fonte; a aparência no macOS não foi verificada.

## Onde os layouts são armazenados {#where-layouts-are-stored}

Os layouts salvos são arquivos na pasta `layouts/saved` da pasta de configurações. Um arquivo, `Index.xml`, os lista, e cada layout é um arquivo com um nome gerado, como `27bb7569974c484eadfeae97ace0019a.xml`. A disposição incorporada é `layouts/Default.xml`.

| Sistema | Pasta de configurações |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Examinei os arquivos apenas na pasta de configurações de uma execução de teste no macOS; as pastas do Windows e do Linux vêm do código-fonte. A opção de inicialização `-configdir:<folder>` move a pasta de configurações inteira.
