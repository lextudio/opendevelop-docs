---
title: 'Designer do Windows Forms para Windows, macOS e Linux'
description: Um designer visual de Windows Forms gratuito e de código aberto que também é executado no macOS e no Linux. Arraste controles para um formulário e mantenha o código no arquivo Designer.cs.
---

# Designer do Windows Forms para Windows, macOS e Linux

O OpenDevelop tem um designer visual para Windows Forms. Ele lê e grava o arquivo `.Designer.cs` do formulário, portanto não há um formato próprio.

![Um formulário no designer com um novo botão selecionado e suas propriedades](../../manual/images/designer-properties.png)

## O que você pode fazer {#what-you-can-do}

- Arraste controles do painel **Caixa de Ferramentas** para um formulário.
- Altere-os no painel **Propriedades**; cada alteração se torna uma linha de código em `InitializeComponent`.
- Adicione manipuladores de eventos a partir da lista de eventos.
- Defina a fonte, o tamanho e os estilos dela em um só lugar.
- Escolha uma imagem entre os recursos do projeto. O formulário a mostra sem precisar compilar.
- Mova e cole controles entre contêineres e formulários.
- Defina o texto que um `ToolTip` ou um `ErrorProvider` fornece a um controle.

[Designers visuais](../manual/designers.md#windows-forms), no manual, tem os passos e diz o que foi testado em qual sistema.

## No macOS e no Linux {#on-macos-and-linux}

O Windows Forms da Microsoft é executado apenas no Windows. No macOS e no Linux, o designer precisa de um projeto que use o OpenAvalon, um framework de código aberto que executa o Windows Forms nesses sistemas. Para muitos programas, isso é uma linha no arquivo de projeto. Consulte [Migrar um programa Windows Forms](../ui-framework/migrating.md#windows-forms), que também lista o que exige mais trabalho.

![O formulário do programa de exemplo na exibição de design no macOS](../../ui-framework/images/winforms-after.png)

## Bom saber {#good-to-know}

Uma alteração afeta apenas as próprias instruções, na ordem que o Visual Studio escreve. Faça o commit do seu trabalho antes de experimentar em um formulário existente.

A seguir: [instalar o OpenDevelop](../manual/installation.md).
