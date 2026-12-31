# SharpDevelop, de 2000 à 2019

## Un éditeur pour une préversion de .NET {#an-editor-for-a-preview-of-net}

Mike Krüger a lancé SharpDevelop, aussi écrit #develop, le 11 septembre 2000, en essayant la première préversion publique du .NET Framework 1.0. Il n'existait aucun IDE pour elle que l'on puisse se procurer ; Mike a donc écrit un éditeur capable de lancer le compilateur. Les premières versions avaient déjà la coloration syntaxique, les modèles de code, un explorateur de projet et un menu d'outils configurable ([Christoph Wille, « Happy Anniversary »][anniversary], [journal des modifications][changes]).

Mike a écrit plus tard que le projet avait retardé son diplôme universitaire de plusieurs années. Environ six mois après le début, Christoph Wille a proposé de le parrainer et est devenu le chef de l'équipe ([Mike Krüger, 2008][kruger]). Le premier analyseur C# a été apporté par Andrea Krüger (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, volume 1, chapitre 16 ; en chinois).

D'autres personnes se sont jointes, et le projet a été mené avec AlphaSierraPapa, une société de Leoben, en Autriche. L'équipe a décrit la construction du programme dans un livre, *Dissecting a C# Application: Inside SharpDevelop*, de Christian Holm, Mike Krüger et Bernhard Spuida (2003).

Visual Studio .NET est sorti en février 2002. Ses éditions complètes étaient chères, et tout le monde ne pouvait pas acheter l'édition académique ; un IDE gratuit avait donc sa place. SharpDevelop s'appuyait sur d'autres outils open source de l'époque, comme NAnt, NUnit et NCover, et est resté populaire pour le développement piloté par les tests après la sortie de Visual Studio (*.NET 传奇*, volume 1, chapitre 16).

Mike a quitté le projet en 2005, alors que le travail de la 1.1 à la 2.0 était presque terminé. Daniel Grunwald, qui a rejoint le développement à peu près à cette époque ([Mike Krüger, 2008][kruger]), est devenu plus tard le responsable technique.

## MonoDevelop, une lignée distincte {#monodevelop-a-separate-line}

Fin 2003, Pedro Abelleira a commencé à migrer l'éditeur et le moteur de complétion vers Gtk#, pour qu'ils puissent fonctionner sous Linux. C'est devenu MonoDevelop, que Todd Berman a ensuite maintenu ([Miguel de Icaza, 2008][monodevelop]). Les deux IDE ont évolué séparément ; Mike Krüger a rejoint MonoDevelop en avril 2007 ([Mike Krüger, 2008][kruger]).

À partir de 2008, MonoDevelop a aussi été l'IDE livré avec Unity. Xamarin a ensuite publié Xamarin Studio, qui combinait le cœur de MonoDevelop avec ses propres add-ins à code source fermé et prenait en charge Windows et OS X, mais pas Linux (*.NET 传奇*, volume 1, chapitre 16). Après le rachat de Xamarin par Microsoft, Xamarin Studio est devenu Visual Studio pour Mac ([Wikipedia][mdwiki]). Dans Unity 2018.1, le programme d'installation pour Mac incluait Visual Studio pour Mac au lieu de MonoDevelop ([Jb Evain, 2018][evain]). Visual Studio pour Mac a été retiré le 31 août 2024 (la note en tête de la même page).

Le développement dans le dépôt MonoDevelop de Microsoft sur GitHub s'est terminé avec le commit du 29 janvier 2020 ([Lex Li, 2020][mdend]). Seuls quelques commits de maintenance ont suivi en 2021, et le dépôt est archivé. Le projet communautaire [dotdevelop][dotdevelop] poursuit MonoDevelop à partir de ce dernier commit de développement, avec une interface utilisateur GTK. Sa feuille de route de 2023 prévoyait de passer de GTK 2 à GTK 3 ; cette issue était toujours ouverte en décembre 2026 ([dotdevelop #109][gtk3]).

Il existe donc aujourd'hui deux lignées distinctes : dotdevelop poursuit MonoDevelop, et [OpenDevelop](opendevelop.md) poursuit SharpDevelop. Leurs débuts sont communs, mais chacune a évolué de son côté pendant de nombreuses années.

## Versions {#releases}

L'historique git commence en janvier 2005, quand le code était dans Subversion.

| Version | Date | Principaux changements |
|---|---|---|
| 2.0 | Juillet 2006 | Couverture de code, prise en charge de Boo, modèles ASP.NET |
| 2.1 | Mars 2007 | Ciblage de plusieurs frameworks, FxCop, WiX, boîte à outils de ressources |
| 2.2 | Juin 2007 | Meilleurs modèles, SharpDevelop Reports 2.2 |
| 3.0 | Février 2009 | Complétion C# 3.0, F# et IronPython, un débogueur réécrit, générations parallèles |
| 3.1 | Septembre 2009 | Un profileur ; un concepteur Windows Forms pour IronPython |
| 3.2 | Mai 2010 | Prise en charge d'IronRuby |
| 4.0 | Janvier 2011 | Un nouvel environnement de travail et un nouvel éditeur de texte, tous deux en WPF ; prise en charge de .NET 4.0 ; un add-in Git |
| 4.1 | Septembre 2011 | NuGet, modèles T4, visualiseurs de débogueur |
| 4.2 | Mai 2012 | Prise en charge de .NET 4.5, ASP.NET MVC 3, analyse de la qualité du code |
| 4.3 | Mars 2013 | Bibliothèques portables, migrations Entity Framework |
| 4.4 | Décembre 2013 | Prise en charge de .NET 4.5.1 |
| 5.0 | Octobre 2014 | Un nouveau moteur C# basé sur NRefactory 5 ; C# uniquement |
| 5.1 | Avril 2016 | Prise en charge de TypeScript, améliorations du concepteur WPF |

Le [journal des modifications][changes] répertorie toutes les versions.

Le nombre de commits par an dans l'historique git montre à quel point le projet était actif :

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Ce qui en est issu {#what-came-out-of-it}

Plusieurs parties de SharpDevelop sont utilisées bien au-delà de celui-ci :

- **AvalonEdit**, l'éditeur de texte WPF écrit par l'équipe SharpDevelop ([dépôt][avalonedit]), a été ajouté à SharpDevelop en novembre 2008.
- **ILSpy**, le décompilateur .NET, a été lancé par l'équipe en février 2011, peu après l'annonce que .NET Reflector ne serait plus gratuit ([Jeroen Wiert Pluimers, 2011][reflector]). Son moteur de décompilation est entré dans SharpDevelop en avril 2011. Visual Studio 2017 15.6 utilisait ILSpy pour montrer le code source décompilé quand on accède à une définition sans source ([notes de version][vs156]). ILSpy 11.0, le 12 août 2026, a remplacé son interface utilisateur WPF par une interface en Avalonia, qui fonctionne aussi sous Linux et macOS ([notes de version][ilspy11]).
- **NRefactory** analysait le code C# dans SharpDevelop et dans MonoDevelop ; des développeurs des deux projets y ont travaillé (*.NET 传奇*, volume 1, chapitre 16).

Tout dans l'environnement de travail n'a pas été fait par l'équipe. **AvalonDock**, la bibliothèque d'ancrage de l'environnement de travail WPF, a été créée par Adolfo Marinucci, et SharpDevelop en conservait une copie sous sa licence ([licence][avalondock-license]).

## La licence {#the-license}

SharpDevelop a d'abord été sous GPL. Il est passé à la LGPL le 18 décembre 2005 ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)), puis à la licence MIT le 25 janvier 2014 ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)). OpenDevelop est aussi sous licence MIT.

## La fin du développement {#the-end-of-development}

La version 5.1, en avril 2016, a été la dernière. En septembre 2017, Daniel Grunwald a [confirmé][end] que le projet n'était plus développé. La prise en charge de C# 7 et de .NET Core aurait demandé au moins deux années-personnes, trop pour un projet de loisir. Le code source a été étiqueté `v5.1-archival` en octobre 2019, et le [dépôt][repo] a été archivé le 16 octobre 2020.

La licence MIT permet à quiconque de modifier et de publier le code, mais elle n'amène pas des personnes qui ont le temps de le maintenir. Les parties qui avaient leurs propres utilisateurs et mainteneurs, comme ILSpy et AvalonEdit, ont continué ; l'IDE dans son ensemble s'est arrêté.

## L'équipe {#the-team}

Le README de la version finale cite :

- Mike Krüger, fondateur
- Daniel Grunwald, responsable technique
- Matt Ward
- Siegfried Pammer
- David Srbecky, débogueur
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, gestion de projet
- Bernhard Spuida

Bien d'autres personnes ont contribué ; le [dépôt][repo] en garde la trace complète. OpenDevelop conserve leur historique dans git, et sa licence conserve la mention « Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team » ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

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
