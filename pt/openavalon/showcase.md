---
title: Montra do OpenAvalon
description: Aplicações reais criadas com o OpenAvalon, a distribuição de código aberto do WPF e do Windows Forms, como um IDE e um designer de fluxos de trabalho.
---

# Montra do OpenAvalon

Estas aplicações utilizam o OpenAvalon. Ambas começaram como programas WPF para Windows, e ambas são de código aberto, pelo que pode ler como o fizeram.

| Aplicação | O que é | Antes | Com o OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | Um IDE para C# e .NET | SharpDevelop, para Windows | Windows, macOS e Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Um designer de fluxos de trabalho | .NET Framework 4.5.2, para Windows | .NET 10, para Linux, macOS e Windows |

## OpenDevelop {#opendevelop}

O [OpenDevelop](/pt/) é o IDE que dá continuidade ao SharpDevelop, desenvolvido pela LeXtudio. O SharpDevelop só funcionava em Windows. Com o OpenAvalon, o mesmo tipo de interface WPF funciona em Windows, macOS e Linux: ancoragem, editor de código, designers, depurador, terminal e muitas janelas de ferramentas.

![OpenDevelop com o seu designer de WPF](../../manual/images/designer.png)

É também o maior teste do OpenAvalon: [os seus próprios testes arrancam o IDE real e controlam-no](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Funcionalidades](../features/README.md) · [Código-fonte](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

O [Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer), de Andrei Oros, mostra como colocar um designer para o Windows Workflow Foundation na sua própria aplicação. O original de 2014 precisa do .NET Framework e do Windows. Em dezembro de 2026, o seu autor migrou-o para o .NET 10 e o OpenAvalon, com o [CoreWF](https://github.com/UiPath/CoreWF) como runtime de fluxos de trabalho.

![Rehosted Workflow Designer, parado num ponto de interrupção num fluxograma](/openavalon/showcase/rehosted-workflow-designer.png)

*Imagem: Andrei Oros, do repositório do projeto, [Licença MIT](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Mais do que antes:** a nova versão consegue depurar um fluxo de trabalho, com pontos de interrupção, execução passo a passo e uma pilha de chamadas. O original não conseguia.
- **O código aberto ajuda:** o designer de fluxos de trabalho da própria Microsoft nunca foi migrado. Este baseia-se no designer dos [suplementos do OpenDevelop](https://github.com/lextudio/opendevelop-addins).
- **Onde funciona:** Linux, macOS e Windows, como o autor diz na descrição do projeto.

[Código-fonte](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [O que mudou em relação à versão Windows](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Mostre a sua aplicação {#show-your-application}

Utiliza o OpenAvalon ou está a migrar um programa para ele? São bem-vindos pull requests que acrescentem mais aplicações a esta página, mesmo para trabalho ainda não terminado.

Edite [esta página](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) no [repositório da documentação](https://github.com/lextudio/opendevelop-docs) e diga:

- o que é a aplicação, com uma ligação para ela
- em que funcionava antes e em que sistemas a experimentou com o OpenAvalon
- o que ainda não funciona, se souber de alguma coisa

Pode acrescentar uma imagem que possamos mostrar, em `public/openavalon/showcase/`. O inglês é suficiente; nós traduzimos o texto para chinês.

Se preferir não fazer um pull request, [abra um issue](https://github.com/lextudio/openavalon/issues) com a mesma informação.

Para migrar um programa WPF seu, comece por [Migrar um programa WPF ou Windows Forms](../ui-framework/migrating.md).
