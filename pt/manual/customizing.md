# Menus e barras de ferramentas

Pode mostrar e ocultar as barras de ferramentas, criar as suas e alterar o que está nos menus, nas barras de ferramentas e nos menus de contexto. Isto é novo no OpenDevelop 6.0.1. Destina-se à versão de ambiente de trabalho; as versões Web, Android e iPad não o têm.

## Abrir a janela Personalizar {#open}

Há três formas:

- Escolha **Ferramentas > Personalizar**.
- Clique com o botão direito numa barra de ferramentas ou na linha do menu e escolha **Personalizar**.
- Clique na seta no fim de uma barra de ferramentas da janela principal, escolha **Adicionar ou remover botões** e depois **Personalizar**.

Com o teclado, prima Alt para ir para a barra de menus e depois Shift+F10 ou a tecla de menu de contexto. Isto abre a lista das barras de ferramentas.

Uma alteração é feita de imediato, pelo que não há **Cancelar**. Feche a janela com **Fechar**.

## Mostrar, ocultar e adicionar barras de ferramentas {#toolbars}

O separador **Barras de ferramentas** apresenta as barras de ferramentas. A caixa de verificação de uma barra mostra-a ou oculta-a.

- **Nova** cria uma barra de ferramentas sua.
- **Renomear** e **Eliminar** destinam-se às suas próprias barras de ferramentas.
- **Repor** restaura uma barra de ferramentas do IDE que alterou. Pergunta primeiro.

As barras de ferramentas dos painéis não estão nesta lista e não as pode alterar.

## Alterar menus e barras de ferramentas {#commands}

No separador **Comandos**, escolha o que alterar: **Barra de menus**, com a barra de menus ou um dos respetivos submenus, **Barra de ferramentas**, com uma barra de ferramentas, ou **Menu de contexto**, com um menu de contexto. A lista mostra o que contém.

| Botão | O que faz |
|---|---|
| **Adicionar comando** | Coloca um comando antes da entrada selecionada. Escolha-o numa categoria ou pesquise-o. |
| **Eliminar** | Retira a entrada selecionada. |
| **Subir**, **Descer** | Move a entrada selecionada. |
| **Iniciar um grupo** | Coloca uma linha separadora antes da entrada selecionada, ou retira-a. |
| **Modificar seleção** | Altera o nome ou o aspeto da entrada selecionada. Consulte [abaixo](#modify). |
| **Repor tudo** | Restaura todos os menus e barras de ferramentas e elimina as suas próprias barras. Pergunta primeiro. |

A tecla Delete também retira a entrada selecionada, e Alt com a tecla de seta para cima ou para baixo move-a.

Pode adicionar os comandos do menu principal, das barras de ferramentas da janela principal e das janelas de ferramentas. Um comando que existe apenas num menu de contexto só pode ser adicionado a esse menu.

Um submenu ou uma lista que retire só volta com **Repor tudo**.

Um comando que retire de um menu ou barra de ferramentas mantém o seu atalho de teclado. Para alterar atalhos, escolha **Teclado**, que abre **Ferramentas > Opções > Teclado**. Consulte [Atalhos de teclado](shortcuts.md).

### Menus de contexto {#context-menus}

A lista de menus de contexto inclui os do editor de texto, os dos separadores dos documentos, os dos tipos de entradas no painel **Projetos**, os do painel **Saída**, da **Lista de erros** e de outros painéis, com os respetivos submenus. Pode adicionar, remover, mover e agrupar entradas como na barra de menus. Os menus de contexto do painel **Threads**, das descrições do depurador e do estruturador do Windows Forms não estão na lista.

Outra janela do IDE que esteja aberta mostra uma alteração após um reinício, ou depois de alterar em seguida algo nela.

### Nomes e aspeto {#modify}

Selecione uma entrada e prima **Modificar seleção**:

- **Nome...** dá outro nome à entrada. Um `&` no nome marca a letra que é a respetiva tecla de acesso.
- **Estilo predefinido**, **Só texto (sempre)**, **Só texto (em menus)** e **Imagem e texto** escolhem o que é mostrado. Um menu tem apenas um nome.
- **Repor** restaura o nome e o aspeto.

Não pode alterar a imagem de uma entrada.

## Botões de uma barra de ferramentas {#add-or-remove-buttons}

Para alterar rapidamente uma barra de ferramentas, clique na seta no seu fim e escolha **Adicionar ou remover botões**. Uma marca de verificação mostra o que está na barra. A lista permanece aberta, pelo que pode alterar vários botões.

## Mover uma barra de ferramentas {#move}

Arraste uma barra de ferramentas pela pega na extremidade esquerda. Pode colocá-la em qualquer posição de uma linha, também em primeiro lugar, ou numa linha própria.

## Se estiver tudo oculto {#get-back}

Clique com o botão direito na linha da barra de menus e escolha **Personalizar**. Isto funciona também quando todas as barras de ferramentas estão ocultas e todos os menus estão vazios.

## Onde são guardadas as alterações {#where}

As suas alterações estão no ficheiro `CommandBars.xml` na [pasta de definições](windows.md#where-layouts-are-stored). Contém apenas o que difere do IDE tal como é, pelo que uma versão posterior pode adicionar os seus próprios comandos.
