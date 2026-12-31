# Indicadores

Um indicador marca uma linha à qual você quer voltar. O painel **Indicadores** lista todos eles, e os botões dele saltam de um para o próximo.

Esses passos foram testados no macOS no OpenDevelop 5.9.8 com o exemplo TipCalculator de [Seu primeiro programa OpenAvalon](../ui-framework/first-program.md). Onde o texto diz 6.0, testei novamente em uma versão de teste da 6.0.0.

## Definir um indicador {#set-a-bookmark}

Coloque o cursor em uma linha e pressione Ctrl+K, Ctrl+K, ou escolha **Pesquisar > Alternar indicador**. Um ícone de indicador aparece na margem à esquerda do número da linha. Pressione as duas teclas de novo na mesma linha para removê-lo.

![Dois indicadores em Tip.cs e o painel Indicadores](../../manual/images/bookmarks.png)

No teste, indicadores foram definidos nas linhas 10 e 21 de `Tip.cs` com Ctrl+M, a tecla da 6.0.0. O ícone apareceu na linha 10, e o painel **Indicadores** listou `Tip.cs @line 10` e `Tip.cs @line 21`.

## O painel Indicadores {#the-bookmarks-pad}

O painel é aberto pelo item **Ferramentas** do menu Janelas. A barra de ferramentas dele tem cinco botões, da esquerda para a direita:

| Botão | O que faz |
|---|---|
| Marcar/desmarcar esta linha | O mesmo que Ctrl+K, Ctrl+K. |
| Ir para o indicador anterior | Move o cursor para o indicador anterior. |
| Ir para o próximo indicador | Move o cursor para o próximo indicador. |
| Excluir indicador | Remove o indicador selecionado. |
| Excluir todos os indicadores em todos os buffers | Remove todos os indicadores, em todos os arquivos abertos. |

Com o cursor na linha 1, **Ir para o próximo indicador** o moveu para a linha 10 e depois para a linha 21, e **Ir para o indicador anterior** o levou de volta à linha 10. A barra de status mostrava a linha. **Excluir indicador** removeu o indicador selecionado e manteve o outro. **Excluir todos os indicadores em todos os buffers** esvaziou a lista. A tecla, em uma linha que já tem um indicador, o removeu.

Quando adicionei três linhas no topo do arquivo na 6.0, o ícone na margem desceu junto com a linha. O painel **Indicadores** acompanhou: os indicadores que estavam nas linhas 12 e 21 foram listados como `@line 15` e `@line 24` depois da edição. Na 5.9.8, o painel mantinha os números de linha antigos. No teste, o painel listou a linha posterior primeiro, `@line 21` antes de `@line 12`, e `@line 24` antes de `@line 15`. Clicar duas vezes em uma entrada no painel não foi testado depois de uma edição dessas.

O menu **Pesquisar** tem os mesmos comandos: **Alternar indicador**, **Indicador anterior**, **Próximo indicador** e **Limpar todos os indicadores**. Com o esquema de teclado padrão da 6.0.1, o indicador anterior é Ctrl+K, Ctrl+P e o próximo é Ctrl+K, Ctrl+N. Não testei essas duas teclas.
