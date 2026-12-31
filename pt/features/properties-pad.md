---
title: 'Editores de propriedades para WPF e Windows Forms em Windows, macOS e Linux'
description: Defina tipos de letra, cores, gradientes, tamanhos e margens no IDE gratuito OpenDevelop sem escrever valores à mão, para janelas WPF e formulários Windows Forms.
---

# Editores de propriedades para WPF e Windows Forms

O painel **Propriedades** do OpenDevelop mostra o que pode alterar no elemento que selecionou num design. A partir da 6.0.0, os tipos de letra, as cores e o esquema têm aí editores próprios. Têm o mesmo aspeto para uma janela WPF e para um formulário Windows Forms.

## O que pode fazer {#what-you-can-do}

- **Tipo de letra:** escolha a família, o tamanho e os estilos [num só sítio](../manual/designers.md#font-area).
- **Cor:** escolha uma cor, ou escreva os seus números, [por baixo da propriedade](../manual/designers.md#brush-area). O design mostra-a de imediato.
- **Gradiente:** atribua a um elemento WPF um pincel com várias cores e mova-as numa barra.
- **Tamanho e posição:** escreva os dois números [numa só linha](../manual/designers.md#layout-area). No WPF há botões para o alinhamento em vez de uma posição.
- **Margem e preenchimento:** utilize uma caixa para cada lado, ou escreva `8,4` numa caixa para definir os quatro.
- **Eventos:** escreva o nome de um processador junto a um evento e o designer [escreve o método](../manual/designers.md#event-names).

Um **Desfazer** anula uma alteração.

## O que acontece ao seu código {#what-becomes-of-your-code}

O painel não tem um formato próprio. Uma alteração numa janela WPF é um atributo ou um elemento no XAML. Uma alteração num formulário é uma linha em `InitializeComponent`, como esta para uma cor com nome:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Convém saber {#good-to-know}

- O Windows Forms não tem gradientes nem imagens neste editor, porque as suas cores são cores simples.
- Para o WPF e o Windows Forms da Microsoft, a vista de design só funciona em Windows. Em macOS e Linux, o projeto precisa do [OpenAvalon](../ui-framework/migrating.md).
- Experimentei estes editores em macOS com Apple silicon, com uma versão de teste da 6.0.0. O manual diz [o que foi experimentado e o que não foi](../manual/designers.md#brush-area).

Consulte também o [designer de WPF](wpf-designer.md) e o [designer de Windows Forms](windows-forms-designer.md). A seguir: [instale o OpenDevelop](../manual/installation.md).
