# Marcadores

Um marcador assinala uma linha à qual quer regressar. O painel **Marcadores** apresenta todos, e os respetivos botões saltam de um para o seguinte.

Estes passos foram experimentados em macOS no OpenDevelop 5.9.8 com o exemplo TipCalculator de [O seu primeiro programa OpenAvalon](../ui-framework/first-program.md). Onde o texto diz 6.0, experimentei novamente numa versão de teste da 6.0.0.

## Definir um marcador {#set-a-bookmark}

Coloque o cursor numa linha e prima Ctrl+M, ou escolha **Procurar > Alternar marcador**. Aparece um ícone de marcador na margem à esquerda do número da linha. Prima Ctrl+M novamente na mesma linha para o remover.

![Dois marcadores em Tip.cs e o painel Marcadores](../../manual/images/bookmarks.png)

No teste, foram definidos marcadores nas linhas 10 e 21 de `Tip.cs` com Ctrl+M. O ícone apareceu na linha 10 e o painel **Marcadores** apresentou `Tip.cs @line 10` e `Tip.cs @line 21`.

## O painel Marcadores {#the-bookmarks-pad}

O painel abre-se a partir do item **Ferramentas** do menu Janela. A respetiva barra de ferramentas tem cinco botões, da esquerda para a direita:

| Botão | O que faz |
|---|---|
| Definir/remover um marcador na linha atual | O mesmo que Ctrl+M. |
| Ir para o marcador anterior | Move o cursor para o marcador anterior. |
| Ir para o marcador seguinte | Move o cursor para o marcador seguinte. |
| Eliminar marcador | Remove o marcador selecionado. |
| Eliminar todos os marcadores em todos os buffers | Remove todos os marcadores, em todos os ficheiros abertos. |

Com o cursor na linha 1, **Ir para o marcador seguinte** moveu-o para a linha 10 e depois para a linha 21, e **Ir para o marcador anterior** voltou a movê-lo para a linha 10. A barra de estado mostrava a linha. **Eliminar marcador** removeu o marcador selecionado e manteve o outro. **Eliminar todos os marcadores em todos os buffers** esvaziou a lista. Ctrl+M numa linha que já tem um marcador removeu-o.

Quando adicionei três linhas no topo do ficheiro na 6.0, o ícone na margem desceu com a sua linha. O painel **Marcadores** acompanhou: os marcadores que estavam nas linhas 12 e 21 foram apresentados como `@line 15` e `@line 24` após a edição. Na 5.9.8, o painel mantinha os números de linha antigos. No teste, o painel apresentou a linha posterior primeiro, `@line 21` antes de `@line 12`, e `@line 24` antes de `@line 15`. Fazer duplo clique numa entrada do painel não foi experimentado após uma edição destas.

O menu **Procurar** tem os mesmos comandos: **Alternar marcador**, **Marcador anterior**, **Marcador seguinte** e **Limpar todos os marcadores**. O menu mostra Ctrl+vírgula e Ctrl+ponto para o marcador anterior e o seguinte. Na 6.0, enviei Ctrl+ponto duas vezes e Ctrl+vírgula uma vez como premições de teclas a partir de uma ferramenta de teste, com o cursor numa linha que tinha um marcador e outro marcador mais abaixo. O cursor não se moveu para o outro marcador; os carateres `.` e `,` foram escritos no ficheiro. Não sei dizer se as teclas funcionam num teclado real, porque a ferramenta de teste pode não as enviar como um teclado o faz.
