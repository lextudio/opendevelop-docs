---
title: 'Designer de WPF para Windows, macOS e Linux'
description: Um designer visual de WPF gratuito e de código aberto que também funciona em macOS e Linux. Arraste controlos, defina propriedades e eventos, e mantenha o XAML limpo.
---

# Designer de WPF para Windows, macOS e Linux

O OpenDevelop tem um designer visual para janelas WPF. A imagem e o XAML estão lado a lado, e uma alteração no designer é uma alteração no ficheiro XAML.

![Uma janela WPF no designer, com o painel Caixa de ferramentas ao lado](../../manual/images/designer-tools.png)

## O que pode fazer {#what-you-can-do}

- Arraste controlos do painel **Caixa de ferramentas** para a janela.
- Escreva XAML e veja o design [a acompanhar enquanto escreve](../manual/designers.md#live-design).
- Selecione um elemento na imagem ou na **Estrutura** e altere-o no painel **Propriedades**.
- Adicione um processador de eventos: o designer escreve o atributo no XAML e o método vazio no código. Isto funciona em C#, Visual Basic e F#.
- Veja uma alteração num programa em execução com o XAML Hot Reload.

[Designers visuais](../manual/designers.md), no manual, apresenta os passos.

## Que projetos funcionam onde {#which-projects-work-where}

| O seu projeto utiliza | Windows | macOS e Linux |
|---|---|---|
| Microsoft WPF | Desenhado pelo próprio Microsoft WPF | Não desenhado: o Microsoft WPF só funciona em Windows |
| [OpenAvalon](../ui-framework/README.md) | Sim | Sim |

O OpenAvalon é uma framework de código aberto que executa programas WPF nos três sistemas. Para muitos programas, a alteração é a primeira linha do ficheiro de projeto, e os ficheiros XAML e C# mantêm-se iguais. [Migrar um programa WPF](../ui-framework/migrating.md) mostra-o com um exemplo e indica o que exige mais trabalho.

![A mesma janela na vista de design em macOS após a alteração](../../ui-framework/images/wpf-after.png)

## Perguntas {#questions}

### O designer é gratuito? {#is-the-designer-free}

Sim. O OpenDevelop tem a licença MIT, também para trabalho comercial.

### Posso desenhar uma janela WPF num Mac? {#can-i-design-a-wpf-window-on-a-mac}

Sim, se o projeto utilizar o OpenAvalon. [O seu primeiro programa OpenAvalon](../ui-framework/first-program.md) começa do zero.

A seguir: [instale o OpenDevelop](../manual/installation.md).
