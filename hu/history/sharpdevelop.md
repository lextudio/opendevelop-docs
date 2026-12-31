# SharpDevelop, 2000–2019

## Szerkesztő egy .NET-előzeteshez {#an-editor-for-a-preview-of-net}

Mike Krüger 2000. szeptember 11-én indította el a SharpDevelopot (#develop alakban is írják), miközben a .NET Framework 1.0 első nyilvános előzetes verzióját próbálgatta. Nem volt hozzá beszerezhető IDE, ezért Mike írt egy szerkesztőt, amely futtatni tudta a fordítót. Már az első verziókban volt szintaxiskiemelés, kódsablon, projektkezelő és testre szabható eszközmenü ([Christoph Wille, „Happy Anniversary”][anniversary], [változásnapló][changes]).

Mike később azt írta, hogy a projekt több évvel késleltette az egyetemi diplomáját. Körülbelül fél évvel az indulás után Christoph Wille felajánlotta, hogy szponzorálja, és a csapat vezetője lett ([Mike Krüger, 2008][kruger]). Az első C#-elemzőt Andrea Krüger készítette (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, 1. kötet, 16. fejezet; kínai nyelven).

Egyre többen csatlakoztak, és a projektet az AlphaSierraPapa, egy ausztriai, leobeni cég közreműködésével vitték. A csapat egy könyvben írta le, hogyan épült a program: *Dissecting a C# Application: Inside SharpDevelop*, Christian Holm, Mike Krüger és Bernhard Spuida (2003).

A Visual Studio .NET 2002 februárjában jelent meg. A teljes kiadásai drágák voltak, és az oktatási kiadást sem mindenki vehette meg, így volt helye egy ingyenes IDE-nek. A SharpDevelop a kor más nyílt forráskódú eszközeire épült, például a NAnt, az NUnit és az NCover eszközre, és a Visual Studio megjelenése után is népszerű maradt a tesztvezérelt fejlesztéshez (*.NET 传奇*, 1. kötet, 16. fejezet).

Mike 2005-ben hagyta el a projektet, amikor az 1.1-ről a 2.0-ra vezető munka nagy része már elkészült. Daniel Grunwald, aki nagyjából ekkor kapcsolódott be a fejlesztésbe ([Mike Krüger, 2008][kruger]), később a műszaki vezető lett.

## MonoDevelop, külön vonal {#monodevelop-a-separate-line}

2003 végén Pedro Abelleira elkezdte átvinni a szerkesztőt és a kódkiegészítő motort Gtk#-ra, hogy Linuxon is futhassanak. Ebből lett a MonoDevelop, amelyet ezután Todd Berman tartott karban ([Miguel de Icaza, 2008][monodevelop]). A két IDE külön fejlődött; Mike Krüger 2007 áprilisában csatlakozott a MonoDevelophoz ([Mike Krüger, 2008][kruger]).

2008-tól a MonoDevelop volt a Unityvel szállított IDE is. A Xamarin később kiadta a Xamarin Studiót, amely a MonoDevelop magját saját zárt forráskódú kiegészítőivel egyesítette, és a Windowst és az OS X-et támogatta, a Linuxot nem (*.NET 传奇*, 1. kötet, 16. fejezet). Miután a Microsoft megvette a Xamarint, a Xamarin Studióból Visual Studio for Mac lett ([Wikipédia][mdwiki]). A Unity 2018.1 Mac-telepítője a MonoDevelop helyett a Visual Studio for Macet tartalmazta ([Jb Evain, 2018][evain]). A Visual Studio for Macet 2024. augusztus 31-én vezették ki (lásd ugyanazon lap tetején a megjegyzést).

A fejlesztés a Microsoft GitHubon lévő MonoDevelop-tárházában a 2020. január 29-i commit-tal ért véget ([Lex Li, 2020][mdend]). 2021-ben csak néhány karbantartó commit következett, és a tárházat archiválták. A [dotdevelop][dotdevelop] közösségi projekt ettől az utolsó fejlesztési committól folytatja a MonoDevelopot, GTK-s felhasználói felülettel. A 2023-as ütemterve a GTK 2-ről GTK 3-ra való áttérést tervezte; ez a feladat 2026 decemberében még nyitott volt ([dotdevelop #109][gtk3]).

Ma tehát két külön vonal létezik: a dotdevelop a MonoDevelopot, az [OpenDevelop](opendevelop.md) pedig a SharpDevelopot folytatja. A korai történetük közös, de mindkettő sok éven át önállóan fejlődött.

## Kiadások {#releases}

A Git-előzmények 2005 januárjában kezdődnek, amikor a kód még Subversionben volt.

| Verzió | Dátum | Főbb változások |
|---|---|---|
| 2.0 | 2006. július | Kódlefedettség, Boo-támogatás, ASP.NET-sablonok |
| 2.1 | 2007. március | Több keretrendszer megcélzása, FxCop, WiX, erőforrás-eszközkészlet |
| 2.2 | 2007. június | Jobb sablonok, SharpDevelop Reports 2.2 |
| 3.0 | 2009. február | C# 3.0 kódkiegészítés, F# és IronPython, újraírt hibakereső, párhuzamos összeállítások |
| 3.1 | 2009. szeptember | Teljesítményprofilozó; Windows Forms-tervező IronPythonhoz |
| 3.2 | 2010. május | IronRuby-támogatás |
| 4.0 | 2011. január | Új munkaterület és szövegszerkesztő, mindkettő WPF-ben; .NET 4.0 támogatása; Git-kiegészítő |
| 4.1 | 2011. szeptember | NuGet, T4-sablonok, hibakeresési vizualizálók |
| 4.2 | 2012. május | .NET 4.5 támogatása, ASP.NET MVC 3, kódminőség-elemzés |
| 4.3 | 2013. március | Hordozható kódtárak, Entity Framework-migrációk |
| 4.4 | 2013. december | .NET 4.5.1 támogatása |
| 5.0 | 2014. október | Új, NRefactory 5-re épülő C#-motor; csak C# |
| 5.1 | 2016. április | TypeScript-támogatás, a WPF-tervező fejlesztései |

A [változásnapló][changes] minden kiadást felsorol.

A Git-előzményekben évente megjelenő commitok megmutatják, mennyire volt aktív a projekt:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Mi lett belőle {#what-came-out-of-it}

A SharpDevelop több részét messze rajta túl is használják:

- Az **AvalonEditet**, a SharpDevelop csapata által írt WPF-es szövegszerkesztőt ([tárház][avalonedit]) 2008 novemberében adták hozzá a SharpDevelophoz.
- Az **ILSpyt**, a .NET-visszafejtőt a csapat 2011 februárjában indította el, nem sokkal azután, hogy bejelentették, hogy a .NET Reflector többé nem lesz ingyenes ([Jeroen Wiert Pluimers, 2011][reflector]). A visszafejtőmotorja 2011 áprilisában került be a SharpDevelopba. A Visual Studio 2017 15.6 az ILSpyt használta a visszafejtett forrás megjelenítésére, amikor forrás nélküli definícióra ugrott ([kiadási megjegyzések][vs156]). Az ILSpy 11.0 2026. augusztus 12-én a WPF-es felhasználói felületét Avalonia-alapúra cserélte, amely Linuxon és macOS-en is fut ([kiadási megjegyzések][ilspy11]).
- Az **NRefactory** C#-kódot elemzett a SharpDevelopban és a MonoDevelopban; mindkét projekt fejlesztői dolgoztak rajta (*.NET 传奇*, 1. kötet, 16. fejezet).

A munkaterületen nem mindent a csapat készített. Az **AvalonDockot**, a WPF-es munkaterület dokkolókönyvtárát Adolfo Marinucci készítette, és a SharpDevelop az ő licence alatt tartotta a saját példányát ([licenc][avalondock-license]).

## A licenc {#the-license}

A SharpDevelop eleinte GPL-licencű volt. 2005. december 18-án LGPL-re váltott ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)), 2014. január 25-én pedig MIT-licencre ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). Az OpenDevelop is MIT-licenc alatt áll.

## A fejlesztés vége {#the-end-of-development}

A 2016. áprilisi 5.1-es verzió volt az utolsó kiadás. 2017 szeptemberében Daniel Grunwald [megerősítette][end], hogy a projektet már nem fejlesztik. A C# 7 és a .NET Core támogatása legalább két emberévet igényelt volna, ami hobbiprojekthez túl sok. A forráskód 2019 októberében `v5.1-archival` címkét kapott, a [tárházat][repo] pedig 2020. október 16-án archiválták.

Az MIT-licenc bárkinek megengedi a kód módosítását és közzétételét, de nem hoz olyan embereket, akiknek van idejük karbantartani. A saját felhasználókkal és karbantartókkal rendelkező részek, például az ILSpy és az AvalonEdit, továbbéltek; az IDE egésze megállt.

## A csapat {#the-team}

Az utolsó verzió README-fájlja a következőket nevezi meg:

- Mike Krüger, alapító
- Daniel Grunwald, műszaki vezető
- Matt Ward
- Siegfried Pammer
- David Srbecky, hibakereső
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, projektvezetés
- Bernhard Spuida

Még sokan mások is közreműködtek; a teljes nyilvántartás a [tárházban][repo] található. Az OpenDevelop Gitben megőrzi az előzményeiket, a licence pedig megtartja a „Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team” megjegyzést ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
