# SharpDevelop, 2000 til 2019

## Et redigeringsprogram for en forhåndsversjon av .NET {#an-editor-for-a-preview-of-net}

Mike Krüger startet SharpDevelop, også skrevet #develop, 11. september 2000, mens han prøvde den første offentlige forhåndsversjonen av .NET Framework 1.0. Det fantes ingen IDE for den som folk kunne få tak i, så Mike skrev et redigeringsprogram som kunne kjøre kompilatoren. De første versjonene hadde allerede syntaksutheving, kodemaler, en prosjektutforsker og en konfigurerbar verktøymeny ([Christoph Wille, «Happy Anniversary»][anniversary], [endringslogg][changes]).

Mike skrev senere at prosjektet forsinket universitetsgraden hans med flere år. Omtrent et halvt år etter starten tilbød Christoph Wille seg å sponse det og ble leder for teamet ([Mike Krüger, 2008][kruger]). Den første C#-parseren ble bidratt av Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, bind 1, kapittel 16; på kinesisk).

Flere ble med, og prosjektet ble drevet sammen med AlphaSierraPapa, et selskap i Leoben i Østerrike. Teamet beskrev hvordan programmet var bygget, i boken *Dissecting a C# Application: Inside SharpDevelop* av Christian Holm, Mike Krüger og Bernhard Spuida (2003).

Visual Studio .NET kom ut i februar 2002. De fullstendige utgavene var dyre, og ikke alle kunne kjøpe den akademiske utgaven, så en gratis IDE hadde en plass. SharpDevelop bygget på andre verktøy med åpen kildekode fra den tiden, for eksempel NAnt, NUnit og NCover, og forble populær for testdrevet utvikling etter at Visual Studio var lansert (*.NET 传奇*, bind 1, kapittel 16).

Mike forlot prosjektet i 2005, da arbeidet fra 1.1 til 2.0 var stort sett ferdig. Daniel Grunwald, som ble med i utviklingen omtrent på den tiden ([Mike Krüger, 2008][kruger]), ble senere teknisk leder.

## MonoDevelop, en egen linje {#monodevelop-a-separate-line}

Sent i 2003 begynte Pedro Abelleira å flytte redigeringsprogrammet og fullføringsmotoren til Gtk#, slik at de kunne kjøre på Linux. Det ble til MonoDevelop, som Todd Berman deretter vedlikeholdt ([Miguel de Icaza, 2008][monodevelop]). De to IDE-ene utviklet seg hver for seg; Mike Krüger ble med i MonoDevelop i april 2007 ([Mike Krüger, 2008][kruger]).

Fra 2008 var MonoDevelop også IDE-en som fulgte med Unity. Xamarin ga senere ut Xamarin Studio, som kombinerte MonoDevelop-kjernen med egne tillegg med lukket kildekode og støttet Windows og OS X, men ikke Linux (*.NET 传奇*, bind 1, kapittel 16). Etter at Microsoft kjøpte Xamarin, ble Xamarin Studio til Visual Studio for Mac ([Wikipedia][mdwiki]). I Unity 2018.1 inneholdt installasjonsprogrammet for Mac Visual Studio for Mac i stedet for MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio for Mac ble lagt ned 31. august 2024 (merknaden øverst på samme side).

Utviklingen i Microsofts MonoDevelop-repositorium på GitHub tok slutt med innsjekkingen 29. januar 2020 ([Lex Li, 2020][mdend]). Bare noen få vedlikeholdsinnsjekkinger fulgte i 2021, og repositoriet er arkivert. Fellesskapsprosjektet [dotdevelop][dotdevelop] viderefører MonoDevelop fra den siste utviklingsinnsjekkingen, med et GTK-brukergrensesnitt. Veikartet fra 2023 planla en overgang fra GTK 2 til GTK 3; den saken var fortsatt åpen i desember 2026 ([dotdevelop #109][gtk3]).

Det finnes altså to separate linjer i dag: dotdevelop viderefører MonoDevelop, og [OpenDevelop](opendevelop.md) viderefører SharpDevelop. Den tidlige historien er felles, men hver av dem har utviklet seg for seg i mange år.

## Utgivelser {#releases}

Git-historikken begynner i januar 2005, da koden lå i Subversion.

| Versjon | Dato | Viktigste endringer |
|---|---|---|
| 2.0 | Juli 2006 | Kodedekning, Boo-støtte, ASP.NET-maler |
| 2.1 | Mars 2007 | Målretting mot flere rammeverk, FxCop, WiX, ressursverktøysett |
| 2.2 | Juni 2007 | Bedre maler, SharpDevelop Reports 2.2 |
| 3.0 | Februar 2009 | Fullføring for C# 3.0, F# og IronPython, en omskrevet feilsøker, parallelle bygg |
| 3.1 | September 2009 | En profiler; en Windows Forms-designer for IronPython |
| 3.2 | Mai 2010 | Støtte for IronRuby |
| 4.0 | Januar 2011 | En ny arbeidsbenk og et nytt tekstredigeringsprogram, begge i WPF; støtte for .NET 4.0; et Git-tillegg |
| 4.1 | September 2011 | NuGet, T4-maler, visualiseringer i feilsøkeren |
| 4.2 | Mai 2012 | Støtte for .NET 4.5, ASP.NET MVC 3, analyse av kodekvalitet |
| 4.3 | Mars 2013 | Portable biblioteker, migreringer i Entity Framework |
| 4.4 | Desember 2013 | Støtte for .NET 4.5.1 |
| 5.0 | Oktober 2014 | En ny C#-motor basert på NRefactory 5; bare C# |
| 5.1 | April 2016 | Støtte for TypeScript, forbedringer i WPF-designeren |

[Endringsloggen][changes] lister opp alle utgivelser.

Innsjekkinger i git-historikken per år viser hvor aktivt prosjektet var:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Hva det ble til {#what-came-out-of-it}

Flere deler av SharpDevelop brukes langt utover prosjektet selv:

- **AvalonEdit**, tekstredigeringsprogrammet for WPF skrevet av SharpDevelop-teamet ([repositoriet][avalonedit]), ble lagt til i SharpDevelop i november 2008.
- **ILSpy**, .NET-dekompilatoren, ble startet av teamet i februar 2011, kort etter kunngjøringen om at .NET Reflector ikke lenger skulle være gratis ([Jeroen Wiert Pluimers, 2011][reflector]). Dekompilatormotoren kom inn i SharpDevelop i april 2011. Visual Studio 2017 15.6 brukte ILSpy til å vise dekompilert kildekode når du går til en definisjon uten kildekode ([utgivelsesmerknader][vs156]). ILSpy 11.0, 12. august 2026, erstattet WPF-brukergrensesnittet med ett i Avalonia, som også kjører på Linux og macOS ([utgivelsesmerknader][ilspy11]).
- **NRefactory** analyserte C#-kode i SharpDevelop og i MonoDevelop; utviklere fra begge prosjektene arbeidet med det (*.NET 传奇*, bind 1, kapittel 16).

Ikke alt i arbeidsbenken ble laget av teamet. **AvalonDock**, forankringsbiblioteket i WPF-arbeidsbenken, ble laget av Adolfo Marinucci, og SharpDevelop hadde en kopi av det under Marinuccis lisens ([lisensen][avalondock-license]).

## Lisensen {#the-license}

SharpDevelop var først under GPL. Det gikk over til LGPL 18. desember 2005 ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)) og til MIT License 25. januar 2014 ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). OpenDevelop er også under MIT License.

## Slutten på utviklingen {#the-end-of-development}

Versjon 5.1, i april 2016, var den siste utgivelsen. I september 2017 [bekreftet][end] Daniel Grunwald at prosjektet ikke lenger ble utviklet. Støtte for C# 7 og .NET Core ville ha krevd minst to årsverk, for mye for et hobbyprosjekt. Kildekoden ble merket med taggen `v5.1-archival` i oktober 2019, og [repositoriet][repo] ble arkivert 16. oktober 2020.

MIT License lar hvem som helst endre og publisere koden, men den skaffer ikke folk som har tid til å vedlikeholde den. Delene som hadde egne brukere og vedlikeholdere, for eksempel ILSpy og AvalonEdit, fortsatte; IDE-en som helhet stoppet.

## Teamet {#the-team}

README-filen i den siste versjonen nevner:

- Mike Krüger, grunnlegger
- Daniel Grunwald, teknisk leder
- Matt Ward
- Siegfried Pammer
- David Srbecky, feilsøkeren
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, prosjektledelse
- Bernhard Spuida

Mange flere bidro; [repositoriet][repo] har den fullstendige oversikten. OpenDevelop beholder historien deres i git, og lisensen beholder merknaden «Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team» ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
