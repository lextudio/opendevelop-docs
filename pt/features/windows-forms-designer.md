---
title: 'Designer de Windows Forms para Windows, macOS e Linux'
description: Um designer visual de Windows Forms gratuito e de código aberto que também funciona em macOS e Linux. Arraste controlos para um formulário e mantenha o código no ficheiro Designer.cs.
---

# Designer de Windows Forms para Windows, macOS e Linux

O OpenDevelop tem um designer visual para Windows Forms. Lê e escreve o ficheiro `.Designer.cs` do formulário, pelo que não há um formato próprio.

![Um formulário no designer com um novo botão selecionado e as respetivas propriedades](../../manual/images/designer-properties.png)

## O que pode fazer {#what-you-can-do}

- Arraste controlos do painel **Caixa de ferramentas** para um formulário.
- Altere-os no painel **Propriedades**; cada alteração torna-se uma linha de código em `InitializeComponent`.
- Adicione processadores de eventos a partir da lista de eventos.
- Defina o tipo de letra, o seu tamanho e os seus estilos num só sítio.
- Escolha uma imagem dos recursos do projeto. O formulário mostra-a sem compilar.
- Mova e cole controlos entre contentores e formulários.
- Defina o texto que um `ToolTip` ou um `ErrorProvider` atribui a um controlo.

[Designers visuais](../manual/designers.md#windows-forms), no manual, apresenta os passos e diz o que foi experimentado em cada sistema.

## Em macOS e Linux {#on-macos-and-linux}

O Windows Forms da Microsoft só funciona em Windows. Em macOS e Linux, o designer precisa de um projeto que utilize o OpenAvalon, uma framework de código aberto que executa o Windows Forms nesses sistemas. Para muitos programas, é uma linha no ficheiro de projeto. Consulte [Migrar um programa Windows Forms](../ui-framework/migrating.md#windows-forms), que também indica o que exige mais trabalho.

![O formulário do programa de exemplo na vista de design em macOS](../../ui-framework/images/winforms-after.png)

## Convém saber {#good-to-know}

Uma alteração toca apenas nas suas próprias instruções, pela ordem que o Visual Studio escreve. Faça commit do seu trabalho antes de experimentar num formulário existente.

A seguir: [instale o OpenDevelop](../manual/installation.md).
