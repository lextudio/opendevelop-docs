# OpenDevelop, desde 2026

## O recomeço {#the-restart}

A LeXtudio fez um fork do SharpDevelop a 3 de julho de 2026. O primeiro commit, de Lex Li no mesmo dia, passou os primeiros projetos para o .NET 11 e começou a remover o Windows Forms. O fork mantém todo o histórico git, pelo que o trabalho da equipa do SharpDevelop continua visível nele.

Os números de versão também continuam: a primeira versão do OpenDevelop foi a 5.2, após o SharpDevelop 5.1.

O OpenDevelop continua o SharpDevelop, não o MonoDevelop. A linha do MonoDevelop prossegue separadamente no dotdevelop; consulte [MonoDevelop, uma linha separada](sharpdevelop.md#monodevelop-a-separate-line).

As dificuldades em manter essa linha viva começaram antes do recomeço de 2026. A Microsoft terminou o desenvolvimento do seu repositório público do MonoDevelop em janeiro de 2020, e a comunidade continuou-o como dotdevelop. A Microsoft anunciou mais tarde a descontinuação do Visual Studio for Mac em 2023; o suporte terminou em 2024 ([anúncio da Microsoft](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Foram acontecimentos separados, mas deixaram os programadores que dependiam dessa família de ferramentas perante um caminho cada vez mais estreito. Lex Li trabalhou no dotdevelop antes de regressar à base de código do SharpDevelop. A sua [modernização para GTK][gtk3] ficou por concluir, e a dependência do Mono também dificultava a atualização do MSBuild. O depurador era outra limitação: a Microsoft restringia a licença do vsdbg a produtos específicos, pelo que, em 2019, ligou o netcoredbg de código aberto da Samsung ao MonoDevelop ([o seu relato](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [explicação da licença](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop e Project Roma {#unodevelop-and-project-roma}

Duas experiências anteriores da LeXtudio utilizaram a [Uno Platform](https://platform.uno) em vez do WPF. Quando começaram, não existia um WPF de código aberto para macOS e Linux:

- O [Project Roma][roma] era um navegador de assemblagens e descompilador construído sobre o ILSpy e a Uno Platform, para Windows e macOS. Foi arquivado a 13 de agosto de 2026 e está marcado como substituído pelo OpenDevelop. O seu ícone é agora o ícone do [OpenDecompile](../tools/opendecompile.md).
- O [UnoDevelop][unodevelop] era uma migração do SharpDevelop para a Uno Platform, iniciada em julho de 2026. Também utilizava código sob licença MIT do MonoDevelop (T4 e as extensões NuGet) e do XAML Studio. Foi arquivado a 30 de agosto de 2026.

Wiesław Šoltés anunciou o LibreWPF a 4 de julho de 2026 ([anúncio][librewpf-announce]). Com ele, a interface de utilizador WPF do SharpDevelop pôde manter-se, pelo que o OpenDevelop passou o SharpDevelop para o LibreWPF e, durante algumas semanas, os dois projetos coexistiram. O [registo de sincronização][unosync] do UnoDevelop tem a regra "Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop". Foi assim que os serviços que encontram e executam testes de unidade com a Microsoft.Testing.Platform chegaram ao OpenDevelop, e outros serviços sem interface de utilizador foram partilhados da mesma forma. Esse trabalho permaneceu no OpenDevelop quando o UnoDevelop terminou.

## Tornar-se multiplataforma {#becoming-cross-platform}

O SharpDevelop era um programa para Windows, porque o WPF só funciona aí. O OpenDevelop funciona em macOS e Linux com o [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) e o [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), que levam o WPF e o Windows Forms a esses sistemas; consulte [Framework de interface](../ui-framework/README.md).

O LibreWPF e o LibreWinForms são projetos de Wiesław Šoltés. O LibreWPF mantém a parte gerida do WPF, como o esquema, os controlos, o binding e o XAML, e substitui a composição exclusiva do Windows pelo [ProGPU][progpu], que desenha com WebGPU ([README do LibreWPF][librewpf-arch]). As primeiras versões tinham muitas falhas que um IDE encontra de imediato. Em julho de 2026, Lex Li comunicou, entre outras, submenus que não se abriam em macOS ([#1][lw1]), ícones em falta ([#12][lw12]), janelas acopláveis ([#26][lw26]) e o foco das janelas ([#43][lw43]). A LeXtudio corrigiu falhas destas no seu próprio ramo e propôs correções a montante; Wiesław Šoltés integrou, por exemplo, uma correção do dimensionamento de linhas no ProGPU a 12 de agosto de 2026 ([#86][pg86]) e o recurso a tipos de letra alternativos para chinês, japonês e coreano em macOS no LibreWPF a 11 de outubro de 2026 ([#262][lw262]). Em agosto de 2026, Lex Li iniciou o [OpenAvalon][openavalon] na LeXtudio. Coordena o código-fonte do LibreWPF, do LibreWinForms e do ProGPU e publica um conjunto de pacotes OpenAvalon com versões alinhadas, utilizado pelo OpenDevelop. As alterações no ramo do OpenAvalon não fazem parte do LibreWPF a montante.

Outras partes foram substituídas pelas ferramentas que o mundo .NET utiliza atualmente:

- o Roslyn em vez do NRefactory, para compreender C# e Visual Basic;
- a Microsoft.Testing.Platform em vez dos antigos executores de testes;
- o SharpDbg, através do Debug Adapter Protocol, em vez do antigo depurador;
- designers que são executados nos seus próprios processos, para que uma falha num deles não pare o IDE.

O MonoDevelop também tinha passado do NRefactory para o Roslyn depois de a Microsoft tornar o Roslyn de código aberto (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, capítulo 16; em chinês).

O [SharpDbg][sharpdbg] é um depurador .NET de código aberto para Windows, macOS e Linux, de Matt Parker, escrito inteiramente em C#. Foi iniciado em dezembro de 2025 para o seu próprio IDE, o SharpIDE, e mostra variáveis com `DebuggerDisplay` e `DebuggerTypeProxy`. O OpenDevelop utiliza o [fork](https://github.com/lextudio/sharpdbg) da LeXtudio, com alterações próprias. A primeira alteração da LeXtudio, que arranca o programa a depurar, foi integrada no SharpDbg a 25 de janeiro de 2026 ([#6][sd6]); Matt Parker implementou várias posteriores diretamente no ramo principal ([um exemplo][sd65]).

O SharpIDE e o SharpDbg original continuam a ser projetos separados. O fork do SharpDbg da LeXtudio acrescentou funcionalidades para o OpenDevelop, incluindo depuração móvel e depuração mista gerida/nativa. Os respetivos responsáveis escolhem as suas próprias prioridades; o [repositório a montante](https://github.com/MattParkerDev/sharpdbg) e o [fork](https://github.com/lextudio/sharpdbg) mantêm históricos separados.

O descompilador é o motor do ILSpy, obra da equipa do ILSpy, que começou como parte da equipa do SharpDevelop.

Algumas partes vieram do MonoDevelop, o projeto que outrora partira do SharpDevelop. O README nomeia o MonoDevelop e o Visual Studio for Mac entre os projetos sobre os quais o OpenDevelop é construído ([README][readme]), e os [avisos de terceiros][notices] indicam cada pacote com a respetiva licença. A API do editor do Visual Studio, que a Xamarin também levara ao Visual Studio for Mac (*.NET 传奇*, volume 1, capítulo 16), é construída a partir do código-fonte da Microsoft sob licença MIT; uma [nota técnica][editor-gap] indica o que ainda falta. As janelas acopláveis utilizam o [AvalonDock][avalondock], criado por Adolfo Marinucci, num fork mantido separadamente.

## Uma plataforma aberta mais ampla {#a-broader-open-platform}

Manter a área de trabalho WPF foi apenas o começo. O OpenAvalon publica agora um `OpenAvalon.Sdk` e pacotes preliminares correspondentes, e acrescenta um gerador de código XAML opcional. Os seus exemplos incluem uma aplicação Native AOT para macOS ARM64. O projeto regista tanto os resultados como as funcionalidades fora desse subconjunto AOT ([README do OpenAvalon][openavalon]).

O OpenDevelop reutiliza trabalho do MonoDevelop, como os componentes T4, e assenta em projetos abertos da Microsoft: o Roslyn, a API do editor do Visual Studio e o [sistema de projetos .NET com shims CPS](https://github.com/lextudio/cps-shims). Liga depuradores através do Debug Adapter Protocol. O seu [servidor de linguagem HTML](../manual/html-intellisense.md) opcional vem da família do VS Code e é instalado separadamente. São projetos distintos, com os seus próprios autores, versões e licenças, e não uma afirmação de que todo o Visual Studio é de código aberto. Juntamente com a área de trabalho do SharpDevelop, deram ao projeto uma base muito mais ampla do que uma migração apenas do IDE antigo ([avisos de terceiros][notices]; [trabalho na API do editor][editor-gap]).

O trabalho foi além do ambiente de trabalho. Conforme documentado em dezembro de 2026, o OpenDevelop tem uma [pré-visualização no browser Chromium](../features/mobile-and-web.md), enquanto as versões do IDE para iPad e tablets Android estão em desenvolvimento. Isso é distinto de utilizar o IDE de ambiente de trabalho para compilar e depurar aplicações *para* iOS e Android ([desenvolvimento móvel](../features/mobile.md)). O desenvolvimento também trouxe o C# e XAML Hot Reload e a [depuração mista gerida/nativa](../manual/debugging.md#native-code); esta última está documentada para Windows x64 e desativa o Hot Reload nesse modo. O Hot Reload depende do destino e da configuração; a pré-visualização no browser não o suporta. Os caminhos para tablets e browser têm os seus próprios limites de publicação e de testes, registados nas páginas ligadas.

Lex Li lidera também a evolução do OpenAvalon, mantendo o fork do LibreWPF e coordenando os lançamentos juntamente com o OpenDevelop. Isso permite alterar em conjunto o IDE e a sua base de interface de utilizador. Para Lex Li, trata-se de uma escolha de abertura: os programadores devem poder inspecionar, adaptar e manter as camadas de que dependem as suas ferramentas. No seu entender, isso dá ao ecossistema do OpenDevelop mais liberdade e flexibilidade do que depender do ecossistema comercial da Avalonia. A própria Avalonia tem licença MIT, enquanto o seu ecossistema inclui ferramentas comerciais; cada produto tem a sua própria licença. A resposta do OpenDevelop é reunir um IDE aberto, um depurador e uma base de interface, assumindo a responsabilidade pela sua manutenção continuada.

A combinação colmata uma lacuna antiga no ecossistema .NET. Já existiam componentes de código aberto antes do OpenDevelop: o [netcoredbg](https://github.com/Samsung/netcoredbg) da Samsung fornecia um depurador .NET, e projetos como o MonoDevelop e o dotdevelop levaram a linha do IDE adiante. Mas construir e manter um IDE .NET completo, moderno e multiplataforma, com um depurador e uma base de interface inspecionáveis, continuava a ser difícil, e o depurador da Microsoft destina-se, como se disse acima, apenas a produtos específicos. O SharpDbg e o OpenDevelop assentam nesse trabalho anterior e ajudam a colmatar a lacuna em conjunto: um fornece um depurador que pode evoluir de forma independente, o outro integra-o num IDE ao lado do editor, do sistema de projetos e dos designers.

O ritmo do netcoredbg também se tornou uma preocupação. Na avaliação de Lex Li, o seu desenvolvimento tinha abrandado; quando os históricos dos ramos predefinidos foram verificados no final de 2026, o commit mais recente do netcoredbg era de 19 de junho, enquanto o do SharpDbg era de 15 de dezembro ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Essas datas descrevem commits públicos nesse momento, não as razões da diferença nem uma declaração de que algum dos projetos terminou. O fork do SharpDbg da LeXtudio continuou separadamente para suportar o OpenDevelop.

Essa abertura responde a uma necessidade prática. Uma equipa que depende de um IDE precisa de mais do que uma forma de o executar: quando uma plataforma muda ou um defeito bloqueia o seu trabalho, precisa de um caminho para compreender o problema e manter a ferramenta utilizável. Com o OpenDevelop e as suas bases abertas, os programadores podem inspecionar o código, propor uma correção ou manter as suas próprias alterações ao abrigo das licenças aplicáveis. O trabalho continua a exigir pessoas e testes, e um responsável a montante não é obrigado a aceitar todas as contribuições. Mas a capacidade de agir faz parte do valor da ferramenta, não é uma funcionalidade adicional.

O Visual Studio, o Rider e o C# Dev Kit têm os seus próprios termos de produto; o C# Dev Kit é distinto do código-fonte aberto do VS Code e da extensão C# da Microsoft ([FAQ do C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). O OpenDevelop existe porque um IDE .NET que possa ser mantido abertamente, apoiado por um depurador e uma base de interface abertos, continua a ser uma necessidade no desenvolvimento para ambiente de trabalho, móvel e browser.

## Versões {#releases}

| Versão | Data | Principais alterações |
|---|---|---|
| 5.2 | 13 de agosto de 2026 | macOS e Linux, Roslyn, a nova plataforma de testes, integração do ILSpy |
| 5.3 | 21 de agosto de 2026 | HTML, CSS, JavaScript e TypeScript; designers nos seus próprios processos; a API do editor do Visual Studio |
| 5.4 | 28 de agosto de 2026 | Um SDK para suplementos; designers para MewUI e GTK 4 |
| 5.5 | 2 de setembro de 2026 | Versões experimentais para Windows |
| 5.6 | 17 de outubro de 2026 | Melhorias no designer, um melhor analisador de XAML para WPF |
| 5.7 | 30 de outubro de 2026 | Um terminal integrado; pacotes Linux para x64 e ARM64 |
| 5.8 | 12 de novembro de 2026 | Perfis de arranque, depuração de aplicações Android e iOS, Gestor de dispositivos, uma nova janela NuGet |
| 5.9 | 15 de novembro de 2026 | É executado no .NET 11; atualizações posteriores acrescentaram Razor, `.editorconfig` e os tipos de letra OpenMono |
| 6.0 | Dezembro de 2026 | Uma nova [API de extensões](../extensibility/README.md); a API de suplementos herdada do SharpDevelop está obsoleta |

A [página de lançamentos](https://github.com/lextudio/OpenDevelop/releases) tem as notas de todas as versões.

A 6.0 mudou a forma como o OpenDevelop utiliza o ILSpy: uma assemblagem abre-se como um projeto só de leitura no painel **Projetos**, e pode definir pontos de interrupção no código descompilado ([notas de lançamento][rc10] de uma versão candidata). Essas notas também indicam os limites. Precisa do runtime .NET 11, e um projeto .NET 10 precisa de um SDK .NET 10 escolhido nas opções. Em Linux "there can be many issues". Um projeto guardado a partir de uma assemblagem .NET Standard descompilada pode precisar de alterações manuais antes de compilar. O painel **Projetos** apresenta os espaços de nomes, tipos e membros da assemblagem ([Ler uma assemblagem sem o código-fonte](../manual/assemblies.md)). O README diz que o OpenDevelop "is not yet a complete replacement for Visual Studio or Rider" ([README][readme]).

## Pessoas e ferramentas {#people-and-tools}

Lex Li iniciou o OpenDevelop na LeXtudio, mas a maior parte daquilo sobre que assenta é trabalho de outros: a equipa do SharpDevelop, os programadores do MonoDevelop e do Visual Studio for Mac, a equipa do ILSpy, Wiesław Šoltés pelo LibreWPF, LibreWinForms e ProGPU, Matt Parker pelo SharpDbg e a equipa do Roslyn. Cada projeto mantém a sua própria licença e os seus próprios responsáveis.

O trabalho utiliza ferramentas de programação com IA. O desenvolvimento é apoiado pela Anthropic através do programa Claude for Open Source ([README][readme]), e alguns commits indicam o Claude como coautor, como uma correção no ProGPU que fez com que os separadores rodados de ocultação automática do AvalonDock respondessem a cliques ([commit][pg-claude]). Uma linha destas mostra que uma ferramenta ajudou; não mostra quem escreveu cada linha. As ferramentas tornam mais rápido ler código desconhecido e experimentar alterações; são as pessoas que decidem o rumo e que reveem e testam o resultado.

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
