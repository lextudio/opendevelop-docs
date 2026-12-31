# Menus e barras de ferramentas

Você pode mostrar e ocultar as barras de ferramentas, criar as suas próprias e alterar o que há nos menus e nas barras de ferramentas. Isso é novo no OpenDevelop 6.0.1. É para a versão de desktop; as versões Web, Android e iPad não têm esse recurso.

## Abrir a janela Personalizar {#open}

Há três maneiras:

- Escolha **Ferramentas > Personalizar...**.
- Clique com o botão direito em uma barra de ferramentas ou na linha de menus e escolha **Personalizar...**.
- Clique na seta no fim de uma barra de ferramentas da janela principal, escolha **Adicionar ou remover botões** e depois **Personalizar...**.

Uma alteração é feita imediatamente, portanto não há **Cancelar**. Feche a janela com **Fechar**.

## Mostrar, ocultar e adicionar barras de ferramentas {#toolbars}

A guia **Barras de Ferramentas** lista as barras de ferramentas. A caixa de seleção de uma barra de ferramentas a mostra ou oculta.

- **Nova...** cria uma barra de ferramentas própria.
- **Renomear...** e **Excluir** são para as suas próprias barras de ferramentas.
- **Redefinir** restaura uma barra de ferramentas do IDE que você alterou. Ele pergunta antes.

As barras de ferramentas nos painéis não estão nesta lista, e você não pode alterá-las.

## Alterar menus e barras de ferramentas {#commands}

Na guia **Comandos**, escolha o que alterar: **Barra de menus** com a barra de menus ou um de seus submenus, ou **Barra de ferramentas** com uma barra de ferramentas. A lista mostra o que há nela.

| Botão | O que faz |
|---|---|
| **Adicionar comando...** | Coloca um comando antes da entrada selecionada. Escolha-o em uma categoria ou pesquise-o. |
| **Excluir** | Retira a entrada selecionada. |
| **Mover para cima**, **Mover para baixo** | Move a entrada selecionada. |
| **Iniciar um grupo** | Coloca uma linha separadora antes da entrada selecionada, ou a remove. |
| **Redefinir tudo** | Restaura todos os menus e barras de ferramentas e exclui as suas próprias barras de ferramentas. Ele pergunta antes. |

A tecla Delete também retira a entrada selecionada, e Alt com a tecla de seta para cima ou para baixo a move.

Você pode adicionar os comandos do menu principal, das barras de ferramentas da janela principal e das janelas de ferramentas. Os comandos dos menus de contexto não são oferecidos.

Um comando que você retira de um menu ou de uma barra de ferramentas mantém o atalho de teclado. Para alterar atalhos, escolha **Teclado...**, que abre **Ferramentas > Opções > Teclado**. Consulte [Atalhos de teclado](shortcuts.md).

## Botões de uma barra de ferramentas {#add-or-remove-buttons}

Para alterar rapidamente uma barra de ferramentas, clique na seta no fim dela e escolha **Adicionar ou remover botões**. Uma marca de seleção mostra o que está na barra de ferramentas. A lista permanece aberta, então você pode alterar vários botões.

## Mover uma barra de ferramentas {#move}

Arraste uma barra de ferramentas pela alça na extremidade esquerda. Você pode colocá-la em qualquer lugar de uma linha, também em primeiro, ou em uma linha própria.

## Se tudo estiver oculto {#get-back}

Clique com o botão direito na linha da barra de menus e escolha **Personalizar...**. Isso funciona mesmo quando todas as barras de ferramentas estão ocultas e todos os menus estão vazios.

## Onde as alterações são guardadas {#where}

As suas alterações ficam no arquivo `CommandBars.xml` na [pasta de configurações](windows.md#where-layouts-are-stored). Ele contém apenas o que difere do IDE como ele é, para que uma versão posterior possa adicionar os próprios comandos.
