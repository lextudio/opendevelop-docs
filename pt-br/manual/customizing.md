# Menus e barras de ferramentas

Você pode mostrar e ocultar as barras de ferramentas, criar as suas próprias e alterar o que há nos menus, nas barras de ferramentas e nos menus de contexto. Isso é novo no OpenDevelop 6.0.1. É para a versão de desktop; as versões Web, Android e iPad não têm esse recurso.

## Abrir a janela Personalizar {#open}

Há três maneiras:

- Escolha **Ferramentas > Personalizar...**.
- Clique com o botão direito em uma barra de ferramentas ou na linha de menus e escolha **Personalizar...**.
- Clique na seta no fim de uma barra de ferramentas da janela principal, escolha **Adicionar ou remover botões** e depois **Personalizar...**.

Com o teclado, pressione Alt para ir até a barra de menus e depois Shift+F10 ou a tecla de menu de contexto. Isso abre a lista das barras de ferramentas.

Uma alteração é feita imediatamente, portanto não há **Cancelar**. Feche a janela com **Fechar**.

## Mostrar, ocultar e adicionar barras de ferramentas {#toolbars}

A guia **Barras de Ferramentas** lista as barras de ferramentas. A caixa de seleção de uma barra de ferramentas a mostra ou oculta.

- **Nova...** cria uma barra de ferramentas própria.
- **Renomear...** e **Excluir** são para as suas próprias barras de ferramentas.
- **Redefinir** restaura uma barra de ferramentas do IDE que você alterou. Ele pergunta antes.

As barras de ferramentas nos painéis não estão nesta lista, e você não pode alterá-las.

## Alterar menus e barras de ferramentas {#commands}

Na guia **Comandos**, escolha o que alterar: **Barra de menus** com a barra de menus ou um de seus submenus, **Barra de ferramentas** com uma barra de ferramentas, ou **Menu de contexto** com um menu de contexto. A lista mostra o que há nele.

| Botão | O que faz |
|---|---|
| **Adicionar comando...** | Coloca um comando antes da entrada selecionada. Escolha-o em uma categoria ou pesquise-o. |
| **Excluir** | Retira a entrada selecionada. |
| **Mover para cima**, **Mover para baixo** | Move a entrada selecionada. |
| **Iniciar um grupo** | Coloca uma linha separadora antes da entrada selecionada, ou a remove. |
| **Modificar Seleção** | Altera o nome ou a aparência da entrada selecionada. Veja [abaixo](#modify). |
| **Redefinir tudo** | Restaura todos os menus e barras de ferramentas e exclui as suas próprias barras de ferramentas. Ele pergunta antes. |

A tecla Delete também retira a entrada selecionada, e Alt com a tecla de seta para cima ou para baixo a move.

Você pode adicionar os comandos do menu principal, das barras de ferramentas da janela principal e das janelas de ferramentas. Um comando que existe apenas em um menu de contexto só pode ser adicionado a esse menu.

Um submenu ou uma lista que você retira só volta com **Redefinir tudo**.

Um comando que você retira de um menu ou de uma barra de ferramentas mantém o atalho de teclado. Para alterar atalhos, escolha **Teclado...**, que abre **Ferramentas > Opções > Teclado**. Consulte [Atalhos de teclado](shortcuts.md).

### Menus de contexto {#context-menus}

A lista de menus de contexto tem os do editor de texto, os das guias dos documentos, os dos tipos de entradas no painel **Projetos**, os do painel **Saída**, da **Lista de Erros** e de outros painéis, com seus submenus. Você pode adicionar, remover, mover e agrupar entradas como na barra de menus. Os menus de contexto do painel **Threads**, das dicas de ferramentas do depurador e do designer do Windows Forms não estão na lista.

Outra janela do IDE que esteja aberta mostra uma alteração após uma reinicialização, ou depois que você alterar algo nela em seguida.

### Nomes e aparência {#modify}

Selecione uma entrada e pressione **Modificar Seleção**:

- **Nome...** dá outro nome à entrada. Um `&` no nome marca a letra que é a sua tecla de acesso.
- **Estilo Padrão**, **Somente Texto (Sempre)**, **Somente Texto (em Menus)** e **Imagem e Texto** escolhem o que é mostrado. Um menu tem apenas um nome.
- **Redefinir** restaura o nome e a aparência.

Você não pode alterar a imagem de uma entrada.

## Botões de uma barra de ferramentas {#add-or-remove-buttons}

Para alterar rapidamente uma barra de ferramentas, clique na seta no fim dela e escolha **Adicionar ou remover botões**. Uma marca de seleção mostra o que está na barra de ferramentas. A lista permanece aberta, então você pode alterar vários botões.

## Mover uma barra de ferramentas {#move}

Arraste uma barra de ferramentas pela alça na extremidade esquerda. Você pode colocá-la em qualquer lugar de uma linha, também em primeiro, ou em uma linha própria.

## Se tudo estiver oculto {#get-back}

Clique com o botão direito na linha da barra de menus e escolha **Personalizar...**. Isso funciona mesmo quando todas as barras de ferramentas estão ocultas e todos os menus estão vazios.

## Onde as alterações são guardadas {#where}

As suas alterações ficam no arquivo `CommandBars.xml` na [pasta de configurações](windows.md#where-layouts-are-stored). Ele contém apenas o que difere do IDE como ele é, para que uma versão posterior possa adicionar os próprios comandos.
