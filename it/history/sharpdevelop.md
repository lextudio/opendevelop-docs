# SharpDevelop, dal 2000 al 2019

## Un editor per un'anteprima di .NET {#an-editor-for-a-preview-of-net}

Mike Krüger avviò SharpDevelop, scritto anche #develop, l'11 settembre 2000, mentre provava la prima anteprima pubblica di .NET Framework 1.0. Non esisteva un IDE disponibile al pubblico, così Mike scrisse un editor in grado di eseguire il compilatore. Le prime versioni avevano già l'evidenziazione della sintassi, i modelli di codice, un esploratore di progetto e un menu degli strumenti configurabile ([Christoph Wille, "Happy Anniversary"][anniversary], [registro delle modifiche][changes]).

Mike scrisse in seguito che il progetto aveva ritardato di diversi anni la sua laurea. Circa sei mesi dopo l'avvio, Christoph Wille si offrì di sponsorizzarlo e divenne il responsabile del team ([Mike Krüger, 2008][kruger]). Il primo parser C# fu un contributo di Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, volume 1, capitolo 16; in cinese).

Si unirono altre persone, e il progetto fu gestito con AlphaSierraPapa, un'azienda di Leoben, in Austria. Il team descrisse com'era costruito il programma in un libro, *Dissecting a C# Application: Inside SharpDevelop*, di Christian Holm, Mike Krüger e Bernhard Spuida (2003).

Visual Studio .NET uscì nel febbraio 2002. Le edizioni complete erano costose e non tutti potevano acquistare l'edizione accademica, quindi c'era spazio per un IDE gratuito. SharpDevelop si basava su altri strumenti open source dell'epoca, come NAnt, NUnit e NCover, e rimase popolare per lo sviluppo guidato dai test anche dopo l'uscita di Visual Studio (*.NET 传奇*, volume 1, capitolo 16).

Mike lasciò il progetto nel 2005, quando il lavoro dalla 1.1 alla 2.0 era in gran parte concluso. Daniel Grunwald, che si era unito allo sviluppo in quel periodo ([Mike Krüger, 2008][kruger]), ne divenne poi il responsabile tecnico.

## MonoDevelop, una linea separata {#monodevelop-a-separate-line}

Alla fine del 2003, Pedro Abelleira iniziò a portare l'editor e il motore di completamento su Gtk#, in modo che potessero funzionare su Linux. Ne nacque MonoDevelop, di cui poi si occupò Todd Berman ([Miguel de Icaza, 2008][monodevelop]). I due IDE si svilupparono separatamente; Mike Krüger entrò in MonoDevelop nell'aprile 2007 ([Mike Krüger, 2008][kruger]).

Dal 2008, MonoDevelop fu anche l'IDE fornito con Unity. In seguito Xamarin pubblicò Xamarin Studio, che univa il nucleo di MonoDevelop a propri componenti aggiuntivi a codice chiuso e supportava Windows e OS X, ma non Linux (*.NET 传奇*, volume 1, capitolo 16). Dopo che Microsoft acquistò Xamarin, Xamarin Studio divenne Visual Studio per Mac ([Wikipedia][mdwiki]). In Unity 2018.1, il programma di installazione per Mac includeva Visual Studio per Mac invece di MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio per Mac fu ritirato il 31 agosto 2024 (la nota all'inizio della stessa pagina).

Lo sviluppo nel repository MonoDevelop di Microsoft su GitHub si concluse con il commit del 29 gennaio 2020 ([Lex Li, 2020][mdend]). Nel 2021 seguirono solo pochi commit di manutenzione, e il repository è archiviato. Il progetto della community [dotdevelop][dotdevelop] prosegue MonoDevelop a partire dall'ultimo commit di sviluppo, con un'interfaccia utente GTK. La sua roadmap del 2023 prevedeva il passaggio da GTK 2 a GTK 3; quella issue era ancora aperta a dicembre 2026 ([dotdevelop #109][gtk3]).

Oggi ci sono quindi due linee separate: dotdevelop prosegue MonoDevelop, e [OpenDevelop](opendevelop.md) prosegue SharpDevelop. La loro storia iniziale è comune, ma ciascuno si è sviluppato per conto proprio per molti anni.

## Release {#releases}

La cronologia git inizia nel gennaio 2005, quando il codice era in Subversion.

| Versione | Data | Principali novità |
|---|---|---|
| 2.0 | Luglio 2006 | Code coverage, supporto di Boo, modelli ASP.NET |
| 2.1 | Marzo 2007 | Destinazione a più framework, FxCop, WiX, strumenti per le risorse |
| 2.2 | Giugno 2007 | Modelli migliori, SharpDevelop Reports 2.2 |
| 3.0 | Febbraio 2009 | Completamento di C# 3.0, F# e IronPython, un debugger riscritto, compilazioni in parallelo |
| 3.1 | Settembre 2009 | Un profiler; un designer Windows Forms per IronPython |
| 3.2 | Maggio 2010 | Supporto di IronRuby |
| 4.0 | Gennaio 2011 | Un nuovo workbench e un nuovo editor di testo, entrambi in WPF; supporto di .NET 4.0; un componente aggiuntivo Git |
| 4.1 | Settembre 2011 | NuGet, modelli T4, visualizzatori del debugger |
| 4.2 | Maggio 2012 | Supporto di .NET 4.5, ASP.NET MVC 3, analisi della qualità del codice |
| 4.3 | Marzo 2013 | Librerie portabili, migrazioni di Entity Framework |
| 4.4 | Dicembre 2013 | Supporto di .NET 4.5.1 |
| 5.0 | Ottobre 2014 | Un nuovo motore C# basato su NRefactory 5; solo C# |
| 5.1 | Aprile 2016 | Supporto di TypeScript, miglioramenti al designer WPF |

Il [registro delle modifiche][changes] elenca tutte le release.

I commit nella cronologia git per anno mostrano quanto fosse attivo il progetto:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Che cosa ne è nato {#what-came-out-of-it}

Diverse parti di SharpDevelop sono usate ben oltre il progetto:

- **AvalonEdit**, l'editor di testo WPF scritto dal team di SharpDevelop ([repository][avalonedit]), fu aggiunto a SharpDevelop nel novembre 2008.
- **ILSpy**, il decompilatore .NET, fu avviato dal team nel febbraio 2011, poco dopo l'annuncio che .NET Reflector non sarebbe più stato gratuito ([Jeroen Wiert Pluimers, 2011][reflector]). Il suo motore di decompilazione entrò in SharpDevelop nell'aprile 2011. Visual Studio 2017 15.6 usava ILSpy per mostrare il codice sorgente decompilato quando si va a una definizione priva di sorgente ([note di rilascio][vs156]). ILSpy 11.0, il 12 agosto 2026, ha sostituito la sua interfaccia utente WPF con una in Avalonia, che funziona anche su Linux e macOS ([note di rilascio][ilspy11]).
- **NRefactory** analizzava il codice C# in SharpDevelop e in MonoDevelop; vi lavoravano gli sviluppatori di entrambi i progetti (*.NET 传奇*, volume 1, capitolo 16).

Non tutto nel workbench fu realizzato dal team. **AvalonDock**, la libreria di ancoraggio del workbench WPF, fu creata da Adolfo Marinucci, e SharpDevelop ne conservava una copia con la sua licenza ([licenza][avalondock-license]).

## La licenza {#the-license}

SharpDevelop fu inizialmente distribuito con la GPL. Passò alla LGPL il 18 dicembre 2005 ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) e alla licenza MIT il 25 gennaio 2014 ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). Anche OpenDevelop è distribuito con la licenza MIT.

## La fine dello sviluppo {#the-end-of-development}

La versione 5.1, nell'aprile 2016, fu l'ultima release. Nel settembre 2017 Daniel Grunwald [confermò][end] che il progetto non veniva più sviluppato. Il supporto di C# 7 e .NET Core avrebbe richiesto almeno due anni-persona, troppo per un progetto amatoriale. Il codice sorgente fu contrassegnato con il tag `v5.1-archival` nell'ottobre 2019, e il [repository][repo] fu archiviato il 16 ottobre 2020.

La licenza MIT permette a chiunque di modificare e pubblicare il codice, ma non porta persone che abbiano il tempo di mantenerlo. Le parti che avevano utenti e manutentori propri, come ILSpy e AvalonEdit, sono andate avanti; l'IDE nel suo insieme si è fermato.

## Il team {#the-team}

Il README della versione finale nomina:

- Mike Krüger, fondatore
- Daniel Grunwald, responsabile tecnico
- Matt Ward
- Siegfried Pammer
- David Srbecky, debugger
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, gestione del progetto
- Bernhard Spuida

Molte altre persone hanno contribuito; il [repository][repo] ne conserva l'elenco completo. OpenDevelop mantiene la loro cronologia in git, e la sua licenza conserva la nota "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team" ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
