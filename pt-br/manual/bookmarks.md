# Indicadores

Um indicador marca uma linha à qual você quer voltar. O painel **Indicadores** lista todos eles, e os botões dele saltam de um para o próximo.

Esses passos foram testados no macOS no OpenDevelop 5.9.8 com o exemplo TipCalculator de [Seu primeiro programa OpenAvalon](../ui-framework/first-program.md). Onde o texto diz 6.0, testei novamente em uma versão de teste da 6.0.0.

## Definir um indicador {#set-a-bookmark}

Coloque o cursor em uma linha e pressione Ctrl+M, ou escolha **Pesquisar > Alternar indicador**. Um ícone de indicador aparece na margem à esquerda do número da linha. Pressione Ctrl+M de novo na mesma linha para removê-lo.

![Dois indicadores em Tip.cs e o painel Indicadores](../../manual/images/bookmarks.png)

No teste, indicadores foram definidos nas linhas 10 e 21 de `Tip.cs` com Ctrl+M. O ícone apareceu na linha 10, e o painel **Indicadores** listou `Tip.cs @line 10` e `Tip.cs @line 21`.

## O painel Indicadores {#the-bookmarks-pad}

O painel é aberto pelo item **Ferramentas** do menu Janelas. A barra de ferramentas dele tem cinco botões, da esquerda para a direita:

| Botão | O que faz |
|---|---|
| Marcar/desmarcar esta linha | O mesmo que Ctrl+M. |
| Ir para o indicador anterior | Move o cursor para o indicador anterior. |
| Ir para o próximo indicador | Move o cursor para o próximo indicador. |
| Excluir indicador | Remove o indicador selecionado. |
| Excluir todos os indicadores em todos os buffers | Remove todos os indicadores, em todos os arquivos abertos. |

Com o cursor na linha 1, **Ir para o próximo indicador** o moveu para a linha 10 e depois para a linha 21, e **Ir para o indicador anterior** o levou de volta à linha 10. A barra de status mostrava a linha. **Excluir indicador** removeu o indicador selecionado e manteve o outro. **Excluir todos os indicadores em todos os buffers** esvaziou a lista. Ctrl+M em uma linha que já tem um indicador o removeu.

Quando adicionei três linhas no topo do arquivo na 6.0, o ícone na margem desceu junto com a linha. O painel **Indicadores** acompanhou: os indicadores que estavam nas linhas 12 e 21 foram listados como `@line 15` e `@line 24` depois da edição. Na 5.9.8, o painel mantinha os números de linha antigos. No teste, o painel listou a linha posterior primeiro, `@line 21` antes de `@line 12`, e `@line 24` antes de `@line 15`. Clicar duas vezes em uma entrada no painel não foi testado depois de uma edição dessas.

O menu **Pesquisar** tem os mesmos comandos: **Alternar indicador**, **Indicador anterior**, **Próximo indicador** e **Limpar todos os indicadores**. O menu mostra Ctrl+vírgula e Ctrl+ponto para o indicador anterior e o próximo. Na 6.0, enviei Ctrl+ponto duas vezes e Ctrl+vírgula uma vez como teclas de uma ferramenta de teste, com o cursor em uma linha que tinha um indicador e outro indicador abaixo dela. O cursor não se moveu para o outro indicador; os caracteres `.` e `,` foram digitados no arquivo. Não sei dizer se as teclas funcionam em um teclado de verdade, porque a ferramenta de teste pode não enviá-las da mesma forma que um teclado.
