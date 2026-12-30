---
title: 'OpenDevelop no browser, em tablets Android e no iPad'
description: Experimente o IDE gratuito OpenDevelop no Chrome ou no Edge, sem instalar nada. As versões para tablets Android e para o iPad chegam em breve. O que cada uma faz e o que não inclui.
---

# No browser, em tablets Android e no iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

O OpenDevelop também funciona **numa página Web**: em [ide.opendevelop.net](https://ide.opendevelop.net/) há uma pré-visualização da próxima versão. As versões para **tablets Android** e para o **iPad** chegam em breve. Todas são o verdadeiro IDE e não uma cópia reduzida: a mesma área de trabalho, o mesmo editor e o mesmo serviço de C# que no computador, desenhados pelo [OpenAvalon](/openavalon/).

::: info As versões para Android e iPad ainda não estão disponíveis
Não é possível transferi-las hoje e ainda não há uma data. Esta página descreve o que fazem as versões de desenvolvimento. Pode mudar antes do primeiro lançamento.
:::

## Em resumo {#at-a-glance}

| | Computador | Browser | Tablet Android | iPad |
|---|---|---|---|---|
| Estado | Lançado: [instale-o](../manual/installation.md) | Pré-visualização: [abra-a](https://ide.opendevelop.net/) | Em breve | Em breve |
| Requisitos | Windows, macOS em Apple silicon ou Ubuntu, com o .NET 11 | Chrome ou Edge num computador | Um tablet ARM64 com Android 11 ou mais recente | iPadOS 17 ou mais recente |
| Editar C# com conclusão e marcas de erro | Sim, e também Visual Basic | Sim, e também Visual Basic | Sim | Sim |
| Compilar e restaurar pacotes NuGet | Sim | Sim | Sim | Sim |
| Designer de WPF | Sim | Sim | Sim | Não |
| Designer de Windows Forms | Sim | Sim | Não | Não |
| Executar e depurar programas de consola, WPF e Windows Forms | Sim | Sim | Sim | Sim |
| Executar e depurar programas ASP.NET Core | [Sim](../../manual/web-projects.md) | Não | Sim | Sim |
| Hot Reload | [Sim](../manual/debugging.md#change-code-while-it-runs) | Não | Não | Não |
| Testes de unidade | [Sim](../../manual/unit-testing.md) | Não | xUnit.net v3 e MSTest | Não |
| Publicar um programa | [Sim](../../manual/publishing.md) | Não | Não experimentado | Não experimentado |
| Git | Sim, com o Git do seu computador e qualquer servidor | Sim, o próprio Git, com repositórios do GitHub | Sim, o próprio Git | Sim, um Git que faz parte da aplicação |
| Chat com agentes de programação | [Sim](../../manual/chat.md) | Não | Não | Não |
| Terminal | Sim, com a shell do seu sistema | Sim, com um pequeno conjunto de comandos | Sim, com a shell do Android | Sim, com um pequeno conjunto de comandos |

## No browser {#in-the-browser}

Abra [ide.opendevelop.net](https://ide.opendevelop.net/) e o IDE está lá. Não há nada para instalar, nem sequer o .NET: a página já inclui um SDK .NET.

- **Experimente uma ideia a qualquer momento** num novo projeto: um programa de consola, uma janela WPF, um formulário Windows Forms ou uma biblioteca, em C#, Visual Basic ou F#. Não é preciso [iniciar sessão nem preparar nada](../../manual/web.md#make-a-project).
- **Aprenda C# sem preparar um computador.** Os principiantes podem [escrever, executar e depurar um primeiro programa](../../manual/web.md#learn-csharp) sem o Visual Studio, sem o Visual Studio Code e sem um SDK .NET.
- **É de código aberto,** como todo o OpenDevelop, com a Licença MIT. Qualquer pessoa pode obter [o código](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), alterá-lo e executar uma cópia.
- **Funciona na página e não num servidor.** O IDE, os compiladores e o seu programa são WebAssembly no ambiente isolado do Chrome ou do Edge. O servidor envia ficheiros e, quando utiliza o Git, encaminha os pedidos deste para o GitHub. [Não guarda nada](../../manual/web.md#open-source). Os pacotes NuGet vêm diretamente de nuget.org.
- **Foi feito para todo o trabalho num programa:** criar, editar, desenhar, compilar, executar e depurar.
- **Abra um repositório do GitHub pelo endereço:** `https://ide.opendevelop.net/open/<owner>/<repository>` clona-o e abre a respetiva solução. Faça commit e push das suas alterações com o Git. O Git precisa de [uma sessão iniciada no GitHub](../../manual/web.md#github-sign-in); tudo o resto funciona sem ela.
- **Compile, execute e depure programas de consola** em C#, Visual Basic e F#. Os pontos de interrupção com condições, a execução passo a passo, a pilha de chamadas, as variáveis e as exceções funcionam.
- **Abra uma pasta do seu computador.** As alterações passam nos dois sentidos. Os ficheiros que não guardar numa pasta dessas ficam no browser, mesmo depois de fechar a página, até limpar os dados do site.
- **Desenhe janelas WPF e formulários Windows Forms** de projetos que utilizam o [OpenAvalon](/openavalon/), e execute e depure o programa num separador ou numa janela própria.

O que não inclui: Chat, Hot Reload, `dotnet publish` e a execução de programas ASP.NET Core. Os ficheiros F# têm cores, mas não têm conclusão. O Firefox e o Safari não são suportados. A primeira visita implica uma transferência grande, e o SDK segue-se quando abre um projeto; o browser guarda ambos para a visita seguinte.

A página [O OpenDevelop no browser](../../manual/web.md) do manual explica como começar, que projetos pode executar e onde estão os seus ficheiros. Para ser o próprio a decidir quando muda, [coloque a versão Web no seu servidor](../../manual/web-server.md).

## Num tablet Android {#on-an-android-tablet}

- **Edite e compile** projetos C# no próprio tablet, com pacotes NuGet. A compilação não precisa de um computador nem de um servidor.
- **Desenhe janelas WPF** por toque: arraste um controlo da caixa de ferramentas, mova-o e altere as suas propriedades.
- **Execute e depure** programas de consola, WPF, Windows Forms e ASP.NET Core, bem como testes de unidade de xUnit.net v3 e MSTest. Um programa com janelas tapa o IDE enquanto está a ser executado.
- **Utilize o próprio Git**, no IDE e no terminal.
- **Utilize o terminal**, com uma fila de teclas como Esc, Tab e Ctrl, que faltam no teclado do ecrã.

Não inclui o designer de Windows Forms, os projetos F#, o Hot Reload, o Chat nem o C# Interactive e o F# Interactive.

Trata-se aqui do IDE num tablet. Para criar aplicações **para** Android com o IDE no computador, consulte [Aplicações Android e iOS](../../features/mobile.md).

## No iPad {#on-the-ipad}

- **Edite, compile e execute** programas de consola, WPF, Windows Forms e ASP.NET Core no próprio iPad. Os pacotes NuGet funcionam, e a compilação não precisa de um computador nem de um servidor.
- **Depure-os** com pontos de interrupção, execução passo a passo, a pilha de chamadas e variáveis. Um programa com janelas abre-se numa janela própria ao lado do IDE.
- **Utilize o Git** no IDE e no terminal. Faz parte da aplicação.
- **Abra pastas da aplicação Ficheiros** e altere os ficheiros aí.
- **Edite XAML** com conclusão.

Num iPad, tudo tem de ser executado numa única aplicação. Por isso não há designers, projetos F#, testes de unidade, Hot Reload nem Chat, e não é possível instalar suplementos.

## O que foi experimentado {#what-was-tried}

As versões de desenvolvimento para Android foram executadas num emulador, ainda não num tablet real, e as do iPad num único iPad com iPadOS 17. Estes são os resultados dos programadores; não utilizei as duas versões para esta página. Experimentei o site público da versão Web num Mac com Apple silicon, num browser baseado no Chromium: compilei, executei e depurei programas de consola e WPF em C#, e desenhei um formulário em C# e outro em Visual Basic.
