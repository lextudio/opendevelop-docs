# SharpDevelop, de 2000 a 2019

## Um editor para uma versão prévia do .NET {#an-editor-for-a-preview-of-net}

Mike Krüger iniciou o SharpDevelop, também escrito #develop, em 11 de setembro de 2000, enquanto experimentava a primeira versão prévia pública do .NET Framework 1.0. Não havia um IDE para ele que as pessoas pudessem obter, então Mike escreveu um editor que conseguia executar o compilador. As primeiras versões já tinham realce de sintaxe, modelos de código, um explorador de projetos e um menu de ferramentas configurável ([Christoph Wille, "Happy Anniversary"][anniversary], [registro de alterações][changes]).

Mike escreveu mais tarde que o projeto atrasou o seu diploma universitário em vários anos. Cerca de meio ano depois do início, Christoph Wille se ofereceu para patrociná-lo e se tornou o líder da equipe ([Mike Krüger, 2008][kruger]). O primeiro analisador de C# foi uma contribuição de Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, volume 1, capítulo 16; em chinês).

Mais pessoas se juntaram, e o projeto passou a ser conduzido com a AlphaSierraPapa, uma empresa de Leoben, na Áustria. A equipe descreveu como o programa foi construído em um livro, *Dissecting a C# Application: Inside SharpDevelop*, de Christian Holm, Mike Krüger e Bernhard Spuida (2003).

O Visual Studio .NET saiu em fevereiro de 2002. As edições completas eram caras, e nem todos podiam comprar a edição acadêmica, então havia espaço para um IDE gratuito. O SharpDevelop se apoiava em outras ferramentas de código aberto da época, como NAnt, NUnit e NCover, e continuou popular para desenvolvimento orientado a testes depois que o Visual Studio já havia sido lançado (*.NET 传奇*, volume 1, capítulo 16).

Mike deixou o projeto em 2005, quando o trabalho da versão 1.1 para a 2.0 estava quase concluído. Daniel Grunwald, que entrou no desenvolvimento por volta dessa época ([Mike Krüger, 2008][kruger]), tornou-se mais tarde o líder técnico.

## MonoDevelop, uma linha separada {#monodevelop-a-separate-line}

No fim de 2003, Pedro Abelleira começou a mover o editor e o mecanismo de conclusão para o Gtk#, para que pudessem ser executados no Linux. Isso se tornou o MonoDevelop, que Todd Berman passou então a manter ([Miguel de Icaza, 2008][monodevelop]). Os dois IDEs se desenvolveram separadamente; Mike Krüger entrou no MonoDevelop em abril de 2007 ([Mike Krüger, 2008][kruger]).

A partir de 2008, o MonoDevelop também era o IDE que vinha com o Unity. Mais tarde, a Xamarin lançou o Xamarin Studio, que combinava o núcleo do MonoDevelop com os próprios suplementos de código fechado e oferecia suporte ao Windows e ao OS X, mas não ao Linux (*.NET 传奇*, volume 1, capítulo 16). Depois que a Microsoft comprou a Xamarin, o Xamarin Studio se tornou o Visual Studio para Mac ([Wikipedia][mdwiki]). No Unity 2018.1, o instalador para Mac incluía o Visual Studio para Mac em vez do MonoDevelop ([Jb Evain, 2018][evain]). O Visual Studio para Mac foi aposentado em 31 de agosto de 2024 (a nota no topo da mesma página).

O desenvolvimento no repositório do MonoDevelop da Microsoft no GitHub terminou com o commit de 29 de janeiro de 2020 ([Lex Li, 2020][mdend]). Apenas alguns commits de manutenção vieram em 2021, e o repositório está arquivado. O projeto comunitário [dotdevelop][dotdevelop] continua o MonoDevelop a partir desse último commit de desenvolvimento, com uma interface de usuário em GTK. O roteiro de 2023 dele planejava uma migração do GTK 2 para o GTK 3; essa issue ainda estava aberta em dezembro de 2026 ([dotdevelop #109][gtk3]).

Portanto, hoje há duas linhas separadas: o dotdevelop continua o MonoDevelop, e o [OpenDevelop](opendevelop.md) continua o SharpDevelop. A história inicial é compartilhada, mas cada uma se desenvolveu por conta própria durante muitos anos.

## Lançamentos {#releases}

O histórico do git começa em janeiro de 2005, quando o código estava no Subversion.

| Versão | Data | Principais mudanças |
|---|---|---|
| 2.0 | julho de 2006 | Cobertura de código, suporte a Boo, modelos ASP.NET |
| 2.1 | março de 2007 | Direcionamento a vários frameworks, FxCop, WiX, kit de ferramentas de recursos |
| 2.2 | junho de 2007 | Modelos melhores, SharpDevelop Reports 2.2 |
| 3.0 | fevereiro de 2009 | Conclusão para C# 3.0, F# e IronPython, um depurador reescrito, compilações paralelas |
| 3.1 | setembro de 2009 | Um criador de perfil; um designer de Windows Forms para IronPython |
| 3.2 | maio de 2010 | Suporte a IronRuby |
| 4.0 | janeiro de 2011 | Um novo workbench e editor de texto, ambos em WPF; suporte ao .NET 4.0; um suplemento do Git |
| 4.1 | setembro de 2011 | NuGet, modelos T4, visualizadores do depurador |
| 4.2 | maio de 2012 | Suporte ao .NET 4.5, ASP.NET MVC 3, análise de qualidade de código |
| 4.3 | março de 2013 | Bibliotecas portáteis, migrações do Entity Framework |
| 4.4 | dezembro de 2013 | Suporte ao .NET 4.5.1 |
| 5.0 | outubro de 2014 | Um novo mecanismo C# baseado no NRefactory 5; somente C# |
| 5.1 | abril de 2016 | Suporte a TypeScript, melhorias no designer do WPF |

O [registro de alterações][changes] lista todos os lançamentos.

Os commits no histórico do git por ano mostram quão ativo o projeto era:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## O que saiu dele {#what-came-out-of-it}

Várias partes do SharpDevelop são usadas muito além dele:

- **AvalonEdit**, o editor de texto WPF escrito pela equipe do SharpDevelop ([repositório][avalonedit]), foi adicionado ao SharpDevelop em novembro de 2008.
- **ILSpy**, o descompilador .NET, foi iniciado pela equipe em fevereiro de 2011, pouco depois do anúncio de que o .NET Reflector deixaria de ser gratuito ([Jeroen Wiert Pluimers, 2011][reflector]). O mecanismo descompilador dele entrou no SharpDevelop em abril de 2011. O Visual Studio 2017 15.6 usava o ILSpy para mostrar o código descompilado quando você vai para uma definição sem código-fonte ([notas de versão][vs156]). O ILSpy 11.0, em 12 de agosto de 2026, substituiu a interface de usuário em WPF por uma em Avalonia, que também é executada no Linux e no macOS ([notas de versão][ilspy11]).
- **NRefactory** analisava código C# no SharpDevelop e no MonoDevelop; desenvolvedores dos dois projetos trabalharam nele (*.NET 传奇*, volume 1, capítulo 16).

Nem tudo no workbench foi feito pela equipe. O **AvalonDock**, a biblioteca de encaixe do workbench em WPF, foi criado por Adolfo Marinucci, e o SharpDevelop mantinha uma cópia dele sob a licença do autor ([licença][avalondock-license]).

## A licença {#the-license}

O SharpDevelop estava inicialmente sob a GPL. Ele passou para a LGPL em 18 de dezembro de 2005 ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) e para a Licença MIT em 25 de janeiro de 2014 ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). O OpenDevelop também está sob a Licença MIT.

## O fim do desenvolvimento {#the-end-of-development}

A versão 5.1, em abril de 2016, foi o último lançamento. Em setembro de 2017, Daniel Grunwald [confirmou][end] que o projeto não estava mais sendo desenvolvido. O suporte a C# 7 e .NET Core teria exigido pelo menos duas pessoas-ano, demais para um projeto de passatempo. O código-fonte recebeu a tag `v5.1-archival` em outubro de 2019, e o [repositório][repo] foi arquivado em 16 de outubro de 2020.

A Licença MIT permite que qualquer pessoa altere e publique o código, mas não traz pessoas que tenham tempo para mantê-lo. As partes que tinham os próprios usuários e mantenedores, como o ILSpy e o AvalonEdit, seguiram em frente; o IDE como um todo parou.

## A equipe {#the-team}

O README da versão final cita:

- Mike Krüger, fundador
- Daniel Grunwald, líder técnico
- Matt Ward
- Siegfried Pammer
- David Srbecky, depurador
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, gerenciamento de projeto
- Bernhard Spuida

Muitas outras pessoas contribuíram; o [repositório][repo] tem o registro completo. O OpenDevelop mantém o histórico delas no git, e a licença conserva o aviso "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team" ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
