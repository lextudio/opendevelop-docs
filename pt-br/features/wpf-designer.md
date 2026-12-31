---
title: 'Designer do WPF para Windows, macOS e Linux'
description: Um designer visual de WPF gratuito e de código aberto que também é executado no macOS e no Linux. Arraste controles, defina propriedades e eventos e mantenha um XAML limpo.
---

# Designer do WPF para Windows, macOS e Linux

O OpenDevelop tem um designer visual para janelas WPF. A imagem e o XAML ficam lado a lado, e uma alteração no designer é uma alteração no arquivo XAML.

![Uma janela WPF no designer, com o painel Caixa de Ferramentas ao lado](../../manual/images/designer-tools.png)

## O que você pode fazer {#what-you-can-do}

- Arraste controles do painel **Caixa de Ferramentas** para a janela.
- Digite XAML e veja o design [acompanhar enquanto você digita](../manual/designers.md#live-design).
- Selecione um elemento na imagem ou na **Estrutura de Tópicos** e altere-o no painel **Propriedades**.
- Adicione um manipulador de eventos: o designer escreve o atributo no XAML e o método vazio no código. Isso funciona em C#, Visual Basic e F#.
- Veja uma alteração em um programa em execução com o XAML Hot Reload.

[Designers visuais](../manual/designers.md), no manual, tem os passos.

## Quais projetos funcionam onde {#which-projects-work-where}

| Seu projeto usa | Windows | macOS e Linux |
|---|---|---|
| Microsoft WPF | Desenhado pelo próprio Microsoft WPF | Não é desenhado: o Microsoft WPF é executado apenas no Windows |
| [OpenAvalon](../ui-framework/README.md) | Sim | Sim |

O OpenAvalon é um framework de código aberto que executa programas WPF nos três sistemas. Para muitos programas, a mudança é a primeira linha do arquivo de projeto, e os arquivos XAML e C# permanecem os mesmos. [Migrar um programa WPF](../ui-framework/migrating.md) mostra isso com um exemplo e lista o que exige mais trabalho.

![A mesma janela na exibição de design no macOS após a alteração](../../ui-framework/images/wpf-after.png)

## Perguntas {#questions}

### O designer é gratuito? {#is-the-designer-free}

Sim. O OpenDevelop tem a licença MIT, também para trabalho comercial.

### Posso projetar uma janela WPF em um Mac? {#can-i-design-a-wpf-window-on-a-mac}

Sim, se o projeto usar o OpenAvalon. [Seu primeiro programa OpenAvalon](../ui-framework/first-program.md) começa do zero.

A seguir: [instalar o OpenDevelop](../manual/installation.md).
