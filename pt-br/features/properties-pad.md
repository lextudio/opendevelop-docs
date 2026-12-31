---
title: 'Editores de propriedades para WPF e Windows Forms no Windows, no macOS e no Linux'
description: Defina fontes, cores, gradientes, tamanhos e margens no IDE gratuito OpenDevelop sem digitar valores à mão, para janelas WPF e formulários Windows Forms.
---

# Editores de propriedades para WPF e Windows Forms

O painel **Propriedades** do OpenDevelop mostra o que você pode alterar no elemento que selecionou em um design. A partir da 6.0.0, fontes, cores e layout têm editores próprios ali. Eles têm a mesma aparência para uma janela WPF e para um formulário Windows Forms.

## O que você pode fazer {#what-you-can-do}

- **Fonte:** escolha a família, o tamanho e os estilos [em um só lugar](../manual/designers.md#font-area).
- **Cor:** escolha uma cor, ou digite os números dela, [abaixo da propriedade](../manual/designers.md#brush-area). O design a mostra imediatamente.
- **Gradiente:** dê a um elemento WPF um pincel com várias cores e mova-as em uma barra.
- **Tamanho e posição:** digite os dois números [em uma só linha](../manual/designers.md#layout-area). O WPF tem botões para o alinhamento em vez de uma posição.
- **Margem e preenchimento:** use uma caixa para cada lado, ou digite `8,4` em uma única caixa para definir os quatro.
- **Eventos:** digite o nome de um manipulador ao lado de um evento, e o designer [escreve o método](../manual/designers.md#event-names).

Um **Desfazer** reverte uma alteração.

## O que acontece com o seu código {#what-becomes-of-your-code}

O painel não tem um formato próprio. Uma alteração em uma janela WPF é um atributo ou um elemento no XAML. Uma alteração em um formulário é uma linha em `InitializeComponent`, como esta para uma cor com nome:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Bom saber {#good-to-know}

- O Windows Forms não tem gradientes nem imagens neste editor, porque as cores dele são cores simples.
- Para o WPF e o Windows Forms da Microsoft, a exibição de design funciona apenas no Windows. No macOS e no Linux, o projeto precisa do [OpenAvalon](../ui-framework/migrating.md).
- Testei esses editores no macOS com Apple silicon, com uma versão de teste da 6.0.0. O manual diz [o que foi testado e o que não foi](../manual/designers.md#brush-area).

Consulte também o [designer do WPF](wpf-designer.md) e o [designer do Windows Forms](windows-forms-designer.md). A seguir: [instalar o OpenDevelop](../manual/installation.md).
