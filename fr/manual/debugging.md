---
description: Déboguez un programme .NET dans OpenDevelop. Points d'arrêt, pas-à-pas, variables, espions, attachement à un processus et profils de lancement, avec les raccourcis.
---

# Débogage

Cette page utilise un petit programme. Pour la suivre, créez une application console comme dans [Votre premier projet](first-project.md), et
remplacez le contenu de `Program.cs` :

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Apprendre C#](walkthroughs/learn-csharp.md), [Votre premier programme console](walkthroughs/first-console-program.md), [Écrire un programme TypeScript](walkthroughs/first-node-program.md), [Débogage avancé](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## S'arrêter à une ligne {#stop-at-a-line}

1. Cliquez dans la marge à gauche de `total += i;`, ou placez le curseur sur la ligne et appuyez sur F9. Une marque rouge montre le point d'arrêt.
2. Appuyez sur F5. Le programme démarre et s'arrête avant d'exécuter cette ligne.
3. Regardez le volet **Variables locales** : `total` vaut 0 et `i` vaut 1.
   ![Le programme est arrêté au point d'arrêt, et le volet montre les variables](../../manual/images/debugging.png)

4. Appuyez sur F10 pour exécuter la ligne. `total` passe à 1.
5. Appuyez sur F5 pour continuer jusqu'à ce que le point d'arrêt soit de nouveau atteint, ou sur Maj+F5 pour terminer le programme.

## Commandes {#commands}

| Pour faire ceci | Commande | Raccourci |
|---|---|---|
| Démarrer dans le débogueur | **Déboguer > Exécuter** | F5 |
| Démarrer sans le débogueur | **Déboguer > Exécuter sans débogueur** | Ctrl+F5 (Alt+F5 sous macOS) |
| Placer ou retirer un point d'arrêt | **Déboguer > Activer/Désactiver un point d'arrêt** | F9 |
| Exécuter la ligne | **Déboguer > Pas-à-pas principal** | F10 |
| Entrer dans la méthode qu'elle appelle | **Déboguer > Pas-à-pas détaillé** | F11 |
| Terminer la méthode et s'arrêter dans l'appelant | **Déboguer > Pas-à-pas sortant** | Maj+F11 |
| Exécuter jusqu'au point d'arrêt suivant | **Déboguer > Continuer le débogage** | F5 |
| Arrêter un programme en cours là où il se trouve | **Déboguer > Interrompre** | |
| Terminer le programme | **Déboguer > Arrêter le processus** | Maj+F5 |
| Terminer le débogage et laisser le programme continuer | **Déboguer > Détacher** | |

Quand le programme est arrêté, le menu contextuel de l'éditeur propose aussi **Exécuter jusqu'au curseur** et **Définir l'instruction suivante**.

À partir de la 6.0.1, Ctrl+F10 (Cmd+F10 sous macOS) exécute jusqu'à la ligne du point d'insertion pendant le débogage. Également à partir de la 6.0.1, les documents placés dans leurs propres fenêtres et les groupes d'onglets restent à leur place au début et à la fin du débogage, et le clavier revient au document.

## Des points d'arrêt qui en font plus {#breakpoints-that-do-more}

Cliquez avec le bouton droit sur un point d'arrêt pour choisir quand il arrête le programme :

- **Conditionnel** : seulement si une expression est vraie, comme `i == 2`.
- **Nombre d'accès** : seulement quand la ligne a été atteinte un certain nombre de fois. Écrivez `5`, `>=5`, ou `%3` pour une fois sur trois.
- **Journal** : ne pas arrêter, mais écrire un message dans la sortie.

Le volet **Points d'arrêt** énumère tous les points d'arrêt. Vous pouvez y en désactiver un sans le perdre.

## Examiner le programme {#look-at-the-program}

Ces volets se trouvent dans le menu **Affichage > Déboguer** :

| Volet | Montre |
|---|---|
| **Variables locales** | Les variables de la méthode actuelle |
| **Espions** | Les expressions que vous entrez |
| **Pile des appels** | Les appels qui ont mené à la ligne actuelle ; double-cliquez sur l'un d'eux pour y aller |
| **Threads** | Les threads du programme |
| **Console** | Évalue une expression que vous tapez |
| **Modules chargés** | Les assemblys chargés |

## Choisir ce que F5 démarre {#choose-what-f5-starts}

F5 démarre le projet de démarrage, que vous définissez avec **Projet > Définir comme projet de démarrage**. La liste de la barre d'outils de débogage contient les
profils de son fichier `Properties/launchSettings.json`, qui définissent les arguments, les variables d'environnement et les URL. Pour un projet qui
cible plusieurs plateformes, elle décide aussi de celle qui est exécutée.

Un dossier que vous [ouvrez sans solution](projects.md#open-a-folder) peut être débogué au moyen de son
`.vscode/launch.json`. J'ai essayé une configuration `node` : le bouton **Exécuter** de la barre d'outils a démarré le programme avec ses `args`
et s'est arrêté à un point d'arrêt. Cela nécessite Node.js. Les autres types de configuration n'ont pas été essayés.

## Déboguer un programme déjà en cours d'exécution {#debug-something-that-already-runs}

**Déboguer > Attacher au processus** connecte le débogueur à un programme .NET en cours d'exécution. **Déboguer > Déboguer l'exécutable** démarre un programme
qui ne fait pas partie de la solution. Vous pouvez aussi vous attacher à un processus alors que vous déboguez déjà un programme.

Pour terminer le débogage, choisissez l'une de ces commandes :

| Commande | Un programme auquel vous vous êtes attaché | Un programme qu'OpenDevelop a démarré |
|---|---|---|
| **Déboguer > Arrêter le processus** | Continue | Se termine |
| **Déboguer > Détacher** | Continue | Continue |

Les deux agissent sur tous les programmes que vous déboguez. Un programme attaché continue aussi quand vous fermez OpenDevelop. J'ai essayé les deux commandes sous macOS avec
des applications console, pas sous Windows ni Linux, et je n'ai pas essayé de fermer OpenDevelop.

**Déboguer > Rattacher au processus** s'attache de nouveau au dernier programme, même s'il a été redémarré entre-temps. Je l'ai essayé avec une
application console sous macOS.

## Déboguer plusieurs programmes {#debug-several-programs}

Le débogueur peut déboguer plus d'un programme à la fois, par exemple plusieurs [projets de démarrage](projects.md#the-startup-project),
les services d'une application [Aspire](aspire.md), ou un processus auquel vous vous attachez pendant le débogage. Quand un programme s'arrête, les autres sont mis en pause eux aussi, et **Continuer** les relance tous. Pour laisser les autres s'exécuter, décochez
**Interrompre tous les programmes quand l'un d'eux s'arrête** dans **Outils > Options > Débogage**. Je n'ai pas essayé cette mise en pause.

Les volets du débogueur, **Continuer** et les commandes de pas-à-pas suivent un seul programme. Pour le choisir, utilisez la liste des processus de la
barre d'outils de débogage, ou double-cliquez dessus dans la fenêtre **Processus**. Si un autre programme s'arrête pendant que vous en examinez un, l'IDE
le montre après que vous avez continué.

**Arrêter** met fin au débogage de tous. Ceux auxquels vous vous êtes attaché continuent.

J'ai essayé deux projets de démarrage et deux services d'une application Aspire sous macOS avec une puce Apple, par l'automatisation de l'IDE :
les deux programmes figuraient dans la liste, chacun pouvait être choisi, et **Arrêter** les a terminés. Je me suis aussi attaché à un deuxième programme : **Arrêter** a terminé celui qui avait été démarré, et le programme attaché a continué. Je n'ai pas essayé le cas où un autre programme s'arrête pendant que
vous en examinez un.

## Entrer dans un package {#step-into-a-package}

Le débogueur peut ouvrir le code source d'un package NuGet par SourceLink, quand le package indique où se trouve
son code source. Celui-ci est téléchargé quand vous entrez dans le package ou sélectionnez l'une de ses trames. Je ne l'ai pas essayé.

## Déboguer du code sans source {#decompiled-code}

Vous pouvez déboguer une bibliothèque sans son code source. OpenDevelop la décompile en C#.

1. Mettez le programme en pause, par exemple à un point d'arrêt.
2. La fenêtre **Pile des appels** omet les trames des bibliothèques. Cliquez dedans avec le bouton droit et choisissez **Afficher le code externe**.
   La trame décompilée dans laquelle le programme s'est arrêté figure toujours dans la liste.
3. Double-cliquez sur une trame de la bibliothèque. Le fichier décompilé s'ouvre à l'instruction en cours.
4. Placez des points d'arrêt dans ce fichier, examinez les variables locales ou avancez pas à pas.

L'onglet porte un cadenas et **[decompiled]** après le nom, et la bibliothèque apparaît dans le volet **Projets**. Vous pouvez lire le code mais pas
le modifier. Les points d'arrêt sont aussi atteints quand vous redémarrez le programme. Quand le débogueur trouve les symboles et le code source d'origine de la
bibliothèque, il les montre et ne décompile pas.

Vous pouvez aussi cliquer avec le bouton droit sur une bibliothèque dans la fenêtre **Modules chargés** et choisir **Ouvrir le code décompilé**. Consultez
[Lire un assembly sans son code source](assemblies.md).

**Pas-à-pas détaillé** n'entre dans le code d'une bibliothèque que si **Utiliser 'Seulement mon code' pour le pas-à-pas** est désactivé dans **Outils >
Options > Débogage**. L'option est activée par défaut, et **Pas-à-pas détaillé** reste alors dans votre propre code. Quand elle est désactivée, le débogueur s'arrête aussi dans de petites méthodes auxiliaires de .NET ; **Pas-à-pas sortant** vous ramène en arrière.

Une grande bibliothèque demande du temps à la première utilisation : la bibliothèque principale de .NET a pris de 20 à 25 secondes sur mon ordinateur, et plus de deux minutes dans une machine
virtuelle lente. La barre d'état montre la progression, et **Annuler** l'arrête. Le code n'est alors plus disponible jusqu'à ce que vous redémarriez le débogage.

Si aucun code ne s'ouvre :

- **Décompiler le code sans symboles pendant le débogage** est peut-être désactivé dans **Outils > Options > Décompilateur**. La barre d'état l'indique alors.
- Certaines bibliothèques n'ont pas d'entrée de répertoire de débogage, et OpenDevelop ne peut pas créer de symboles pour elles. Le volet **Sortie** l'indique.

J'ai essayé cela sous macOS et Linux, et les développeurs l'ont essayé sous Windows, avec des bibliothèques de .NET et Newtonsoft.Json.

## Déboguer C# et C++ ensemble {#native-code}

Sous Windows x64, une même session de débogage peut couvrir un programme C# et les bibliothèques C++ qu'il appelle.

1. Générez la bibliothèque C++ avec des informations de débogage, et gardez son fichier `.pdb`.
2. Ouvrez les options du projet C# avec **Projet > Options du projet**. Sur la page **Débogage**, cochez **Déboguer aussi le code natif (C++, sous Windows x64)**.
   L'option est désactivée par défaut.
3. Placez des points d'arrêt dans les fichiers `.cs` et `.cpp`, et appuyez sur F5.

La fenêtre **Pile des appels** montre alors les appels des deux langages dans une seule liste. Les variables locales et les paramètres des fonctions C++ sont montrés avec leurs structures, et **Pas-à-pas détaillé**,
**Pas-à-pas principal** et **Pas-à-pas sortant** passent de C# à C++ et inversement.

L'option est la propriété `EnableUnmanagedDebugging` du projet. Pour l'activer pour un seul profil de lancement, écrivez ceci dans `Properties/launchSettings.json` :

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Ce qu'elle ne fait pas :

- Elle ne fonctionne que sous Windows x64. Sur les autres systèmes, seul le code C# est débogué.
- Elle est destinée aux programmes que vous démarrez avec F5, pas à **Attacher au processus**.
- Vous pouvez examiner les valeurs des variables C++, mais pas les modifier. Un espion ne peut nommer que des variables, des membres et des éléments, comme `a.b->c[1]`.
- Un point d'arrêt dans du code C++ ne peut pas avoir de condition.
- Hot Reload est désactivé. La sortie **Déboguer** l'indique.
- Le programme se termine quand vous arrêtez le débogage. Vous ne pouvez pas vous en détacher.
- Le code C++ sans symboles n'a pas de code source où s'arrêter.

Les bibliothèques C++/CLI, générées avec `/clr`, n'ont pas besoin de cette option : leur code managé est débogué comme du C#.

Les développeurs ont essayé cela dans l'IDE sous Windows x64, avec une version de test de 6.0.0 et le débogueur qui l'accompagne. Je ne l'ai pas essayé.

Pour ouvrir et générer aussi la bibliothèque C++ dans OpenDevelop, consultez [Projets C++](cpp-projects.md).

## Modifier le code pendant l'exécution {#change-code-while-it-runs}

**Déboguer > Démarrer Hot Reload** démarre le programme avec Hot Reload, si ce type de projet le prend en charge. Modifiez le code, puis
choisissez **Déboguer > Appliquer les modifications Hot Reload**. **Outils > Options > Débogage > Général** permet d'appliquer les modifications à chaque enregistrement.
Hot Reload est désactivé pendant que vous [déboguez aussi du code C++](#native-code).

Hot Reload pour C# fonctionne aussi après **Déboguer > Attacher au processus** si le programme a été démarré avec la variable d'environnement
`DOTNET_MODIFIABLE_ASSEMBLIES=debug` et s'il s'agit de la version générée qui se trouve dans le dossier de sortie de votre projet. Je l'ai essayé
sous macOS avec une application console : une modification non enregistrée a été appliquée. Cela n'a pas été exécuté sous Linux. Quand le programme ne peut pas recevoir de modifications, par exemple parce que
la variable manque, la sortie **Déboguer** contient une ligne qui commence par « No Hot Reload: » et donne la raison. Pour les conteneurs, consultez [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Autres fenêtres et commandes {#more-debugger-windows}

J'ai essayé cette partie sur une version de test de 6.0.0 sous macOS avec une puce Apple, avec une petite application
console, par l'automatisation de l'IDE. Ce que je n'ai pas essayé est signalé. Les tests du projet pour ces fonctionnalités s'exécutent sous Windows et macOS. Sous Linux, seul le débogage de base
est vérifié.

**Autres fenêtres.** **Automatique**, **Piles parallèles**, **Mémoire**, **Registres** et **Code Machine** sont nouveaux. **Espion express**
(Maj+F9) évalue une expression et la suit pendant le pas-à-pas. Dans la fenêtre **Threads**, vous pouvez figer des threads, passer de l'un à l'autre
et marquer ceux que vous voulez retrouver ; je n'ai pas essayé le marquage.

- **Tâches** énumère les tâches non terminées du programme : les méthodes `async` qui attendent à un `await`, et les tâches qu'un thread exécute. La liste en haut de
  **Piles parallèles** bascule entre les threads et les tâches.
- **Espion parallèle** montre les valeurs de vos expressions dans chaque appel de la méthode actuelle, sur tous les threads.
- **Explorateur de trace de pile** reçoit une trace de pile que vous collez, par exemple depuis un journal. Double-cliquez sur une ligne pour aller à son code dans la
  solution ouverte. Un chemin d'un autre ordinateur est mis en correspondance d'après le nom du fichier.
- **Arborescence d'éléments visuels en direct** et **Explorateur de propriétés en direct** montrent les éléments d'un programme WPF en cours d'exécution et leurs propriétés. Démarrez le programme avec
  Hot Reload. **Sélectionner un élément** vous permet de cliquer sur un élément du programme pour le trouver dans l'arborescence, et vous pouvez y modifier une valeur locale. Pendant que le
  programme est en pause, elles ne montrent rien de nouveau. Je n'ai pas essayé ces deux fenêtres.

  À partir de la version 6.0.1, quand vous pointez le badge Hot Reload dans la barre de titre du programme en cours d'exécution, il affiche deux boutons pour elles. **Arborescence d'éléments visuels en direct** amène l'IDE au premier plan avec cette fenêtre, et **Sélectionner un élément** démarre ou arrête la sélection d'un élément.

La fenêtre **Registres** contient aussi les registres vectoriels et les registres de contrôle à virgule flottante : `V0` à `V31` sur ARM64, et `XMM0` à `XMM15` sur
x64. Un programme x86 32 bits n'en a pas. Ils ne sont montrés que si la trame supérieure de la pile des appels est sélectionnée. L'info-bulle d'un registre vectoriel l'interprète comme
des doubles, des floats et des entiers. J'ai vu `V0` à `V31` sous macOS avec une puce Apple ; x64 n'a pas été essayé.

**Programmes console dans le Terminal.** Un programme console que vous déboguez s'exécute dans le volet **Terminal**, où vous pouvez taper son entrée. Le volet reste au
premier plan pendant le débogage et après la fin du programme. Pour avoir plutôt la sortie dans la sortie **Déboguer**, désactivez **Exécuter les programmes console dans la fenêtre Terminal, qui
reçoit leurs entrées** dans **Outils > Options > Débogage**. Si le programme
n'a pas pu être démarré, c'est la sortie **Déboguer** qui passe au premier plan, avec la raison. Je n'ai pas essayé un programme
qui ne peut pas être démarré.

Sur macOS et Linux, un programme console que vous démarrez sans le débogueur (Ctrl+F5, sous macOS Alt+F5) s'exécute aussi dans le volet **Terminal**, selon la même option. Sous Windows, il garde sa propre fenêtre de console. **Arrêter le processus** (Maj+F5) n'est pas disponible pour un tel programme : appuyez sur Ctrl+C dans son onglet, ou fermez l'onglet.

**Modifier une valeur.** Dans la fenêtre **Variables locales**, donnez une nouvelle valeur à une variable locale. Vous pouvez aussi y modifier les membres et les éléments
de tableau d'une valeur développée. Les modifier dans **Espions**, **Espion express** et l'info-bulle n'a pas été essayé.

**Trouver une valeur.** **Variables locales**, **Automatique** et **Espions** ont une barre de recherche qui cherche un nom, une valeur ou un type, y compris dans les valeurs développées.
Elle est masquée jusqu'à ce que vous en ayez besoin : appuyez sur Ctrl+F (Cmd+F sous macOS) dans le volet, ou choisissez **Rechercher** dans le menu d'un clic droit à côté des lignes. Échap la ferme et montre de nouveau toutes les valeurs.
**Afficher les valeurs en hexadécimal**, dans le menu contextuel d'une valeur, change la façon dont tous les nombres sont montrés.

**Collections.** Le visualiseur d'une liste ou d'un tableau montre une ligne par élément et une colonne par membre. Vous pouvez filtrer
et trier les lignes et les exporter dans un fichier CSV. Je ne l'ai pas essayé.

**Des points d'arrêt qui en font plus.** Cliquez avec le bouton droit sur un point d'arrêt pour le rendre **Temporaire**, de sorte qu'il soit retiré une fois qu'il a arrêté le programme, pour le limiter à un thread
ou un processus avec **Filtre**, ou pour lui faire **Attendre** un autre point d'arrêt. Donnez des **Étiquettes** aux points d'arrêt pour les regrouper dans la fenêtre **Points d'arrêt**.
La case à cocher d'un groupe active ou désactive tous ses points d'arrêt. **Exporter les points d'arrêt** et **Importer des points d'arrêt** les enregistrent dans un fichier et
les relisent. Je n'ai pas essayé **Filtre** ni **Attendre**.

**Se déplacer dans le programme.** **Forcer l'exécution jusqu'au curseur** va jusqu'à la ligne du curseur et ignore les points d'arrêt en chemin. **Afficher l'instruction suivante** revient à
l'instruction qui sera exécutée ensuite, après que vous avez regardé un autre code. La barre d'outils **Déboguer** énumère les threads et les trames de pile pendant que le programme est en pause. Je n'ai essayé que la première de ces trois possibilités.

**Une deuxième instance.** **Déboguer > Démarrer une nouvelle instance**, dans le menu contextuel d'un projet, le démarre de nouveau à côté des programmes que vous déboguez déjà.

**Générateurs de source.** Un projet de générateur ou d'analyseur avec un profil de lancement `DebugRoslynComponent` démarre avec F5, et
les points d'arrêt qu'il contient sont atteints. Je ne l'ai pas essayé.

**Points d'arrêt et pas-à-pas.** Un point d'arrêt de fonction s'arrête dans une méthode d'après son nom : **Déboguer > Nouveau point d'arrêt de fonction**. Un
point de capture instantanée enregistre les variables sans arrêter le programme, dans la fenêtre **Captures instantanées**. **Déboguer > Pas à pas détaillé spécifique**
énumère les appels de la ligne, et vous choisissez celui dans lequel entrer. **Exécuter jusqu'ici** (Run to Click) montre une flèche à côté d'une ligne pendant que le
programme est en pause, et un clic exécute jusque-là. L'option qui garde les autres threads suspendus pendant le pas-à-pas n'a pas été essayée.

**Dans l'éditeur.** Pendant que le programme est en pause, les valeurs des variables apparaissent dans de petites bulles colorées après les lignes qui les
utilisent : bleu-gris pour une valeur, orange pour une valeur qui a changé depuis le dernier arrêt, et vert clair pour la durée d'un pas. Une valeur qui
ne tient pas dans la largeur de l'éditeur est raccourcie ou omise : un éditeur plus large en montre donc davantage. Pour désactiver les valeurs, décochez **Afficher les
valeurs des variables en fin de ligne pendant le débogage** dans **Outils > Options > Débogage**.

Les PerfTips montrent la durée d'un pas, et une info-bulle de données peut être épinglée à sa ligne. Les chaînes JSON ont un visualiseur
qui les montre sous forme d'arborescence. Ceux pour HTML et les images n'ont pas été essayés.

**Exceptions.** Quand une exception arrête le programme, une carte sous la ligne montre son type et son message, à la place d'une boîte de dialogue.

**Bibliothèques.** Le débogueur cherche les symboles d'origine d'une bibliothèque dans vos dossiers de symboles et, si vous l'activez,
sur des serveurs de symboles. Il montre le code source d'origine avant de recourir à la [décompilation](#decompiled-code). J'ai essayé cela
avec Newtonsoft.Json. Le code source incorporé dans un PDB est montré aussi ; cela n'a pas été essayé.

**Images mémoire.** **Déboguer > Déboguer une image mémoire** ouvre un fichier de vidage, pour que vous puissiez en lire les threads, les piles et les variables.
Le vidage doit provenir du même système d'exploitation et de la même architecture que l'IDE. J'ai ouvert un vidage que le runtime .NET a écrit quand un
programme s'est arrêté à la suite d'un plantage (`DOTNET_DbgEnableMiniDump=1`), et un autre que j'ai enregistré à un point d'arrêt avec **Déboguer > Enregistrer l'image mémoire sous**.

**Seulement mon code.** L'option dans **Outils > Options > Débogage** est activée au départ. Quand
elle est désactivée, **Pas-à-pas détaillé** entre [dans les bibliothèques](#decompiled-code).

## Si un point d'arrêt n'est pas atteint {#if-a-breakpoint-is-not-hit}

- Générez la configuration Debug. Le code Release est optimisé : une ligne peut donc ne plus exister séparément.
- Générez de nouveau si le code a changé depuis la dernière génération.
