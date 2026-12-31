# Lire un assembly sans son code source {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop affiche un programme ou une bibliothèque .NET compilés sous forme de code C#. Servez-vous-en pour voir comment fonctionne une bibliothèque que vous utilisez, ou pour examiner un programme que vous avez généré. Le décompilateur est le moteur d'[ILSpy](https://github.com/icsharpcode/ILSpy).

Un assembly s'ouvre comme un projet en lecture seule dans le volet **Projets**. Le volet **Assemblies** des versions antérieures a disparu. Pour d'autres fonctions du décompilateur, comme **Analyser**, les tables de métadonnées et la comparaison, voir [Utiliser OpenDevelop à la place d'ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Regarder dans du code sans sa source](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Ouvrir un assembly {#open-an-assembly}

1. Choisissez **Fichier > Ouvrir > Assembly...**.
2. Sélectionnez un ou plusieurs fichiers `.dll` ou `.exe`, un package NuGet (`.nupkg`) ou un programme publié en fichier unique.

Vous n'avez besoin d'aucune solution pour cela. Si une solution est ouverte, l'assembly apparaît à côté de ses projets.

Un package peut contenir la même bibliothèque pour plusieurs versions de .NET. OpenDevelop demande alors quels **Assemblys à ouvrir**, et celui destiné au .NET le plus récent est déjà sélectionné. Si vous en ouvrez deux, ils portent le même nom dans le volet **Projets** ; les premières lignes de chaque fichier indiquent de quel assembly il provient.

### Autres façons d'y accéder {#other-ways-in}

- **Fichier > Ouvrir > Ouvrir depuis un processus en cours d'exécution...** répertorie les programmes .NET qui s'exécutent sous votre compte. Sélectionnez-en un pour voir ses assemblys, puis ajoutez ceux que vous voulez, ou choisissez **Ajouter l'assembly d'entrée**.
- **Fichier > Ouvrir > Ouvrir l'assembly depuis le GAC...** n'existe que sous Windows.
- **Aller à la définition** sur un type ou un membre d'une bibliothèque ouvre son code quand il n'y a pas de source.
- Pendant le débogage, ouvrez un frame qui n'a pas de source. Voir [Déboguer du code sans source](debugging.md#decompiled-code).

Les assemblys que vous avez ouverts vous-même s'ouvrent à nouveau au démarrage suivant. Ceux qu'OpenDevelop a ouverts pour une définition, non. Pour en fermer un, faites un clic droit dessus dans le volet **Projets** et choisissez **Fermer**.

## Trouver un type ou un membre {#find-a-type}

Développez l'assembly dans le volet **Projets** pour voir ses espaces de noms. Développez un espace de noms pour voir ses types, et un type pour voir ses membres. Un type a aussi **Base Types** et, si d'autres types peuvent en dériver, **Derived Types**.

- Cliquez une fois sur un type ou un membre pour voir quel fichier contient son code. Le dossier **Source** s'ouvre, et un cadre marque le fichier. L'élément sur lequel vous avez cliqué reste sélectionné, et aucun fichier ne s'ouvre.
- Double-cliquez sur un type ou un membre pour ouvrir son code à la bonne ligne.
- Faites un clic droit dessus et choisissez **Afficher dans le code source** pour accéder au fichier dans le volet. Le même menu propose **Analyser**, **Decompile to new tab** et **Save Code...**.

Le dossier **Source** contient tous les fichiers C# de l'assembly, un par type, et il est d'abord fermé. Le fichier que vous avez dans l'éditeur y est aussi marqué.

<a id="the-toolbar"></a>

## Lire le code {#read-the-code}

Ouvrez un type, ou un fichier dans **Source**. Son onglet porte un cadenas et **[decompiled]** après le nom. Vous pouvez lire et copier le code, mais pas le modifier.

Les premières lignes indiquent d'où vient le code : l'assembly et sa version, le fichier ou le package, ainsi que les versions du moteur de décompilation et d'OpenDevelop. Quand l'assembly a un PDB, les variables locales conservent les noms de sa source.

- **Aller à la définition** et **Trouver les références** fonctionnent comme dans votre propre code. **Trouver les références** va aussi entre votre code et un assembly ouvert, dans les deux sens.
- **Trouver les symboles de base** et **Trouver les symboles dérivés** répertorient les types au-dessus et au-dessous d'un type.
- **Rechercher dans Microsoft Docs...** ouvre la documentation d'un type ou d'un membre .NET dans votre navigateur web.
- **Afficher l’IL** ouvre l'[IL](ilspy.md#read-il) d'un type ou d'une méthode.

Ces éléments sont dans le menu qu'ouvre un clic droit sur un nom. La première fois, le menu peut ne pas contenir **Aller à la définition**, **Trouver les références** et les deux qui suivent, car OpenDevelop recherche encore le nom. Ouvrez à nouveau le menu.

## L'enregistrer comme projet {#save-as-a-project}

Faites un clic droit sur l'assembly dans le volet **Projets** et choisissez **Enregistrer en tant que projet C#...**, puis sélectionnez un dossier. OpenDevelop y crée un dossier portant le nom de l'assembly. Si ce dossier existe et n'est pas vide, rien n'est enregistré. Pour enregistrer plusieurs assemblys ensemble, sélectionnez-les et choisissez **Enregistrer en tant que solution...**.

Un message indique combien de parties n'ont pas pu être décompilées. Les ressources sont aussi enregistrées, et le XAML compilé redevient des fichiers `.xaml`.

Le code enregistré est un point de départ et peut ne pas se générer sans modifications. Le projet d'une bibliothèque .NET Standard peut référencer des fichiers du runtime .NET de votre ordinateur. S'il ne se génère pas, remplacez ces références par les packages NuGet qu'utilise la bibliothèque.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Options {#options}

**Outils > Options > Décompilateur** définit la version de C# et le style du code. Après **OK**, les assemblys ouverts sont décompilés à nouveau. Voir [les options du décompilateur](ilspy.md#options).

Décochez **Décompiler le code sans symboles pendant le débogage** si vous ne voulez pas de code décompilé pendant une session de débogage.

## Essayé et non essayé {#tried-and-not-tried}

J'ai essayé ces étapes sous macOS et Linux avec Newtonsoft.Json, Serilog, les bibliothèques de .NET et mes propres programmes, surtout au moyen de l'automatisation de l'IDE. Sous Windows, les développeurs ont essayé l'ouverture depuis le GAC et depuis un processus en cours d'exécution.

J'ai essayé les types et les membres dans le volet **Projets** avec Newtonsoft.Json dans une version de test de 6.0.0 sous macOS, au moyen de l'automatisation, pas avec une vraie souris.
