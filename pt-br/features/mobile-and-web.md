---
title: 'OpenDevelop no navegador, em tablets Android e no iPad'
description: Experimente o IDE gratuito OpenDevelop no Chrome ou no Edge, sem instalar nada. As versões para tablets Android e iPad chegam em breve. O que cada uma faz e o que fica de fora.
---

# No navegador, em tablets Android e no iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

O OpenDevelop também funciona **em uma página da Web**: [ide.opendevelop.net](https://ide.opendevelop.net/) tem uma versão prévia da próxima versão. As versões para **tablets Android**
e para o **iPad** chegam em breve. Todas são o IDE de verdade, e não uma cópia menor: a mesma área de trabalho, o mesmo editor e o mesmo serviço de C# da versão para desktop, desenhados
pelo [OpenAvalon](/openavalon/).

::: info As versões para Android e iPad ainda não estão disponíveis
Elas não podem ser baixadas hoje, e ainda não há data. Esta página descreve o que as compilações de desenvolvimento fazem. Isso pode mudar antes do primeiro
lançamento.
:::

## Visão geral {#at-a-glance}

| | Desktop | Navegador | Tablet Android | iPad |
|---|---|---|---|---|
| Estado | Lançado: [instale-o](../manual/installation.md) | Versão prévia: [abra-a](https://ide.opendevelop.net/) | Em breve | Em breve |
| Requisitos | Windows, macOS em Apple silicon ou Ubuntu, com .NET 11 | Chrome ou Edge em um computador | Um tablet ARM64 com Android 11 ou mais recente | iPadOS 17 ou mais recente |
| Editar C# com conclusão de código e marcas de erro | Sim, também Visual Basic | Sim, também Visual Basic | Sim | Sim |
| Compilar e restaurar pacotes NuGet | Sim | Sim | Sim | Sim |
| Designer do WPF | Sim | Sim | Sim | Não |
| Designer do Windows Forms | Sim | Sim | Não | Não |
| Executar e depurar programas de console, WPF e Windows Forms | Sim | Sim | Sim | Sim |
| Executar e depurar programas do ASP.NET Core | [Sim](../../manual/web-projects.md) | Não | Sim | Sim |
| Hot Reload | [Sim](../manual/debugging.md#change-code-while-it-runs) | Não | Não | Não |
| Testes de unidade | [Sim](../../manual/unit-testing.md) | Não | xUnit.net v3 e MSTest | Não |
| Publicar um programa | [Sim](../../manual/web-projects.md#publish) | Não | Não testado | Não testado |
| Git | Sim, com o Git do seu computador e qualquer servidor | Sim, o próprio Git, com repositórios do GitHub | Sim, o próprio Git | Sim, um Git que faz parte do aplicativo |
| Chat com agentes de programação | [Sim](../../manual/chat.md) | Não | Não | Não |
| Terminal | Sim, com o shell do seu sistema | Sim, com um pequeno conjunto de comandos | Sim, com o shell do Android | Sim, com um pequeno conjunto de comandos |

## No navegador {#in-the-browser}

Abra [ide.opendevelop.net](https://ide.opendevelop.net/), e o IDE está lá. Não há nada para instalar, nem mesmo o .NET: um SDK do .NET vem com a página.

- **Experimente uma ideia a qualquer momento** em um projeto novo: um programa de console, uma janela do WPF, um formulário do Windows Forms ou uma biblioteca, em C#, Visual Basic ou F#. [Não é preciso entrar em uma conta nem preparar nada](../../manual/web.md#make-a-project).
- **Aprenda C# sem configurar um computador.** Iniciantes podem [escrever, executar e depurar um primeiro programa](../../manual/web.md#learn-csharp) sem o Visual Studio, sem o Visual Studio Code e sem um SDK do .NET.
- **Ele é de código aberto,** como todo o OpenDevelop, sob a licença MIT. Qualquer pessoa pode obter [o código](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), alterá-lo e
  executar uma cópia.
- **Ele funciona na página, não em um servidor.** O IDE, os compiladores e o seu programa são WebAssembly na área restrita do Chrome ou do Edge. O servidor envia arquivos e
  repassa as solicitações do Git ao GitHub quando você usa o Git. Ele [não armazena nada](../../manual/web.md#open-source). Os pacotes NuGet vêm diretamente do nuget.org.
- **Ele foi feito para todo o trabalho em um programa:** criar, editar, projetar, compilar, executar e depurar.
- **Abra um repositório do GitHub pelo endereço:** `https://ide.opendevelop.net/open/<owner>/<repository>` clona o repositório e abre a solução dele. Faça commit das suas alterações e envie-as com o Git.
  O Git precisa de [uma entrada no GitHub](../../manual/web.md#github-sign-in); todo o resto funciona sem isso.
- **Compile, execute e depure programas de console** em C#, Visual Basic e F#. Pontos de interrupção com condições, execução passo a passo, a pilha de chamadas, variáveis e
  exceções funcionam.
- **Abra uma pasta do seu computador.** As alterações vão nos dois sentidos. Os arquivos que você não guarda em uma pasta assim ficam no navegador, mesmo depois de
  fechar a página, até você limpar os dados do site.
- **Projete janelas do WPF e formulários do Windows Forms** de projetos que usam o [OpenAvalon](/openavalon/), e execute e depure o programa em uma guia ou janela própria.

O que fica de fora: Chat, Hot Reload, `dotnet publish` e a execução de programas do ASP.NET Core. Os arquivos F# têm cores, mas não têm
conclusão de código. O Firefox e o Safari não têm suporte. A primeira visita é um download grande, e o SDK vem quando você abre um projeto; o
navegador guarda os dois para a próxima visita.

[OpenDevelop no navegador](../../manual/web.md), no manual, explica como começar, quais projetos ele consegue executar e onde estão seus arquivos. Para decidir
você mesmo quando ele muda, [coloque a versão Web no seu próprio servidor](../../manual/web-server.md).

## Em um tablet Android {#on-an-android-tablet}

- **Edite e compile** projetos C# no próprio tablet, com pacotes NuGet. A compilação não precisa de computador nem de servidor.
- **Projete janelas do WPF** com o toque: arraste um controle da caixa de ferramentas, mova-o e altere suas propriedades.
- **Execute e depure** programas de console, WPF, Windows Forms e ASP.NET Core, e testes de unidade do xUnit.net v3 e do MSTest. Um programa com janelas cobre o IDE enquanto é executado.
- **Use o próprio Git**, no IDE e no terminal.
- **Use o terminal**, com uma fileira de teclas como Esc, Tab e Ctrl, que faltam no teclado virtual.

Ficam de fora o designer do Windows Forms, os projetos F#, o Hot Reload, o Chat e o C# e F# Interactive.

Isto é sobre o IDE em um tablet. Para criar aplicativos **para** Android com o IDE para desktop, consulte [Aplicativos para Android e iOS](../../features/mobile.md).

## No iPad {#on-the-ipad}

- **Edite, compile e execute** programas de console, WPF, Windows Forms e ASP.NET Core no próprio iPad. Os pacotes NuGet funcionam, e a compilação não precisa de computador nem de servidor.
- **Depure-os** com pontos de interrupção, execução passo a passo, a pilha de chamadas e variáveis. Um programa com janelas abre em uma janela própria ao lado do IDE.
- **Use o Git** no IDE e no terminal. Ele faz parte do aplicativo.
- **Abra pastas do aplicativo Arquivos** e altere os arquivos ali.
- **Edite XAML** com conclusão de código.

Em um iPad, tudo precisa ser executado em um único aplicativo. Por isso não há designers, projetos F#, testes de unidade, Hot Reload nem Chat, e você não pode instalar suplementos.

## O que foi testado {#what-was-tried}

As compilações de desenvolvimento para Android foram executadas em um emulador, ainda não em um tablet de verdade, e as do iPad, em um único iPad com iPadOS 17. Esses são os resultados dos desenvolvedores; eu não
usei as duas versões para esta página. Testei o site público da versão Web em um Mac com Apple silicon, em um
navegador baseado no Chromium: compilei, executei e depurei programas de console e WPF em C#, e projetei um formulário em C# e um em Visual Basic.
