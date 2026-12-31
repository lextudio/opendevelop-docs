# SharpDevelop 2000–2019

## Editori .NETin esiversiolle {#an-editor-for-a-preview-of-net}

Mike Krüger aloitti SharpDevelopin, josta käytetään myös kirjoitusasua #develop, 11. syyskuuta 2000 kokeillessaan .NET Framework 1.0:n ensimmäistä julkista esiversiota. Sille ei ollut saatavilla IDE:tä, joten Mike kirjoitti editorin, joka osasi suorittaa kääntäjän. Jo ensimmäisissä versioissa oli syntaksikorostus, koodimallit, projektiselain ja määritettävä työkaluvalikko ([Christoph Wille, "Happy Anniversary"][anniversary], [muutosloki][changes]).

Mike kirjoitti myöhemmin, että projekti viivästytti hänen yliopistotutkintoaan usealla vuodella. Noin puoli vuotta aloituksen jälkeen Christoph Wille tarjoutui sponsoroimaan sitä, ja hänestä tuli tiimin johtaja ([Mike Krüger, 2008][kruger]). Ensimmäisen C#-jäsentimen toimitti Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, osa 1, luku 16; kiinaksi).

Lisää ihmisiä liittyi mukaan, ja projektia vietiin eteenpäin AlphaSierraPapan, itävaltalaisen Leobenissa toimivan yrityksen, kanssa. Tiimi kuvasi ohjelman rakentamisen kirjassa *Dissecting a C# Application: Inside SharpDevelop*, jonka kirjoittivat Christian Holm, Mike Krüger ja Bernhard Spuida (2003).

Visual Studio .NET ilmestyi helmikuussa 2002. Sen täydet versiot olivat kalliita, eivätkä kaikki voineet ostaa opiskelijaversiota, joten ilmaiselle IDE:lle oli paikkansa. SharpDevelop rakentui ajan muiden avoimen lähdekoodin työkalujen, kuten NAntin, NUnitin ja NCoverin, varaan ja pysyi suosittuna testivetoisessa kehityksessä senkin jälkeen, kun Visual Studio oli julkaistu (*.NET 传奇*, osa 1, luku 16).

Mike jätti projektin vuonna 2005, kun työ versiosta 1.1 versioon 2.0 oli pääosin tehty. Daniel Grunwald, joka liittyi kehitykseen noihin aikoihin ([Mike Krüger, 2008][kruger]), tuli myöhemmin tekniseksi johtajaksi.

## MonoDevelop, erillinen linja {#monodevelop-a-separate-line}

Vuoden 2003 lopulla Pedro Abelleira alkoi siirtää editoria ja täydennysmoottoria Gtk#:lle, jotta ne toimisivat Linuxissa. Siitä tuli MonoDevelop, jota sitten ylläpiti Todd Berman ([Miguel de Icaza, 2008][monodevelop]). Kaksi IDE:tä kehittyivät erikseen; Mike Krüger liittyi MonoDevelopiin huhtikuussa 2007 ([Mike Krüger, 2008][kruger]).

Vuodesta 2008 MonoDevelop oli myös Unityn mukana tullut IDE. Xamarin julkaisi myöhemmin Xamarin Studion, joka yhdisti MonoDevelopin ytimen sen omiin suljetun lähdekoodin apuohjelmiin ja tuki Windowsia ja OS X:ää mutta ei Linuxia (*.NET 传奇*, osa 1, luku 16). Kun Microsoft oli ostanut Xamarinin, Xamarin Studiosta tuli Visual Studio for Mac ([Wikipedia][mdwiki]). Unity 2018.1:ssä Mac-asennusohjelmassa oli MonoDevelopin sijasta Visual Studio for Mac ([Jb Evain, 2018][evain]). Visual Studio for Mac lopetettiin 31. elokuuta 2024 (saman sivun yläosan huomautus).

Kehitys Microsoftin MonoDevelop-säilössä GitHubissa päättyi 29. tammikuuta 2020 tehtyyn commitiin ([Lex Li, 2020][mdend]). Vuonna 2021 tehtiin vain muutama ylläpitocommit, ja säilö on arkistoitu. Yhteisön projekti [dotdevelop][dotdevelop] jatkaa MonoDevelopia tuosta viimeisestä kehityscommitista GTK-käyttöliittymällä. Sen vuoden 2023 tiekartassa suunniteltiin siirtymistä GTK 2:sta GTK 3:een; asia oli yhä avoinna joulukuussa 2026 ([dotdevelop #109][gtk3]).

Nykyään on siis kaksi erillistä linjaa: dotdevelop jatkaa MonoDevelopia, ja [OpenDevelop](opendevelop.md) jatkaa SharpDevelopia. Niiden varhaishistoria on yhteinen, mutta kumpikin on kehittynyt omillaan monta vuotta.

## Julkaisut {#releases}

Git-historia alkaa tammikuussa 2005, jolloin koodi oli Subversionissa.

| Versio | Päivämäärä | Tärkeimmät muutokset |
|---|---|---|
| 2.0 | heinäkuu 2006 | Koodikattavuus, Boo-tuki, ASP.NET-mallit |
| 2.1 | maaliskuu 2007 | Useiden kehysten kohdistaminen, FxCop, WiX, resurssityökalut |
| 2.2 | kesäkuu 2007 | Paremmat mallit, SharpDevelop Reports 2.2 |
| 3.0 | helmikuu 2009 | C# 3.0 -täydennys, F# ja IronPython, uudelleen kirjoitettu virheenkorjain, rinnakkaiset koonnit |
| 3.1 | syyskuu 2009 | Profiloija; Windows Forms -suunnittelija IronPythonille |
| 3.2 | toukokuu 2010 | IronRuby-tuki |
| 4.0 | tammikuu 2011 | Uusi työympäristö ja tekstieditori, molemmat WPF:llä; .NET 4.0 -tuki; Git-apuohjelma |
| 4.1 | syyskuu 2011 | NuGet, T4-mallit, virheenkorjaimen visualisoijat |
| 4.2 | toukokuu 2012 | .NET 4.5 -tuki, ASP.NET MVC 3, koodin laadun analyysi |
| 4.3 | maaliskuu 2013 | Siirrettävät kirjastot, Entity Frameworkin siirrot |
| 4.4 | joulukuu 2013 | .NET 4.5.1 -tuki |
| 5.0 | lokakuu 2014 | Uusi NRefactory 5:een perustuva C#-moottori; vain C# |
| 5.1 | huhtikuu 2016 | TypeScript-tuki, WPF-suunnittelijan parannuksia |

[Muutosloki][changes] luettelee kaikki julkaisut.

Git-historian commitien määrä vuodessa näyttää, miten aktiivinen projekti oli:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Mitä siitä syntyi {#what-came-out-of-it}

Useita SharpDevelopin osia käytetään paljon sen ulkopuolellakin:

- **AvalonEdit**, SharpDevelop-tiimin kirjoittama WPF-tekstieditori ([säilö][avalonedit]), lisättiin SharpDevelopiin marraskuussa 2008.
- **ILSpyn**, .NET-takaisinkääntäjän, tiimi aloitti helmikuussa 2011, pian sen jälkeen, kun ilmoitettiin, ettei .NET Reflector olisi enää ilmainen ([Jeroen Wiert Pluimers, 2011][reflector]). Sen takaisinkääntäjän moottori lisättiin SharpDevelopiin huhtikuussa 2011. Visual Studio 2017 15.6 näytti ILSpyn avulla takaisinkäännetyn lähdekoodin, kun siirryit määritelmään, jolla ei ollut lähdekoodia ([julkaisutiedote][vs156]). ILSpy 11.0 korvasi 12. elokuuta 2026 WPF-käyttöliittymänsä Avalonialla, joka toimii myös Linuxissa ja macOS:ssä ([julkaisutiedote][ilspy11]).
- **NRefactory** analysoi C#-koodia SharpDevelopissa ja MonoDevelopissa; kummankin projektin kehittäjät työskentelivät sen parissa (*.NET 传奇*, osa 1, luku 16).

Kaikkea työympäristössä ei tehnyt tiimi. **AvalonDockin**, WPF-työympäristön telakointikirjaston, loi Adolfo Marinucci, ja SharpDevelop piti siitä kopiota hänen lisenssillään ([lisenssi][avalondock-license]).

## Lisenssi {#the-license}

SharpDevelop oli aluksi GPL-lisenssin alainen. Se vaihtui LGPL:ään 18. joulukuuta 2005 ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) ja MIT-lisenssiin 25. tammikuuta 2014 ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). Myös OpenDevelop on MIT-lisenssin alainen.

## Kehityksen loppu {#the-end-of-development}

Huhtikuussa 2016 julkaistu versio 5.1 oli viimeinen julkaisu. Syyskuussa 2017 Daniel Grunwald [vahvisti][end], ettei projektia enää kehitetty. C# 7:n ja .NET Coren tuki olisi vaatinut vähintään kaksi henkilötyövuotta, liikaa harrasteprojektille. Lähdekoodi merkittiin tagilla `v5.1-archival` lokakuussa 2019, ja [säilö][repo] arkistoitiin 16. lokakuuta 2020.

MIT-lisenssin ansiosta kuka tahansa voi muuttaa ja julkaista koodia, mutta se ei tuo ihmisiä, joilla on aikaa ylläpitää sitä. Osat, joilla oli omat käyttäjänsä ja ylläpitäjänsä, kuten ILSpy ja AvalonEdit, jatkoivat; IDE kokonaisuutena pysähtyi.

## Tiimi {#the-team}

Viimeisen version README nimeää:

- Mike Krüger, perustaja
- Daniel Grunwald, tekninen johtaja
- Matt Ward
- Siegfried Pammer
- David Srbecky, virheenkorjain
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, projektinhallinta
- Bernhard Spuida

Monet muutkin osallistuivat; [säilössä][repo] on täydellinen kirjanpito. OpenDevelop säilyttää heidän historiansa gitissä, ja sen lisenssi säilyttää ilmoituksen "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team" ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
