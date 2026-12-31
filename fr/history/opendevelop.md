# OpenDevelop, depuis 2026

## La relance {#the-restart}

LeXtudio a forké SharpDevelop le 3 juillet 2026. Le premier commit, de Lex Li le même jour, a migré les premiers projets vers .NET 11 et a commencé à supprimer Windows Forms. Le fork conserve tout l'historique git ; le travail de l'équipe SharpDevelop y reste donc visible.

Les numéros de version continuent aussi : la première version d'OpenDevelop a été la 5.2, après SharpDevelop 5.1.

OpenDevelop poursuit SharpDevelop, pas MonoDevelop. La lignée de MonoDevelop continue séparément dans dotdevelop ; voir [MonoDevelop, une lignée distincte](sharpdevelop.md#monodevelop-a-separate-line).

Les difficultés à faire vivre cette lignée ont commencé avant la relance de 2026. Microsoft a mis fin au développement de son dépôt public MonoDevelop en janvier 2020, et la communauté l'a poursuivi sous le nom de dotdevelop. Microsoft a ensuite annoncé en 2023 le retrait de Visual Studio pour Mac ; la prise en charge s'est terminée en 2024 ([annonce de Microsoft](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Il s'agit d'événements distincts, mais ils ont laissé les développeurs qui comptaient sur cette famille d'outils devant une voie de plus en plus étroite. Lex Li a travaillé sur dotdevelop avant de revenir à la base de code de SharpDevelop. Sa [modernisation GTK][gtk3] est restée inachevée, et la dépendance à Mono rendait aussi plus difficile la mise à jour de MSBuild. Le débogueur était une autre contrainte : Microsoft réservait la licence de vsdbg à des produits précis ; en 2019, il a donc connecté le netcoredbg open source de Samsung à MonoDevelop ([son récit](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3) ; [explication de la licence](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop et Project Roma {#unodevelop-and-project-roma}

Deux expériences antérieures de LeXtudio utilisaient [Uno Platform](https://platform.uno) au lieu de WPF. Quand elles ont commencé, il n'existait pas de WPF open source pour macOS et Linux :

- [Project Roma][roma] était un navigateur d'assemblys et un décompilateur construit sur ILSpy et Uno Platform, pour Windows et macOS. Il a été archivé le 13 août 2026 et est indiqué comme remplacé par OpenDevelop. Son icône est désormais celle d'[OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] était un portage de SharpDevelop vers Uno Platform, commencé en juillet 2026. Il utilisait aussi du code sous licence MIT de MonoDevelop (T4 et les extensions NuGet) et de XAML Studio. Il a été archivé le 30 août 2026.

Wiesław Šoltés a annoncé LibreWPF le 4 juillet 2026 ([annonce][librewpf-announce]). Grâce à lui, l'interface utilisateur WPF de SharpDevelop pouvait être conservée ; OpenDevelop a donc migré SharpDevelop vers LibreWPF, et pendant quelques semaines les deux projets ont avancé côte à côte. Le [registre de synchronisation][unosync] d'UnoDevelop contient la règle « Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop ». C'est ainsi que les services qui trouvent et exécutent les tests unitaires avec Microsoft.Testing.Platform sont arrivés dans OpenDevelop, et d'autres services sans interface utilisateur ont été partagés de la même manière. Ce travail est resté dans OpenDevelop quand UnoDevelop a pris fin.

## Devenir multiplateforme {#becoming-cross-platform}

SharpDevelop était un programme Windows, car WPF ne fonctionne que là. OpenDevelop fonctionne sous macOS et Linux avec [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) et [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), qui apportent WPF et Windows Forms à ces systèmes ; voir [Framework d'interface utilisateur](../ui-framework/README.md).

LibreWPF et LibreWinForms sont des projets de Wiesław Šoltés. LibreWPF conserve la partie managée de WPF, comme la disposition, les contrôles, la liaison de données et le XAML, et remplace le rendu propre à Windows par [ProGPU][progpu], qui dessine avec WebGPU ([README de LibreWPF][librewpf-arch]). Les premières versions avaient de nombreux défauts qu'un IDE rencontre tout de suite. En juillet 2026, Lex Li a signalé, entre autres, des sous-menus qui ne s'ouvraient pas sous macOS ([#1][lw1]), des icônes manquantes ([#12][lw12]), les fenêtres d'ancrage ([#26][lw26]) et le focus des fenêtres ([#43][lw43]). LeXtudio a corrigé ces défauts dans sa propre branche et proposé des correctifs en amont ; Wiesław Šoltés a fusionné, par exemple, un correctif de mise à l'échelle des lignes dans ProGPU le 12 août 2026 ([#86][pg86]) et le repli de polices pour le chinois, le japonais et le coréen sous macOS dans LibreWPF le 11 octobre 2026 ([#262][lw262]). En août 2026, Lex Li a lancé [OpenAvalon][openavalon] chez LeXtudio. Il coordonne les sources de LibreWPF, LibreWinForms et ProGPU et publie un ensemble de packages OpenAvalon aux versions alignées, utilisé par OpenDevelop. Les modifications de la branche d'OpenAvalon ne font pas partie de LibreWPF en amont.

D'autres parties ont été remplacées par les outils que le monde .NET utilise aujourd'hui :

- Roslyn à la place de NRefactory, pour comprendre C# et Visual Basic ;
- Microsoft.Testing.Platform à la place des anciens exécuteurs de tests ;
- SharpDbg, au moyen du Debug Adapter Protocol, à la place de l'ancien débogueur ;
- des concepteurs qui s'exécutent dans leurs propres processus, de sorte qu'une défaillance dans l'un n'arrête pas l'IDE.

MonoDevelop était aussi passé de NRefactory à Roslyn après que Microsoft a rendu Roslyn open source (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, chapitre 16 ; en chinois).

[SharpDbg][sharpdbg] est un débogueur .NET open source pour Windows, macOS et Linux de Matt Parker, entièrement écrit en C#. Il a été lancé en décembre 2025 pour son propre IDE, SharpIDE, et affiche les variables avec `DebuggerDisplay` et `DebuggerTypeProxy`. OpenDevelop utilise le [fork](https://github.com/lextudio/sharpdbg) de LeXtudio avec ses propres modifications. La première modification de LeXtudio, qui démarre le programme à déboguer, a été fusionnée dans SharpDbg le 25 janvier 2026 ([#6][sd6]) ; Matt Parker en a implémenté plusieurs suivantes lui-même sur la branche principale ([un exemple][sd65]).

SharpIDE et le SharpDbg d'origine restent des projets distincts. Le fork SharpDbg de LeXtudio a ajouté des fonctionnalités pour OpenDevelop, dont le débogage mobile et le débogage mixte managé/natif. Leurs mainteneurs choisissent leurs propres priorités ; le [dépôt en amont](https://github.com/MattParkerDev/sharpdbg) et le [fork](https://github.com/lextudio/sharpdbg) conservent des historiques distincts.

Le décompilateur est le moteur d'ILSpy, l'œuvre de l'équipe ILSpy, qui a débuté au sein de l'équipe SharpDevelop.

Certaines parties viennent de MonoDevelop, le projet qui était autrefois parti de SharpDevelop. Le README cite MonoDevelop et Visual Studio pour Mac parmi les projets sur lesquels OpenDevelop s'appuie ([README][readme]), et les [mentions de tiers][notices] nomment chaque package avec sa licence. L'API d'éditeur de Visual Studio, que Xamarin avait aussi apportée à Visual Studio pour Mac (*.NET 传奇*, volume 1, chapitre 16), est construite à partir des sources de Microsoft sous licence MIT ; une [note technique][editor-gap] énumère ce qui manque encore. Les fenêtres d'ancrage utilisent [AvalonDock][avalondock], créé par Adolfo Marinucci, dans un fork maintenu séparément.

## Une plateforme ouverte plus large {#a-broader-open-platform}

Conserver l'environnement de travail WPF n'était qu'un début. OpenAvalon publie désormais un `OpenAvalon.Sdk` et des packages en préversion correspondants, et ajoute un générateur de source XAML facultatif. Ses exemples comprennent une application macOS ARM64 en Native AOT. Le projet consigne à la fois les résultats et les fonctionnalités hors de ce sous-ensemble AOT ([README d'OpenAvalon][openavalon]).

OpenDevelop réutilise des travaux de MonoDevelop, tels que les composants T4, et s'appuie sur des projets ouverts de Microsoft : Roslyn, l'API d'éditeur de Visual Studio et le [système de projet .NET avec des shims CPS](https://github.com/lextudio/cps-shims). Il connecte des débogueurs à l'aide du Debug Adapter Protocol. Son [serveur de langage HTML](../manual/html-intellisense.md) facultatif vient de la famille VS Code et s'installe séparément. Ce sont des projets distincts, avec leurs propres auteurs, versions et licences, ce qui ne signifie pas que tout Visual Studio est open source. Avec l'environnement de travail de SharpDevelop, ils ont donné au projet une base bien plus large qu'un simple portage de l'ancien IDE ([mentions de tiers][notices] ; [travaux sur l'API d'éditeur][editor-gap]).

Le travail est allé au-delà du bureau. Comme documenté en décembre 2026, OpenDevelop dispose d'une [préversion dans le navigateur Chromium](../features/mobile-and-web.md), tandis que des versions de l'IDE pour les tablettes iPad et Android sont en cours de développement. C'est distinct de l'utilisation de l'IDE de bureau pour générer et déboguer des applications *pour* iOS et Android ([développement mobile](../features/mobile.md)). Le développement a aussi apporté le Rechargement à chaud C# et XAML et le [débogage mixte managé/natif](../manual/debugging.md#native-code) ; ce dernier est documenté pour Windows x64 et désactive le Rechargement à chaud dans ce mode. Le Rechargement à chaud dépend de la cible et de la configuration ; la préversion dans le navigateur ne le prend pas en charge. Les versions pour tablette et navigateur ont leurs propres limites de publication et de test, consignées dans les pages liées.

Lex Li dirige aussi l'évolution d'OpenAvalon, en maintenant le fork de LibreWPF et en coordonnant les versions aux côtés d'OpenDevelop. Cela permet de faire évoluer ensemble l'IDE et les fondations de son interface utilisateur. Pour lui, c'est un choix d'ouverture : les développeurs devraient pouvoir inspecter, adapter et maintenir les couches dont dépendent leurs outils. Selon lui, cela donne à l'écosystème OpenDevelop plus de liberté et de souplesse que de s'appuyer sur l'écosystème commercial d'Avalonia. Avalonia lui-même est sous licence MIT, tandis que son écosystème comprend des outils commerciaux ; les produits individuels ont leurs propres licences. La réponse d'OpenDevelop consiste à réunir un IDE, un débogueur et des fondations d'interface utilisateur ouverts, tout en assumant la responsabilité de leur maintenance continue.

Cette combinaison répond à un manque ancien dans l'écosystème .NET. Des composants open source existaient avant OpenDevelop : le [netcoredbg](https://github.com/Samsung/netcoredbg) de Samsung fournissait un débogueur .NET, et des projets tels que MonoDevelop et dotdevelop ont fait avancer la lignée des IDE. Mais construire et maintenir un IDE .NET multiplateforme complet et moderne, avec un débogueur et des fondations d'interface utilisateur inspectables, restait difficile, et le débogueur de Microsoft est, comme dit plus haut, réservé à des produits précis. SharpDbg et OpenDevelop s'appuient sur ces travaux antérieurs et aident ensemble à combler ce manque : l'un fournit un débogueur capable d'évoluer indépendamment, l'autre l'intègre dans un IDE aux côtés de l'éditeur, du système de projet et des concepteurs.

Le rythme de netcoredbg est aussi devenu une préoccupation. Selon l'appréciation de Lex Li, son développement avait ralenti ; lorsque les historiques des branches par défaut ont été consultés fin 2026, le dernier commit netcoredbg affiché datait du 19 juin, tandis que celui de SharpDbg datait du 15 décembre ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/) ; [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Ces dates décrivent les commits publics à ce moment-là, non les raisons de la différence, ni une déclaration selon laquelle l'un des projets serait terminé. Le fork SharpDbg de LeXtudio a continué séparément pour prendre en charge OpenDevelop.

Cette ouverture répond à un besoin concret. Une équipe qui dépend d'un IDE a besoin de plus qu'un moyen de l'exécuter : quand une plateforme change ou qu'un défaut bloque son travail, il lui faut un moyen de comprendre le problème et de garder l'outil utilisable. Avec OpenDevelop et ses fondations ouvertes, les développeurs peuvent inspecter le code, proposer un correctif ou maintenir leurs propres modifications selon les licences applicables. Ce travail demande toujours des personnes et des tests, et un mainteneur en amont n'est pas tenu d'accepter toutes les contributions. Mais la capacité d'agir fait partie de la valeur de l'outil ; ce n'est pas une fonctionnalité supplémentaire.

Visual Studio, Rider et C# Dev Kit ont leurs propres conditions d'utilisation ; C# Dev Kit est distinct du code source open source de VS Code et de l'extension C# de Microsoft ([FAQ de C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop existe parce qu'un IDE .NET maintenable ouvertement, soutenu par un débogueur et des fondations d'interface utilisateur ouverts, reste nécessaire pour le développement de bureau, mobile et dans le navigateur.

## Versions {#releases}

| Version | Date | Principaux changements |
|---|---|---|
| 5.2 | 13 août 2026 | macOS et Linux, Roslyn, la nouvelle plateforme de test, intégration d'ILSpy |
| 5.3 | 21 août 2026 | HTML, CSS, JavaScript et TypeScript ; concepteurs dans leurs propres processus ; l'API d'éditeur de Visual Studio |
| 5.4 | 28 août 2026 | Un SDK pour les add-ins ; concepteurs pour MewUI et GTK 4 |
| 5.5 | 2 septembre 2026 | Versions Windows expérimentales |
| 5.6 | 17 octobre 2026 | Améliorations du concepteur, un meilleur analyseur XAML pour WPF |
| 5.7 | 30 octobre 2026 | Un terminal intégré ; packages Linux pour x64 et ARM64 |
| 5.8 | 12 novembre 2026 | Profils de lancement, débogage d'applications Android et iOS, Gestionnaire d'appareils, une nouvelle fenêtre NuGet |
| 5.9 | 15 novembre 2026 | Fonctionne sur .NET 11 ; les mises à jour suivantes ont ajouté Razor, `.editorconfig` et les polices OpenMono |
| 6.0 | Décembre 2026 | Une nouvelle [API d'extension](../extensibility/README.md) ; l'API d'add-in héritée de SharpDevelop est obsolète |

La [page des versions](https://github.com/lextudio/OpenDevelop/releases) contient les notes de chaque version.

6.0 a changé la façon dont OpenDevelop utilise ILSpy : un assembly s'ouvre comme un projet en lecture seule dans le volet **Projets**, et vous pouvez définir des points d'arrêt dans le code décompilé ([notes de version][rc10] d'une version candidate). Ces notes en énumèrent aussi les limites. Il faut le runtime .NET 11, et un projet .NET 10 nécessite un SDK .NET 10 choisi dans les options. Sous Linux, « there can be many issues ». Un projet enregistré à partir d'un assembly .NET Standard décompilé peut demander des modifications manuelles avant de se générer. Le volet **Projets** répertorie les espaces de noms, les types et les membres de l'assembly ([Lire un assembly sans son code source](../manual/assemblies.md)). Le README indique qu'OpenDevelop « is not yet a complete replacement for Visual Studio or Rider » ([README][readme]).

## Personnes et outils {#people-and-tools}

Lex Li a lancé OpenDevelop chez LeXtudio, mais l'essentiel de ce sur quoi il repose est l'œuvre d'autres personnes : l'équipe SharpDevelop, les développeurs de MonoDevelop et de Visual Studio pour Mac, l'équipe ILSpy, Wiesław Šoltés pour LibreWPF, LibreWinForms et ProGPU, Matt Parker pour SharpDbg, et l'équipe Roslyn. Chaque projet garde sa propre licence et ses propres mainteneurs.

Ce travail utilise des outils de codage par IA. Le développement est soutenu par Anthropic au travers du programme Claude for Open Source ([README][readme]), et certains commits citent Claude comme coauteur, comme un correctif de ProGPU qui a permis aux onglets pivotés à masquage automatique d'AvalonDock de réagir aux clics ([commit][pg-claude]). Une telle ligne montre qu'un outil a aidé ; elle ne montre pas qui a écrit chaque ligne. Les outils permettent de lire plus vite du code inconnu et d'essayer des modifications ; ce sont des personnes qui décident de l'orientation, puis relisent et testent le résultat.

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
