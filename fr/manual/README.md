# Manuel d'utilisation d'OpenDevelop

Ce manuel s'adresse aux personnes qui utilisent OpenDevelop pour écrire des programmes. Il décrit la version 6.0.2 sous
Windows, macOS et Ubuntu, les [systèmes pris en charge](installation.md#supported-systems). Pour les autres distributions Linux, nous faisons au mieux.

## Commencer ici {#start-here}

1. [Installer OpenDevelop](installation.md) : le télécharger, le démarrer et choisir un SDK .NET.
2. [Votre premier projet](first-project.md) : créer, générer et exécuter une application console.
3. [Projets et solutions](projects.md) : ouvrir une solution, ajouter des fichiers et des références, et choisir le projet de démarrage.

Les pages ci-dessous sont regroupées selon vos besoins : les tutoriels enseignent par la pratique, les guides pratiques aident à accomplir une tâche, et les
pages de référence énumèrent des informations à consulter.

## Tutoriels {#tutorials}

- [Votre premier projet](first-project.md) : créer, générer et exécuter une application console.
- [Plusieurs projets dans une solution](several-projects.md) : ajouter une bibliothèque de classes, la référencer et exécuter le programme.
- [Visites guidées](walkthroughs.md) : de courts guides sur les programmes C#, de bureau, web et mobiles, le débogage, Git, Chat et les add-ins.

## Guides pratiques {#everyday-work}

### Configurer {#setting-up-the-ide}

- [Installer OpenDevelop](installation.md) : le télécharger, le démarrer et choisir un SDK .NET.
- [OpenDevelop dans le navigateur](web.md) : utiliser l'IDE dans Chrome ou Edge sans l'installer (préversion), et où se trouvent vos fichiers.
- [Placer la version web sur votre propre serveur](web-server.md) : la proposer à une adresse qui vous appartient.
- [Polices, couleurs et thèmes](appearance.md) : le thème de l'IDE, la police de l'éditeur et les couleurs du code.
- [Fenêtres, volets et dispositions](windows.md) : afficher et masquer des volets, enregistrer et appliquer des dispositions, et où elles sont stockées.
- [AddIns](addins.md) : installer, mettre à jour et supprimer des AddIns avec le gestionnaire d'AddIns.
- [AddIns supplémentaires (préversion)](extra-addins.md) : les AddIns du dépôt opendevelop-addins.
- [IntelliSense pour HTML](html-intellisense.md) : installer le serveur de langage pour les fichiers HTML.
- [Coloration et complétion des Dockerfile](dockerfile.md) : colorer les Dockerfile et installer leur serveur de langage.

### Écrire du code {#write-code}

- [Projets et solutions](projects.md) : ouvrir une solution, ajouter des fichiers et des références, et choisir le projet de démarrage.
- [Modifier du code](editor.md) : complétion, navigation, recherche, refactorisation et mise en forme.
- [Signets](bookmarks.md) : marquer des lignes et passer de l'une à l'autre.
- [Chat et complétion de code par IA](chat.md) : travailler avec un agent de programmation que vous installez vous-même.
- [Traduire des fichiers .resx](translator.md) : modifier les traductions et les vérifier.
- [Traduire de nombreux fichiers ensemble](translation-projects.md) : une seule liste, avec les mêmes termes, pour tous les fichiers d'une application.
- [Recherche](search.md) : trouver du texte dans les fichiers et lire le volet des résultats de la recherche.
- [Packages NuGet](packages.md) : ajouter, supprimer et restaurer les packages d'un projet.
- [Modèles de texte (T4)](text-templates.md) : exécuter des modèles `.tt` qui écrivent du code ou du texte.
- [Concepteurs visuels](designers.md) : le mode Design des fichiers XAML et des formulaires.
- [Projets F#](fsharp.md) : ce qui fonctionne en F#, l'ordre des fichiers, les scripts, les tests et le débogage.
- [Visual Basic et F# avec WPF et Windows Forms](vb-fsharp-desktop.md) : modèles, concepteur et une limite de la génération.
- [Projets C++](cpp-projects.md) : ce qu'il faut installer sous Windows, et ce que signifient les messages d'erreur.
- [Python](python.md) : complétion, exécution, débogage et tests pour Python (AddIn en préversion).
- [PowerShell](powershell.md) : écrire, exécuter et déboguer des scripts et des tests Pester (AddIn en préversion).
- [Concepteur .NET MAUI](maui-designer.md) : concevoir des pages MAUI sous macOS, Windows et Linux (AddIn en préversion).

### Générer, exécuter et tester {#build-run-and-test}

- [Génération](building.md) : commandes de génération, configurations, erreurs et packages.
- [Erreurs et tâches](problems.md) : les volets Liste d'erreurs et Liste des tâches.
- [Débogage](debugging.md) : points d'arrêt, pas-à-pas, variables et profils de lancement.
- [Tests unitaires](unit-testing.md) : trouver, exécuter et déboguer des tests avec le volet Tests unitaires.
- [Projets web](web-projects.md) : créer et exécuter des projets ASP.NET Core : Web API, Razor Pages, MVC, Blazor, gRPC.
- [SDK Android et émulateurs](android.md) : le gestionnaire du SDK Android et le gestionnaire d'appareils.
- [Applications Android](android-apps.md) : générer une application Android et l'exécuter dans l'émulateur, depuis la ligne de commande et avec le débogage.
- [Applications iOS](ios-apps.md) : générer une application iOS et l'exécuter dans le simulateur, depuis la ligne de commande et avec le débogage.
- [Publier un programme](publishing.md) : créer une image disque, un paquet, une application Android ou un dossier pour un serveur web.
- [Lire un assembly sans son code source](assemblies.md) : ouvrir un fichier .dll ou .exe comme projet de fichiers C# en lecture seule.
- [Utiliser OpenDevelop à la place d'ILSpy](ilspy.md) : recherche, analyse, métadonnées, IL, comparaison et fichiers PDB.

### Autres outils {#other-tools}

- [Git](git.md) : voir les fichiers et les lignes modifiés, valider, comparer et lire l'historique.
- [GitHub](github.md) : se connecter, puis cloner et ouvrir un dépôt.
- [Le terminal](terminal.md) : une ligne de commande dans l'IDE.
- [C# et F# Interactive](interactive.md) : exécuter du code à mesure que vous le saisissez, sans projet.
- [Google Cloud](google-cloud.md) : voir les services Cloud Run et leurs journaux, et déployer sur Cloud Run avec `gcloud` (AddIn en préversion).
- [AWS Lambda](aws-lambda.md) : voir les fonctions Lambda et leurs journaux, et déployer sur Lambda avec `dotnet lambda` (AddIn en préversion).
- [Azure Functions](azure-functions.md) : créer des projets Azure Functions et les exécuter localement avec Core Tools (AddIn en préversion).

### Résoudre des problèmes {#fix-problems}

- [Résolution des problèmes](troubleshooting.md) : que faire quand une génération, le concepteur, les tests ou l'éditeur ne fonctionnent pas.

## Référence {#reference}

- [Types de projets et langages](templates.md) : la fenêtre Nouveau projet et le modèle qui convient à chaque travail.
- [Raccourcis clavier](shortcuts.md) : les raccourcis des menus réunis en un seul endroit.
- [La fenêtre Options](options.md) : à quoi sert chaque page d'Outils > Options, avec des liens vers les pages qui les expliquent.
- [Page de démarrage et menu Aide](start-page.md) : rouvrir des solutions récentes, les liens Web et la fenêtre À propos.

## Explications {#explanation}

- [Le runtime .NET et le SDK .NET](dotnet-sdks.md) : quel .NET exécute l'IDE et lequel génère vos projets.
- [Pourquoi OpenDevelop demande si vous faites confiance à un dossier](workspace-trust.md) : ce que le Mode restreint empêche, et pourquoi.
- [Comment le code reçoit ses couleurs](coloring.md) : la grammaire, le service de langage et les paramètres de chacun.

## Écrire une page {#write-a-page}

Si une page manque ou contient une erreur, consultez [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Obtenir de l'aide {#getting-help}

Les questions, les idées et les rapports de bogues sont les bienvenus sous forme
d'[issues GitHub](https://github.com/lextudio/OpenDevelop/issues). Indiquez la version que vous utilisez, visible dans **Aide > À propos de...**, et votre
système d'exploitation.

## Conventions {#conventions}

**Construire > Construire la solution** signifie : ouvrez le menu **Construire** et choisissez **Construire la solution**. **Outils > Options** ouvre la
fenêtre des options ; les noms qui suivent sont la catégorie et la page dans cette fenêtre.

Les raccourcis sont donnés pour Windows et Linux. Sous macOS, Commande fonctionne à la place de Ctrl : Ctrl+S est donc aussi Commande+S. macOS se réserve certains raccourcis, si bien que quelques commandes y ont une autre touche : **Exécuter sans débogueur** est Alt+F5. Vous pouvez modifier n'importe quel raccourci dans **Outils > Options > Général > Clavier**.

À partir de la version 6.0.1, les touches sont celles de Visual Studio, sauf si vous choisissez un autre [schéma de clavier](shortcuts.md).
