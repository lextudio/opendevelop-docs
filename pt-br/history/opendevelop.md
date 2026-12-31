# OpenDevelop, desde 2026

## O recomeço {#the-restart}

A LeXtudio fez um fork do SharpDevelop em 3 de julho de 2026. O primeiro commit, de Lex Li no mesmo dia, moveu os primeiros projetos para o .NET 11 e começou a remover o Windows Forms. O fork mantém todo o histórico do git, portanto o trabalho da equipe do SharpDevelop continua visível nele.

Os números de versão também continuam: o primeiro lançamento do OpenDevelop foi o 5.2, depois do SharpDevelop 5.1.

O OpenDevelop dá continuidade ao SharpDevelop, não ao MonoDevelop. A linha do MonoDevelop segue separadamente no dotdevelop; consulte [MonoDevelop, uma linha separada](sharpdevelop.md#monodevelop-a-separate-line).

As dificuldades de manter essa linha viva começaram antes do recomeço de 2026. A Microsoft encerrou o desenvolvimento do seu repositório público do MonoDevelop em janeiro de 2020, e a comunidade o continuou como dotdevelop. Mais tarde, a Microsoft anunciou a aposentadoria do Visual Studio para Mac em 2023; o suporte terminou em 2024 ([anúncio da Microsoft](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Foram eventos separados, mas deixaram os desenvolvedores que dependiam dessa família de ferramentas diante de um caminho cada vez mais estreito. Lex Li trabalhou no dotdevelop antes de voltar à base de código do SharpDevelop. A [modernização para GTK][gtk3] dele permaneceu inacabada, e a dependência do Mono também dificultava atualizar o MSBuild. O depurador era outra limitação: a Microsoft restringiu a licença do vsdbg a produtos específicos; por isso, em 2019, Lex conectou o netcoredbg de código aberto da Samsung ao MonoDevelop ([relato de Lex](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [explicação da licença](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop e Project Roma {#unodevelop-and-project-roma}

Dois experimentos anteriores da LeXtudio usaram a [Uno Platform](https://platform.uno) em vez do WPF. Quando começaram, não havia um WPF de código aberto para macOS e Linux:

- O [Project Roma][roma] era um navegador de assemblies e descompilador construído sobre o ILSpy e a Uno Platform, para Windows e macOS. Foi arquivado em 13 de agosto de 2026 e está marcado como substituído pelo OpenDevelop. O ícone dele agora é o ícone do [OpenDecompile](../tools/opendecompile.md).
- O [UnoDevelop][unodevelop] foi uma portabilidade do SharpDevelop para a Uno Platform, iniciada em julho de 2026. Ele também usava código sob licença MIT do MonoDevelop (T4 e as extensões NuGet) e do XAML Studio. Foi arquivado em 30 de agosto de 2026.

Wiesław Šoltés anunciou o LibreWPF em 4 de julho de 2026 ([anúncio][librewpf-announce]). Com ele, a interface de usuário em WPF do SharpDevelop podia ser mantida, então o OpenDevelop migrou o SharpDevelop para o LibreWPF, e por algumas semanas os dois projetos andaram lado a lado. O [registro de sincronização][unosync] do UnoDevelop tem a regra "Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop" (mover primeiro para o OpenDevelop os serviços e contratos sem interface e depois vinculá-los de volta ao UnoDevelop). Foi assim que os serviços que localizam e executam testes de unidade com o Microsoft.Testing.Platform chegaram ao OpenDevelop, e outros serviços sem interface de usuário foram compartilhados da mesma forma. Esse trabalho permaneceu no OpenDevelop quando o UnoDevelop terminou.

## Tornando-se multiplataforma {#becoming-cross-platform}

O SharpDevelop era um programa do Windows, porque o WPF só é executado nele. O OpenDevelop é executado no macOS e no Linux com o [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) e o [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), que levam o WPF e o Windows Forms a esses sistemas; consulte [Framework de interface](../ui-framework/README.md).

LibreWPF e LibreWinForms são projetos de Wiesław Šoltés. O LibreWPF mantém a parte gerenciada do WPF, como layout, controles, associação de dados e XAML, e substitui a renderização exclusiva do Windows pelo [ProGPU][progpu], que desenha com o WebGPU ([README do LibreWPF][librewpf-arch]). As primeiras versões tinham muitas falhas que um IDE encontra de imediato. Em julho de 2026, Lex Li relatou, entre outras, submenus que não abriam no macOS ([#1][lw1]), ícones ausentes ([#12][lw12]), janelas encaixadas ([#26][lw26]) e o foco das janelas ([#43][lw43]). A LeXtudio corrigiu essas falhas no próprio branch e ofereceu as correções ao projeto original; Wiesław Šoltés incorporou, por exemplo, uma correção de escala de linhas no ProGPU em 12 de agosto de 2026 ([#86][pg86]) e o fallback de fontes para chinês, japonês e coreano no macOS no LibreWPF em 11 de outubro de 2026 ([#262][lw262]). Em agosto de 2026, Lex Li iniciou o [OpenAvalon][openavalon] na LeXtudio. Ele coordena os códigos-fonte de LibreWPF, LibreWinForms e ProGPU e publica um conjunto de pacotes OpenAvalon com versões alinhadas, usado pelo OpenDevelop. As alterações no branch do OpenAvalon não fazem parte do LibreWPF original.

Outras partes foram substituídas pelas ferramentas que o mundo .NET usa hoje:

- Roslyn no lugar do NRefactory, para entender C# e Visual Basic;
- Microsoft.Testing.Platform no lugar dos antigos executores de testes;
- SharpDbg, por meio do Debug Adapter Protocol, no lugar do antigo depurador;
- designers que são executados nos próprios processos, de modo que uma falha em um deles não pare o IDE.

O MonoDevelop também havia passado do NRefactory para o Roslyn depois que a Microsoft abriu o código do Roslyn (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, capítulo 16; em chinês).

O [SharpDbg][sharpdbg] é um depurador .NET de código aberto para Windows, macOS e Linux, de Matt Parker, escrito inteiramente em C#. Ele foi iniciado em dezembro de 2025 para o próprio IDE de Matt, o SharpIDE, e mostra variáveis com `DebuggerDisplay` e `DebuggerTypeProxy`. O OpenDevelop usa o [fork](https://github.com/lextudio/sharpdbg) da LeXtudio com alterações próprias. A primeira alteração da LeXtudio, que inicia o programa a depurar, foi incorporada ao SharpDbg em 25 de janeiro de 2026 ([#6][sd6]); Matt Parker implementou várias das posteriores no branch principal por conta própria ([um exemplo][sd65]).

SharpIDE e o SharpDbg original continuam sendo projetos separados. O fork do SharpDbg da LeXtudio acrescentou funcionalidades para o OpenDevelop, incluindo depuração em dispositivos móveis e depuração mista gerenciada/nativa. Os mantenedores escolhem as próprias prioridades; o [repositório original](https://github.com/MattParkerDev/sharpdbg) e o [fork](https://github.com/lextudio/sharpdbg) mantêm históricos separados.

O descompilador é o mecanismo do ILSpy, trabalho da equipe do ILSpy, que começou como parte da equipe do SharpDevelop.

Algumas partes vieram do MonoDevelop, o projeto que um dia partiu do SharpDevelop. O README cita o MonoDevelop e o Visual Studio para Mac entre os projetos sobre os quais o OpenDevelop é construído ([README][readme]), e os [avisos de terceiros][notices] nomeiam cada pacote com a licença dele. A API do editor do Visual Studio, que a Xamarin também havia levado ao Visual Studio para Mac (*.NET 传奇*, volume 1, capítulo 16), é compilada a partir do código-fonte da Microsoft sob licença MIT; uma [nota técnica][editor-gap] lista o que ainda falta. As janelas encaixáveis usam o [AvalonDock][avalondock], criado por Adolfo Marinucci, em um fork mantido separadamente.

## Uma plataforma aberta mais ampla {#a-broader-open-platform}

Manter o workbench em WPF foi apenas o começo. Hoje, o OpenAvalon publica um `OpenAvalon.Sdk` e pacotes de versão prévia correspondentes, e acrescenta um gerador de código-fonte XAML opcional. Os exemplos dele incluem um aplicativo Native AOT para macOS ARM64. O projeto registra tanto os resultados quanto as funcionalidades fora desse subconjunto de AOT ([README do OpenAvalon][openavalon]).

O OpenDevelop reutiliza trabalho do MonoDevelop, como os componentes T4, e se baseia em projetos abertos da Microsoft: o Roslyn, a API do editor do Visual Studio e o [sistema de projetos do .NET com shims de CPS](https://github.com/lextudio/cps-shims). Ele conecta depuradores usando o Debug Adapter Protocol. O [servidor de linguagem HTML](../manual/html-intellisense.md) opcional vem da família do VS Code e é instalado separadamente. São projetos distintos, com autores, versões e licenças próprios, e não uma afirmação de que todo o Visual Studio é de código aberto. Junto com o workbench do SharpDevelop, eles deram ao projeto uma base muito mais ampla do que uma portabilidade apenas do antigo IDE ([avisos de terceiros][notices]; [trabalho da API do editor][editor-gap]).

O trabalho já foi além do desktop. Conforme documentado em dezembro de 2026, o OpenDevelop tem uma [versão prévia no navegador Chromium](../features/mobile-and-web.md), enquanto compilações do IDE para iPad e tablets Android estão em desenvolvimento. Isso é diferente de usar o IDE de desktop para compilar e depurar aplicativos *para* iOS e Android ([desenvolvimento para dispositivos móveis](../features/mobile.md)). O desenvolvimento também trouxe o Hot Reload de C# e XAML e a [depuração mista gerenciada/nativa](../manual/debugging.md#native-code); esta última está documentada para Windows x64 e desativa o Hot Reload nesse modo. O Hot Reload depende do destino e da configuração; a versão prévia no navegador não oferece suporte a ele. Os caminhos do tablet e do navegador têm os próprios limites de lançamento e de testes, registrados nas páginas vinculadas.

Lex Li também lidera a evolução do OpenAvalon, mantendo o fork do LibreWPF e coordenando os lançamentos junto com o OpenDevelop. Isso torna possível alterar o IDE e a base de interface dele em conjunto. Para Lex, essa é uma escolha sobre abertura: os desenvolvedores devem poder inspecionar, adaptar e manter as camadas das quais as suas ferramentas dependem. Na visão de Lex, isso dá ao ecossistema do OpenDevelop mais liberdade e flexibilidade do que depender do ecossistema comercial do Avalonia. O próprio Avalonia tem licença MIT, enquanto o ecossistema dele inclui ferramentas comerciais; cada produto tem a própria licença. A resposta do OpenDevelop é reunir um IDE, um depurador e uma base de interface abertos e assumir a responsabilidade pela manutenção contínua deles.

Essa combinação preenche uma lacuna antiga no ecossistema .NET. Já existiam componentes de código aberto antes do OpenDevelop: o [netcoredbg](https://github.com/Samsung/netcoredbg) da Samsung oferecia um depurador .NET, e projetos como o MonoDevelop e o dotdevelop levaram adiante a linha do IDE. Mas construir e manter um IDE .NET completo, moderno e multiplataforma, com um depurador e uma base de interface inspecionáveis, continuava difícil, e o depurador da Microsoft é, como foi dito acima, apenas para produtos específicos. O SharpDbg e o OpenDevelop se baseiam nesse trabalho anterior e ajudam a preencher a lacuna juntos: um fornece um depurador que pode evoluir de forma independente, o outro o integra a um IDE, ao lado do editor, do sistema de projetos e dos designers.

O ritmo do netcoredbg também se tornou uma preocupação. Na avaliação de Lex Li, o desenvolvimento dele havia desacelerado; quando os históricos dos branches padrão foram verificados no fim de 2026, o commit mais recente listado do netcoredbg era de 19 de junho, enquanto o do SharpDbg era de 15 de dezembro ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Essas datas descrevem commits públicos naquele momento, não os motivos da diferença nem uma declaração de que um dos projetos tenha terminado. O fork do SharpDbg da LeXtudio continuou separadamente para dar suporte ao OpenDevelop.

Essa abertura responde a uma necessidade prática. Uma equipe que depende de um IDE precisa de mais do que um meio de executá-lo: quando uma plataforma muda ou um defeito bloqueia o trabalho, ela precisa de um caminho para entender o problema e manter a ferramenta utilizável. Com o OpenDevelop e suas bases abertas, os desenvolvedores podem inspecionar o código, propor uma correção ou manter as próprias alterações sob as licenças aplicáveis. O trabalho ainda precisa de pessoas e de testes, e um mantenedor do projeto original não é obrigado a aceitar todas as contribuições. Mas a capacidade de agir faz parte do valor da ferramenta, não é um recurso extra.

Visual Studio, Rider e C# Dev Kit têm os próprios termos de produto; o C# Dev Kit é separado do código-fonte aberto do VS Code e da extensão C# da Microsoft ([perguntas frequentes do C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). O OpenDevelop existe porque um IDE .NET que possa ser mantido abertamente, apoiado por um depurador e uma base de interface abertos, continua sendo uma necessidade no desenvolvimento para desktop, dispositivos móveis e navegador.

## Lançamentos {#releases}

| Versão | Data | Principais mudanças |
|---|---|---|
| 5.2 | 13 de agosto de 2026 | macOS e Linux, Roslyn, a nova plataforma de testes, integração com o ILSpy |
| 5.3 | 21 de agosto de 2026 | HTML, CSS, JavaScript e TypeScript; designers nos próprios processos; a API do editor do Visual Studio |
| 5.4 | 28 de agosto de 2026 | Um SDK para suplementos; designers para MewUI e GTK 4 |
| 5.5 | 2 de setembro de 2026 | Compilações experimentais para Windows |
| 5.6 | 17 de outubro de 2026 | Melhorias no designer, um analisador de XAML melhor para WPF |
| 5.7 | 30 de outubro de 2026 | Um terminal integrado; pacotes para Linux em x64 e ARM64 |
| 5.8 | 12 de novembro de 2026 | Perfis de inicialização, depuração de aplicativos para Android e iOS, Gerenciador de Dispositivos, uma nova janela do NuGet |
| 5.9 | 15 de novembro de 2026 | Executa no .NET 11; atualizações posteriores adicionaram Razor, `.editorconfig` e as fontes OpenMono |
| 6.0 | dezembro de 2026 | Uma nova [API de extensões](../extensibility/README.md); a API de suplementos herdada do SharpDevelop está obsoleta |

A [página de lançamentos](https://github.com/lextudio/OpenDevelop/releases) tem as notas de cada lançamento.

A 6.0 mudou a forma como o OpenDevelop usa o ILSpy: um assembly abre como um projeto somente leitura no painel **Projetos**, e você pode definir pontos de interrupção no código descompilado ([notas de versão][rc10] de uma versão candidata a lançamento). Essas notas também listam as limitações. É necessário o runtime do .NET 11, e um projeto .NET 10 precisa de um SDK do .NET 10 escolhido nas opções. No Linux, "there can be many issues" (pode haver muitos problemas). Um projeto salvo a partir de um assembly .NET Standard descompilado pode precisar de alterações manuais antes de compilar. O painel **Projetos** lista os namespaces, os tipos e os membros do assembly ([Ler um assembly sem o código-fonte](../manual/assemblies.md)). O README diz que o OpenDevelop "is not yet a complete replacement for Visual Studio or Rider" (ainda não é um substituto completo do Visual Studio ou do Rider) ([README][readme]).

## Pessoas e ferramentas {#people-and-tools}

Lex Li iniciou o OpenDevelop na LeXtudio, mas a maior parte daquilo sobre o que ele é executado é trabalho de outros: a equipe do SharpDevelop, os desenvolvedores do MonoDevelop e do Visual Studio para Mac, a equipe do ILSpy, Wiesław Šoltés pelo LibreWPF, LibreWinForms e ProGPU, Matt Parker pelo SharpDbg e a equipe do Roslyn. Cada projeto mantém a própria licença e os próprios mantenedores.

O trabalho usa ferramentas de programação com IA. O desenvolvimento tem o apoio da Anthropic por meio do programa Claude for Open Source ([README][readme]), e alguns commits citam o Claude como coautor, como uma correção no ProGPU que fez as abas giradas de ocultação automática do AvalonDock responderem a cliques ([commit][pg-claude]). Essa linha mostra que uma ferramenta ajudou; ela não mostra quem escreveu cada linha. As ferramentas tornam mais rápido ler código desconhecido e experimentar alterações; são as pessoas que decidem a direção, e revisam e testam o resultado.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
