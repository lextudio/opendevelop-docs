---
title: Vitrine do OpenAvalon
description: Aplicativos reais criados com o OpenAvalon, a distribuição de código aberto do WPF e do Windows Forms, como um IDE e um designer de fluxos de trabalho.
---

# Vitrine do OpenAvalon

Estes aplicativos usam o OpenAvalon. Ambos começaram como programas WPF para Windows, e ambos são de código aberto, portanto você pode ler como fizeram.

| Aplicativo | O que é | Antes | Com o OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | Um IDE para C# e .NET | SharpDevelop, para Windows | Windows, macOS e Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Um designer de fluxos de trabalho | .NET Framework 4.5.2, para Windows | .NET 10, para Linux, macOS e Windows |

## OpenDevelop {#opendevelop}

O [OpenDevelop](/pt-br/) é o IDE que continua o SharpDevelop, desenvolvido pela LeXtudio. O SharpDevelop era executado apenas no Windows. Com o OpenAvalon, o mesmo tipo de interface WPF é executado no Windows, no macOS e no Linux: encaixe de janelas, editor de código, designers, depurador, terminal e muitas janelas de ferramentas.

![OpenDevelop com o designer do WPF](../../manual/images/designer.png)

Ele também é o maior teste do OpenAvalon: [os próprios testes dele iniciam o IDE real e o controlam](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Recursos](../features/README.md) · [Código-fonte](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

O [Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer), de Andrei Oros, mostra como colocar um designer do Windows Workflow Foundation no seu próprio aplicativo. O original de 2014 precisa do .NET Framework e do Windows. Em dezembro de 2026, o autor o migrou para o .NET 10 e o OpenAvalon, com o [CoreWF](https://github.com/UiPath/CoreWF) como runtime de fluxo de trabalho.

![Rehosted Workflow Designer, parado em um ponto de interrupção em um fluxograma](/openavalon/showcase/rehosted-workflow-designer.png)

*Imagem: Andrei Oros, do repositório do projeto, [Licença MIT](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Mais do que antes:** a nova versão consegue depurar um fluxo de trabalho, com pontos de interrupção, execução passo a passo e uma pilha de chamadas. A original não conseguia.
- **O código aberto ajuda:** o designer de fluxos de trabalho da própria Microsoft nunca foi portado. Este é baseado no designer dos [suplementos do OpenDevelop](https://github.com/lextudio/opendevelop-addins).
- **Onde é executado:** Linux, macOS e Windows, como o autor diz na descrição do projeto.

[Código-fonte](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [O que mudou em relação à versão para Windows](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Mostre o seu aplicativo {#show-your-application}

Você usa o OpenAvalon ou está migrando um programa para ele? Pull requests que adicionem mais aplicativos a esta página são bem-vindos, também para trabalho ainda não concluído.

Edite [esta página](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) no [repositório de documentação](https://github.com/lextudio/opendevelop-docs) e diga:

- o que é o aplicativo, com um link para ele
- em que ele era executado antes e em quais sistemas você o testou com o OpenAvalon
- o que ainda não funciona, se você souber de algo

Você pode adicionar uma imagem que possamos mostrar, em `public/openavalon/showcase/`. O inglês é suficiente; nós traduzimos o texto para o chinês.

Se preferir não fazer um pull request, [abra uma issue](https://github.com/lextudio/openavalon/issues) com as mesmas informações.

Para trazer um programa WPF seu, comece por [Migrar um programa WPF ou Windows Forms](../ui-framework/migrating.md).
