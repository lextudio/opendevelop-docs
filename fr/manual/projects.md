# Projets et solutions

Une **solution** regroupe les projets qui vont ensemble, et un **projet** génère un programme ou une bibliothèque. Le volet **Projets**
montre les deux sous forme d'arborescence : la solution, ses projets, et les fichiers et dépendances de chaque projet. Si le volet n'est pas
visible, ouvrez-le depuis le menu **Affichage**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Ouvrir un projet que vous avez déjà](walkthroughs/open-existing-project.md), [Travailler avec plusieurs projets](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Ouvrir une solution {#open-a-solution}

Choisissez **Fichier > Ouvrir > Projet/Solution** (Ctrl+Maj+O) et sélectionnez un fichier solution (`.sln` ou `.slnx`) ou un fichier projet.
Un fichier projet s'ouvre dans une solution à lui. Pour en créer une, consultez [Votre premier projet](first-project.md).

### Lorsque OpenDevelop est déjà ouvert {#choose-a-window}

À partir de la 6.0.1 : si vous relancez OpenDevelop avec des fichiers à ouvrir, par exemple depuis un gestionnaire de fichiers ou en ligne de commande, il demande **Dans quelle fenêtre voulez-vous ouvrir** ces fichiers. Choisissez l'une des fenêtres ouvertes ou **Nouvelle fenêtre**, puis cliquez sur **OK**. **Annuler** n'ouvre rien. Une solution, un projet ou un dossier s'ouvre toujours dans sa propre fenêtre.

## Les projets doivent être de type SDK {#sdk-style}

OpenDevelop ne prend en charge que les projets de type SDK. Le fichier d'un tel projet nomme un SDK, généralement à sa première ligne :

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Un ancien fichier projet a un `ToolsVersion`, importe lui-même des fichiers tels que `Microsoft.CSharp.targets` et énumère chaque fichier source. Il est souvent accompagné d'un
`packages.config`. Un tel projet n'est pas pris en charge, même si une partie semble fonctionner. Convertissez-le d'abord :

- **Avec un outil :** dans Visual Studio sous Windows, demandez à l'agent de modernisation de GitHub Copilot de convertir vos projets au type SDK. Il transforme aussi
  `packages.config` en références de packages. Consultez [SDK-style conversion](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) dans la documentation de Microsoft. L'ancien .NET Upgrade
  Assistant est déprécié.
- **À la main :** créez un nouveau projet du même type, et ajoutez-y vos fichiers sources, vos packages et vos références. Microsoft décrit
  [le fichier projet](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Je n'ai pas essayé l'outil.

Les projets C++ (`.vcxproj`) sont l'exception. Ils nécessitent un AddIn et ne fonctionnent que sous Windows : consultez [Projets C++](cpp-projects.md).

## Ouvrir un dossier {#open-a-folder}

**Fichier > Ouvrir > Ouvrir un dossier** ouvre un dossier qui n'a pas besoin de solution. Le volet **Projets** montre alors une **Vue Dossier** de ses fichiers, sans `node_modules`, et le titre du volet l'indique. Le bouton **Basculer entre les solutions et les vues disponibles** du volet permet de passer du dossier aux solutions qui s'y trouvent.

La Vue Dossier suit les fichiers et les dossiers que d'autres programmes créent, renomment ou suppriment : vous n'avez donc pas besoin
d'**Actualiser**. Je l'ai vérifié sous macOS avec une puce Apple, pas sous Windows ni
Linux.

## Applications C# basées sur un fichier {#file-based-apps}

Un fichier `.cs` seul avec des directives `#:`, que `dotnet run` exécute sans projet, fonctionne dans l'IDE. Ouvrez
son dossier, puis le fichier : l'éditeur l'analyse comme un programme de ce genre. **Construire > Construire l'application basée sur un fichier** le génère, et
**Construire > Convertir l'application basée sur un fichier en projet** écrit un projet dans un dossier à côté du fichier et conserve le fichier.

Le fichier n'a pas besoin de directive : un fichier `.cs` qui a des instructions de niveau supérieur ou une méthode `Main` statique fonctionne aussi, sauf si son dossier ou un
dossier parent contient un projet C# (`.csproj` ou `.shproj`). Le fichier appartient alors à ce projet.

| Pour faire ceci | Commande |
|---|---|
| Déboguer le fichier, avec des points d'arrêt | F5, ou **Déboguer l'application basée sur un fichier** dans le menu contextuel de l'éditeur |
| L'exécuter dans le volet **Terminal** | Ctrl+F5 (Alt+F5 sous macOS), ou **Exécuter l'application basée sur un fichier** dans le menu contextuel de l'éditeur |

Les deux commandes du menu contextuel fonctionnent aussi sans dossier ouvert, ou pendant qu'une solution est ouverte. Quand une solution est ouverte, F5 démarre la solution.

Dans un dossier ouvert, F5 et Ctrl+F5 démarrent le fichier de l'éditeur actif. Si ce fichier ne peut pas s'exécuter seul, ils cherchent un autre programme dans le dossier,
comme le seul fichier `.cs` de ce genre à sa racine. S'il y en a plusieurs, OpenDevelop vous demande d'ouvrir celui à exécuter.

Pour donner au programme des arguments ou des variables d'environnement, choisissez **Déboguer > Paramètres de lancement de l'application basée sur un fichier**. Cette commande ouvre un fichier à côté du programme, comme
`hello.run.json` pour `hello.cs`. Définissez-y `commandLineArgs`. F5 et Ctrl+F5 l'utilisent.

J'ai essayé cela avec un petit programme dans une version de test de 6.0.0 sous macOS avec une puce Apple : point d'arrêt, variables et sortie ont fonctionné. J'ai essayé les arguments par l'automatisation de l'IDE. Je n'ai pas essayé Windows ni Linux.

## Projets Node {#node-projects}

OpenDevelop a aussi des projets Node (`.nodeproj`). Dans un dossier contenant un `package.json`, **Basculer entre les solutions et les vues disponibles** propose d'en créer un.

Un nouveau projet se charge sous macOS. Je n'ai pas vérifié Windows ni Linux.

## Ajouter des éléments à un projet {#add-to-a-project}

Le menu **Projet** et le menu contextuel du volet **Projets** ont en commun les commandes **Ajouter** :

| Pour faire ceci | Commande |
|---|---|
| Créer un projet dans la solution | **Ajouter > Nouveau projet** |
| Créer un fichier à partir d'un modèle, comme une classe | **Ajouter > Nouvel élément** |
| Créer un fichier ou un dossier vide | **Ajouter > Nouveau fichier**, **Ajouter > Nouveau dossier** |
| Utiliser un fichier ou un dossier qui existe déjà | **Ajouter > Ajouter un fichier existant**, **Ajouter > Ajouter un dossier existant** |

Certaines commandes n'apparaissent que là où elles ont un sens. **Ajouter > Nouveau projet**, par exemple, est proposé sur une solution.

À partir de la version 6.0.1, **Ajouter > Nouvel élément** propose des modèles **Fenêtre WPF**, **Contrôle utilisateur WPF**, **Page WPF** et **Dictionnaire de ressources WPF**, ainsi que **Formulaire Windows** et **Contrôle utilisateur Windows Forms**, en C# et Visual Basic. Ils figurent en tête de liste, et uniquement dans un projet qui utilise WPF ou Windows Forms (`UseWPF` ou `UseWindowsForms`). Un nouveau fichier C# reçoit l’espace de noms racine du projet, suivi des noms de ses dossiers.

Un nouveau dossier apparaît aussitôt dans le volet, et vous tapez son nom dans sa ligne, comme lorsque vous [renommez](#rename) un élément.

### Déposer, copier et déplacer des fichiers {#drop-and-paste}

Vous pouvez apporter des fichiers dans un projet avec la souris ou le Presse-papiers :

- **Depuis l'Explorateur ou le Finder :** déposez des fichiers ou des dossiers sur un projet, un dossier ou un fichier du volet **Projets**, ou copiez-les là-bas et collez-les dans le volet. OpenDevelop les copie dans le projet.
- **Dans le volet :** faites glisser un fichier vers un autre dossier pour le déplacer. Maintenez Ctrl enfoncée pour le copier. Un fichier que vous faites glisser vers un autre projet est copié.
- **Avec le clavier :** Ctrl+X, Ctrl+C et Ctrl+V fonctionnent dans le volet.

Quand vous déposez un fichier sur un autre fichier du projet, OpenDevelop demande où il doit aller. **Sous ce fichier** le rattache à ce fichier, comme `Form1.Designer.cs` est rattaché à `Form1.cs`. **Dans son dossier** le place à côté du fichier.

Un fichier du même nom n'est remplacé qu'après une question. Quand vous déplacez, renommez, copiez, excluez, incluez ou supprimez un formulaire ou une fenêtre, ses fichiers de concepteur et de ressources suivent.

Le volet montre aussi tous les fichiers d'un projet, comme les pages Razor, les feuilles de style et les images.

Cette section s'appuie sur le code source et les notes de version. Je ne l'ai pas essayée.

Le volet suit les fichiers qu'un autre programme crée ou supprime dans un dossier de projet. Vous pouvez aussi cliquer avec le bouton droit dans le volet et choisir **Actualiser** pour relire l'arborescence depuis le disque.

### Définir la façon dont un fichier est généré {#file-properties}

Sélectionnez un fichier dans le volet **Projets**. Le volet **Propriétés** contient ces paramètres du fichier :

- **Action de génération** indique ce que la génération fait du fichier, comme `Compile`, `Content`, `Resource` ou `None`. La liste contient les actions du projet.
- **Copier dans le répertoire de sortie** indique si le fichier est copié à côté du programme.
- **Outil personnalisé** et **Espace de noms de l'outil personnalisé** désignent l'outil qui crée du code à partir du fichier, comme pour les [modèles de texte](text-templates.md).

Une modification est écrite aussitôt dans le fichier projet. Cela ne s'applique pas aux projets C++. Je ne l'ai pas encore essayé.

## Voir les types et les membres d'un fichier {#types-in-a-file}

Vous pouvez développer un fichier C# d'un projet dans le volet **Projets**. Ses types se trouvent en dessous, et les membres d'un type sous celui-ci.

- Double-cliquez sur un type ou un membre pour ouvrir le fichier à cette ligne. Un simple clic ne fait que le sélectionner.
- Double-cliquez sur le fichier lui-même pour l'ouvrir, comme avant.
- Entrée ouvre aussi le fichier sélectionné. Je n'ai pas encore essayé cette touche.

La liste suit l'éditeur : quand vous modifiez le code, elle est à jour un instant après que vous avez cessé de taper. Vous n'avez pas besoin d'enregistrer le fichier.

Le code que `#if` écarte dans la configuration actuelle du projet n'est pas dans la liste. Un fichier qui n'a que des instructions de niveau supérieur n'a aucun type à montrer. Les fichiers rattachés, comme `Form1.Designer.cs`,
restent sous leur fichier principal, au-dessus des types.

J'ai essayé cela avec des classes, des records, des enums et des interfaces dans une version de test de 6.0.0 sous macOS avec une puce Apple, par l'automatisation de l'IDE. Les développeurs d'OpenDevelop
l'ont essayé sous Windows. Pour un assembly compilé, consultez [Trouver un type ou un membre](assemblies.md#find-a-type).

## Supprimer des fichiers {#delete}

Cliquez avec le bouton droit sur un fichier ou un dossier dans le volet **Projets** et choisissez **Supprimer**. La première fois, OpenDevelop demande aussi
où vont les fichiers supprimés : **Mettre à la corbeille** ou **Supprimer définitivement**. **Annuler** ne supprime rien, et la question revient la fois suivante. Sous macOS et Linux, la corbeille est celle du système.

OpenDevelop retient votre réponse. Pour la modifier, utilisez **Utiliser la corbeille lors de l'effacement des fichiers** dans **Outils > Options > Général > Charger/Sauver**.
Si la corbeille ne prend pas un fichier, celui-ci reste où il est.

Dans la Vue Dossier, **Renommer** et **Supprimer** fonctionnent pour les fichiers. Le menu d'un dossier
ne les propose pas.

La touche Suppr fait de même pour ce que vous avez sélectionné, y compris pour plusieurs fichiers à la fois. Sur un Mac, c'est la touche marquée « delete ». Un dossier reste dans
le volet quand son dernier fichier est supprimé.

**Afficher tous les fichiers**, dans la barre d'outils du volet, montre aussi les fichiers qui n'appartiennent pas au projet. Pour en ajouter un, cliquez dessus avec le bouton droit et choisissez **Inclure dans le projet**.
J'ai essayé le bouton, et la commande de la touche Suppr avec le dernier fichier d'un dossier, dans une version de test de 6.0.0 sous macOS par l'automatisation de l'IDE. Je n'ai essayé
ni la touche elle-même, ni plusieurs fichiers, ni **Inclure dans le projet**.

J'ai essayé **Supprimer** dans le menu sous macOS avec une puce Apple, pas sous Windows ni Linux.

## Retirer un fichier manquant {#missing-files}

Un projet peut nommer un fichier qui n'est plus sur le disque. Pour l'enlever du projet, cliquez dessus avec le bouton droit dans le volet **Projets** et choisissez **Retirer** ou
**Retirer du projet**. J'ai essayé **Retirer** sous macOS.

## Références et packages {#references-and-packages}

**Projet > Ajouter une référence** ajoute un autre projet ou un assembly au projet sélectionné. **Projet > Gestion des packages**
installe des packages NuGet ; consultez [Génération](building.md#packages).

## Le projet de démarrage {#the-startup-project}

L'exécution et le débogage démarrent le **projet de démarrage**. Cliquez avec le bouton droit sur un projet et choisissez **Définir comme projet de démarrage** pour en changer. Quand
une solution contient plus d'un programme, cliquez avec le bouton droit sur la solution et choisissez **Configurer les projets de démarrage**.

F5 (déboguer) et Ctrl+F5 (exécuter sans le débogueur) démarrent toujours le projet de démarrage, quoi que vous ayez sélectionné dans le volet **Projets**.

Sous Windows, Ctrl+F5 garde la fenêtre d'un programme console ouverte jusqu'à ce que vous appuyiez sur une touche. Je ne l'ai pas essayé. Sur macOS et Linux, le programme s'exécute dans le volet **Terminal**, sauf si vous désactivez **Exécuter les programmes console dans la fenêtre Terminal, qui reçoit leurs entrées** dans **Outils > Options > Débogage**.

F5 débogue chaque projet défini sur **Démarrer**, et pas seulement le premier. **Arrêter** les termine tous, et
**Redémarrer** les génère et les démarre tous de nouveau. Consultez [Déboguer plusieurs programmes](debugging.md#debug-several-programs). Une seule page
web et une seule application Android sont déboguées dans une même exécution ; les autres pages s'ouvrent dans votre navigateur habituel, et une autre application Android s'exécute
sans le débogueur. La sortie Déboguer nomme la page qui n'est pas déboguée.

J'ai essayé F5 et **Arrêter** avec deux projets console sous macOS avec une puce Apple, et F5 et Ctrl+F5 avec un fichier ou la solution sélectionné sous Windows, avec des versions de test de 6.0.0. Je n'ai essayé ni **Redémarrer**, ni des pages web, ni
des applications Android.

Les commandes **Exécuter le projet** et **Exécuter ce projet sans débogueur** du même menu démarrent un seul projet, quel que soit le projet
de démarrage.

## Dockerfile et Containerfile {#dockerfile-and-containerfile}

Un fichier nommé `Dockerfile` ou `Containerfile` fait partie des fichiers d'un projet. Les autres fichiers sans
extension, comme `README` et `Makefile`, n'en font pas partie.

Un `Dockerfile` que j'ai écrit dans le dossier d'un projet console en dehors de l'IDE est apparu de lui-même.

## Projets partagés {#shared-projects}

Un projet partagé (`.shproj`) contient des fichiers sources que d'autres projets compilent comme les leurs. Il n'a pas de sortie propre.
OpenDevelop le charge : il apparaît dans le volet **Projets** avec ses fichiers, et un projet qui importe son
fichier `.projitems` les génère. J'ai essayé cela avec un projet console sous macOS ; les fichiers étaient écrits à la main, pas créés dans
l'IDE.

## Modifier le fichier projet {#edit-the-project-file}

Cliquez avec le bouton droit sur un projet et choisissez **Modifier le fichier projet** pour modifier son `.csproj` dans l'éditeur. **Projet > Options du projet**
présente les paramètres du projet dans une fenêtre ; consultez [Options d'un projet](building.md#project-options). Choisissez **Propriétés** pour voir les propriétés de l'élément sélectionné.

Lorsque vous modifiez un fichier qu'un projet importe, comme `Directory.Build.props`, `Directory.Build.targets` ou `Directory.Packages.props`, la modification prend effet sans redémarrage à partir de la 6.0.1. Cela vaut aussi pour un nouveau fichier portant l'un de ces noms, et pour une modification faite par Git ou un autre éditeur. OpenDevelop examine ces fichiers lorsque vous revenez à sa fenêtre, lorsque vous en enregistrez un et après une commande Git dans l'IDE. Pour les modifications venant de l'extérieur, **Détecter les changements externes des fichiers** dans **Outils > Options > Général > Charger/Sauver** doit être activé, comme c'est le cas par défaut.

## Trouver les fichiers sur le disque {#find-the-files-on-disk}

Cliquez avec le bouton droit sur un projet ou un fichier pour ces commandes :

- **Ouvrir le dossier dans l'explorateur** montre le dossier dans votre gestionnaire de fichiers. À partir de la version 6.0.1, sous macOS, il s'appelle **Ouvrir le dossier dans le Finder**, et sous Linux **Ouvrir le dossier dans le gestionnaire de fichiers**.
- **Ouvrir le dossier de sortie** montre où la génération écrit le programme.
- **Ouvrir dans le terminal** démarre un terminal dans ce dossier.

Les deux premières commandes utilisent le gestionnaire de fichiers de votre système.
Je ne les ai pas essayées sous macOS ni Linux.

## Renommer {#rename}

Cliquez avec le bouton droit sur un fichier, un dossier, un projet ou un dossier de solution dans le volet **Projets** et choisissez **Renommer**. F2 fait de même pour
l'élément sélectionné, et vous pouvez aussi renommer la solution. Son fichier de paramètres reçoit alors lui aussi le nouveau nom.

Vous tapez le nouveau nom dans la ligne de l'arborescence :

- Le nom actuel est sélectionné ; pour un fichier, seulement la partie avant le premier point.
- Entrée valide le nouveau nom, de même qu'un clic ailleurs. Échap garde l'ancien.
- Un nom impossible est signalé pendant que vous tapez, avec la raison en dessous. Entrée ne fait alors rien. Si vous quittez la ligne, l'ancien nom reste, et la barre d'état dit pourquoi.

Je n'ai pas encore essayé d'y taper un nom.

Un fichier ouvert dans l'éditeur reste ouvert sous son nouveau nom, avec les modifications que vous n'avez pas enregistrées. Un nouveau nom que porte déjà un autre fichier ne change rien.

Seul le fichier reçoit le nouveau nom. Pour renommer une classe dans tous les fichiers qui l'utilisent, consultez [l'éditeur](editor.md#rename).

Avec des versions de test de 6.0.0, j'ai renommé une solution, un fichier, un fichier ouvert avec des modifications non enregistrées et un dossier sous macOS avec une puce Apple, par l'automatisation de l'IDE. Je n'ai pas essayé Linux.
