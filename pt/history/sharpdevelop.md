# SharpDevelop, 2000 a 2019

## Um editor para uma pré-visualização do .NET {#an-editor-for-a-preview-of-net}

Mike Krüger iniciou o SharpDevelop, também escrito #develop, a 11 de setembro de 2000, enquanto experimentava a primeira pré-visualização pública do .NET Framework 1.0. Não havia para ele nenhum IDE que as pessoas pudessem obter, por isso Mike escreveu um editor capaz de executar o compilador. As primeiras versões já tinham realce de sintaxe, modelos de código, um explorador de projetos e um menu de ferramentas configurável ([Christoph Wille, "Happy Anniversary"][anniversary], [registo de alterações][changes]).

Mike escreveu mais tarde que o projeto atrasou o seu curso universitário em vários anos. Cerca de meio ano após o início, Christoph Wille ofereceu-se para o patrocinar e tornou-se o líder da equipa ([Mike Krüger, 2008][kruger]). O primeiro analisador de C# foi um contributo de Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, volume 1, capítulo 16; em chinês).

Juntaram-se mais pessoas, e o projeto era gerido com a AlphaSierraPapa, uma empresa de Leoben, na Áustria. A equipa descreveu como o programa foi construído num livro, *Dissecting a C# Application: Inside SharpDevelop*, de Christian Holm, Mike Krüger e Bernhard Spuida (2003).

O Visual Studio .NET saiu em fevereiro de 2002. As suas edições completas eram caras e nem todos podiam comprar a edição académica, pelo que havia lugar para um IDE gratuito. O SharpDevelop assentava noutras ferramentas de código aberto da época, como NAnt, NUnit e NCover, e continuou popular no desenvolvimento orientado por testes depois de o Visual Studio ter sido lançado (*.NET 传奇*, volume 1, capítulo 16).

Mike deixou o projeto em 2005, quando o trabalho da 1.1 para a 2.0 estava quase concluído. Daniel Grunwald, que entrou no desenvolvimento por essa altura ([Mike Krüger, 2008][kruger]), tornou-se mais tarde o líder técnico.

## MonoDevelop, uma linha separada {#monodevelop-a-separate-line}

No final de 2003, Pedro Abelleira começou a passar o editor e o motor de conclusão para Gtk#, para que pudessem funcionar em Linux. Isso tornou-se o MonoDevelop, que Todd Berman passou a manter ([Miguel de Icaza, 2008][monodevelop]). Os dois IDE desenvolveram-se separadamente; Mike Krüger juntou-se ao MonoDevelop em abril de 2007 ([Mike Krüger, 2008][kruger]).

A partir de 2008, o MonoDevelop era também o IDE que vinha com o Unity. A Xamarin lançou mais tarde o Xamarin Studio, que combinava o núcleo do MonoDevelop com os seus próprios suplementos de código fechado e suportava Windows e OS X, mas não Linux (*.NET 传奇*, volume 1, capítulo 16). Depois de a Microsoft comprar a Xamarin, o Xamarin Studio tornou-se o Visual Studio for Mac ([Wikipedia][mdwiki]). No Unity 2018.1, o instalador para Mac incluía o Visual Studio for Mac em vez do MonoDevelop ([Jb Evain, 2018][evain]). O Visual Studio for Mac foi descontinuado a 31 de agosto de 2024 (a nota no topo da mesma página).

O desenvolvimento no repositório MonoDevelop da Microsoft no GitHub terminou com o commit de 29 de janeiro de 2020 ([Lex Li, 2020][mdend]). Apenas alguns commits de manutenção se seguiram em 2021, e o repositório está arquivado. O projeto comunitário [dotdevelop][dotdevelop] continua o MonoDevelop a partir desse último commit de desenvolvimento, com uma interface GTK. O seu roteiro de 2023 previa a passagem de GTK 2 para GTK 3; essa issue ainda estava aberta em dezembro de 2026 ([dotdevelop #109][gtk3]).

Existem, portanto, hoje duas linhas separadas: o dotdevelop continua o MonoDevelop, e o [OpenDevelop](opendevelop.md) continua o SharpDevelop. A sua história inicial é partilhada, mas cada um desenvolveu-se por si durante muitos anos.

## Lançamentos {#releases}

O histórico git começa em janeiro de 2005, quando o código estava em Subversion.

| Versão | Data | Principais alterações |
|---|---|---|
| 2.0 | Julho de 2006 | Cobertura de código, suporte para Boo, modelos ASP.NET |
| 2.1 | Março de 2007 | Segmentação de várias frameworks, FxCop, WiX, conjunto de ferramentas de recursos |
| 2.2 | Junho de 2007 | Melhores modelos, SharpDevelop Reports 2.2 |
| 3.0 | Fevereiro de 2009 | Conclusão para C# 3.0, F# e IronPython, um depurador reescrito, compilações paralelas |
| 3.1 | Setembro de 2009 | Um profiler; um designer de Windows Forms para IronPython |
| 3.2 | Maio de 2010 | Suporte para IronRuby |
| 4.0 | Janeiro de 2011 | Uma nova área de trabalho e um novo editor de texto, ambos em WPF; suporte para .NET 4.0; um suplemento Git |
| 4.1 | Setembro de 2011 | NuGet, modelos T4, visualizadores do depurador |
| 4.2 | Maio de 2012 | Suporte para .NET 4.5, ASP.NET MVC 3, análise de qualidade de código |
| 4.3 | Março de 2013 | Bibliotecas portáteis, migrações do Entity Framework |
| 4.4 | Dezembro de 2013 | Suporte para .NET 4.5.1 |
| 5.0 | Outubro de 2014 | Um novo motor de C# baseado no NRefactory 5; apenas C# |
| 5.1 | Abril de 2016 | Suporte para TypeScript, melhorias no designer de WPF |

O [registo de alterações][changes] indica todos os lançamentos.

Os commits no histórico git por ano mostram o quão ativo foi o projeto:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## O que daí resultou {#what-came-out-of-it}

Várias partes do SharpDevelop são utilizadas muito para além dele:

- O **AvalonEdit**, o editor de texto WPF escrito pela equipa do SharpDevelop ([repositório][avalonedit]), foi adicionado ao SharpDevelop em novembro de 2008.
- O **ILSpy**, o descompilador .NET, foi iniciado pela equipa em fevereiro de 2011, pouco depois do anúncio de que o .NET Reflector deixaria de ser gratuito ([Jeroen Wiert Pluimers, 2011][reflector]). O seu motor de descompilação entrou no SharpDevelop em abril de 2011. O Visual Studio 2017 15.6 utilizava o ILSpy para mostrar código descompilado quando se ia para uma definição sem código-fonte ([notas de lançamento][vs156]). O ILSpy 11.0, a 12 de agosto de 2026, substituiu a sua interface de utilizador WPF por uma em Avalonia, que também funciona em Linux e macOS ([notas de lançamento][ilspy11]).
- O **NRefactory** analisava código C# no SharpDevelop e no MonoDevelop; programadores de ambos os projetos trabalharam nele (*.NET 传奇*, volume 1, capítulo 16).

Nem tudo na área de trabalho foi feito pela equipa. O **AvalonDock**, a biblioteca de janelas acopláveis da área de trabalho WPF, foi criado por Adolfo Marinucci, e o SharpDevelop mantinha uma cópia ao abrigo da respetiva licença ([licença][avalondock-license]).

## A licença {#the-license}

O SharpDevelop esteve primeiro sob a GPL. Passou para a LGPL a 18 de dezembro de 2005 ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) e para a licença MIT a 25 de janeiro de 2014 ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). O OpenDevelop também está sob a licença MIT.

## O fim do desenvolvimento {#the-end-of-development}

A versão 5.1, em abril de 2016, foi o último lançamento. Em setembro de 2017, Daniel Grunwald [confirmou][end] que o projeto já não era desenvolvido. O suporte para C# 7 e .NET Core teria exigido pelo menos dois anos-pessoa, demasiado para um projeto de passatempo. O código-fonte foi marcado com a etiqueta `v5.1-archival` em outubro de 2019, e o [repositório][repo] foi arquivado a 16 de outubro de 2020.

A licença MIT permite que qualquer pessoa altere e publique o código, mas não traz pessoas com tempo para o manter. As partes que tinham os seus próprios utilizadores e responsáveis, como o ILSpy e o AvalonEdit, continuaram; o IDE como um todo parou.

## A equipa {#the-team}

O README da versão final nomeia:

- Mike Krüger, fundador
- Daniel Grunwald, líder técnico
- Matt Ward
- Siegfried Pammer
- David Srbecky, depurador
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, gestão do projeto
- Bernhard Spuida

Muitas mais pessoas contribuíram; o [repositório][repo] tem o registo completo. O OpenDevelop mantém o historial delas em git, e a sua licença mantém o aviso "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team" ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[kruger]: https://mkruegermono.blogspot.com/2008/03/background-story.html
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[evain]: https://devblogs.microsoft.com/visualstudio/visual-studio-and-unity-2018-1-even-better-together/
[mdend]: https://docs.lextudio.com/blog/the-end-of-monodevelop-80b383dab34b
[dotdevelop]: https://github.com/dotdevelop/dotdevelop
[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[avalonedit]: https://github.com/icsharpcode/AvalonEdit
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[vs156]: https://learn.microsoft.com/en-us/visualstudio/releases/2017/vs2017-relnotes-v15.6
[ilspy11]: https://github.com/icsharpcode/ILSpy/releases/tag/v11.0
[avalondock-license]: https://github.com/icsharpcode/SharpDevelop/blob/master/src/Libraries/AvalonDock/License.rtf
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
