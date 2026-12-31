# Utiliser OpenDevelop à la place d'ILSpy

[ILSpy](https://github.com/icsharpcode/ILSpy) est le décompilateur .NET open source. OpenDevelop intègre dans l'IDE son moteur et la plupart de ses fonctions ; vous pouvez donc étudier une bibliothèque compilée sans autre programme.

Commencez par [Lire un assembly sans son code source](assemblies.md) : la page explique comment ouvrir un assembly, lire son code et l'enregistrer. La présente page traite des fonctions que vous connaissez dans ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Regarder dans du code sans sa source](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Ce qui a été déplacé dans la 6.0 {#moved}

Avant la 6.0, le décompilateur d'OpenDevelop avait son propre volet **Assemblies**. Désormais :

| Dans ILSpy et avant la 6.0 | À partir de la 6.0.0 |
|---|---|
| L'arborescence des assemblys | Le volet **Projets**. Chaque assembly est un projet en lecture seule |
| Les espaces de noms, types et membres dans l'arborescence | [Sous l'assembly](assemblies.md#find-a-type) dans le volet **Projets** |
| Les types de base et types dérivés dans l'arborescence | Sous chaque type. Aussi **Trouver les symboles de base** et **Trouver les symboles dérivés** dans le menu de l'éditeur |
| **Metadata**, **Références** et **Ressources** | Sous l'assembly dans le volet **Projets** |
| Le menu d'un assembly | Le menu de l'assembly dans le volet **Projets** |
| Les volets **Rechercher** et **Analyser** | Les mêmes volets |

La barre d'outils du décompilateur contient la recherche, les listes d'assemblys, le langage, la version de C# et **Options...**. **Fenêtre > Appliquer la disposition des fenêtres > Disposition du décompilateur** place le volet **Rechercher** au-dessus du code et le volet **Analyser** en dessous.

## Rechercher {#search}

Choisissez le bouton de recherche de la barre d'outils du décompilateur et saisissez un nom. Un préfixe restreint la recherche :

| Préfixe | Trouve |
|---|---|
| `t:` | les types, par exemple `t:JsonConvert` |
| `m:` | les membres |
| `n:` | les espaces de noms |
| `a:` | les assemblys |
| `c:` | les constantes |
| `/.../` | les noms qui correspondent à une expression régulière |
| `inassembly:` et `innamespace:` | uniquement dans cet assembly ou cet espace de noms |

Pour la dernière ligne, vous n'avez pas besoin de saisir : faites un clic droit dans le code et choisissez **Limiter la recherche à cet assembly** ou **Limiter la recherche à cet espace de noms**. Un double-clic sur un résultat ouvre le fichier du projet au bon endroit.

La recherche porte sur les assemblys ouverts. Pour inclure les bibliothèques qu'utilise un assembly, faites un clic droit sur l'assembly et choisissez **Charger les dépendances**.

## Lire l'IL {#read-il}

Faites un clic droit sur un type ou une méthode dans le code et choisissez **Afficher l’IL**. Pour une méthode, **Afficher l’IL avec C#** place aussi les instructions C# entre les instructions IL.

La liste des langages de la barre d'outils du décompilateur propose aussi **C#**, **IL** et **IL with C#**. Elle vaut pour ce que le décompilateur montre lui-même ; les fichiers d'un projet restent en C#.

## Trouver où quelque chose est utilisé {#find-where-something-is-used}

Faites un clic droit sur un type ou un membre dans le code et choisissez **Analyser**. Le volet **Analyser** montre des groupes tels que **Used By**, **Uses**, **Implements** et **Implemented By** ; lesquels dépendent de ce que vous avez choisi. Ouvrez un groupe pour lancer sa recherche. Le groupe affiche alors le nombre de résultats et la durée, par exemple **Used By (3 in 57ms)**. Un groupe qui ne trouve rien reste vide et n'affiche aucun nombre.

Un double-clic sur un résultat ouvre le code. Pour retirer un symbole du volet, faites un clic droit dessus et choisissez **Retirer**.

## Métadonnées et ressources {#metadata}

Ouvrez l'assembly dans le volet **Projets**. **Metadata** contient les en-têtes et les tables du fichier, qui s'ouvrent chacun sous forme de grille. **Références** indique de quel fichier chaque bibliothèque a été chargée. **Ressources** contient les fichiers incorporés.

Une ressource XAML compilée (`.baml`) s'ouvre sous forme de XAML, y compris sous macOS et Linux. Là, le SDK .NET fournit les assemblys de référence de Microsoft pour WPF et peut les télécharger depuis NuGet la première fois. Vous avez besoin du SDK .NET, mais pas du réseau : sans les assemblys de référence, le XAML s'ouvre quand même, seulement avec plus de texte que l'original.

Pour enregistrer ce que montre un élément, faites un clic droit dessus et choisissez **Save Code...**. Pour plusieurs références sélectionnées, **Decompile to new tab** les montre dans un seul document.

**Save Code...** dans le menu d'une ressource `.baml` enregistre le fichier compilé, et non le XAML. Enregistrez l'assembly en tant que projet pour obtenir des fichiers `.xaml`.

## Autres éléments du menu d'un assembly {#assembly-menu}

| Élément de menu | Ce qu'il fait |
|---|---|
| **Comparer avec...** | Compare l'assembly avec un autre fichier. Pour deux assemblys ouverts, sélectionnez les deux et choisissez **Comparer** |
| **Créer un diagramme...** | Écrit un diagramme des types sous forme de page web |
| **Générer un PDB portable** | Écrit les symboles d'un assembly qui n'en a pas |
| **Sélectionner un PDB...** | Utilise le PDB que vous choisissez, et les variables locales reprennent ses noms |
| **Définir le framework cible...** et **Réinitialiser le framework cible** | Indique pour quel framework les références de l'assembly sont recherchées |
| **Extraire toutes les entrées du package** | Écrit dans un dossier les fichiers contenus dans un programme en fichier unique. **Extract package entry** en écrit un seul |
| **Ouvrir le dossier conteneur dans l'Explorateur** et **Ouvrir dans le terminal** | Accède au dossier du fichier |
| **Recharger** | Relit le fichier, par exemple après une génération |

## Listes d'assemblys et options {#toolbar}

Une liste d'assemblys est un ensemble nommé d'assemblys ouverts. Choisissez-en une dans la barre d'outils du décompilateur, et OpenDevelop ferme les assemblys qui n'en font pas partie. **Gérer les listes d'assemblys** permet d'ajouter et de supprimer des listes.

**Options...** ouvre **Outils > Options** à la page **Décompilateur**.

## Options du décompilateur {#options}

**Outils > Options > Décompilateur** contient la version de C# et tous les commutateurs du décompilateur, en groupes selon la version de C# qui a apporté la fonctionnalité, suivis d'autres groupes. Saisissez du texte dans la zone **Filtre** pour trouver un commutateur. **Rétablir les valeurs par défaut** place les valeurs par défaut du décompilateur dans la page, et **OK** les enregistre. Après **OK**, les assemblys ouverts sont décompilés à nouveau.

**Outils > Options > Décompilateur > Affichage** contient :

- **Retrait** : tabulations ou espaces, taille de tabulation et taille de retrait ;
- **Options d’affichage de la décompilation** : informations des symboles de débogage, décalages et octets bruts avant chaque instruction, et blobs d'attributs personnalisés décodés ;
- **Options de l’arborescence** : jetons de métadonnées, tables de métadonnées vides et espaces de noms imbriqués ;
- **Autres options** : tri des résultats de recherche par pertinence.

Les numéros de ligne, le retour automatique à la ligne et les paramètres semblables d'ILSpy n'y sont pas. Le code décompilé s'ouvre dans l'éditeur de l'IDE, qui a ses propres options.

## Choisir la langue de l'interface {#language}

OpenDevelop reprend la langue de votre système ; vous pouvez aussi la choisir dans **Outils > Options**. Les fonctions du décompilateur la suivent. Les traductions sont automatiques et aucun locuteur natif ne les a relues.

## Non essayé {#not-tried}

J'ai essayé les fonctions sous macOS et Linux, surtout au moyen de l'automatisation de l'IDE. Non essayés : les boutons des listes d'assemblys, et les tables de métadonnées sous Windows.

## Voir aussi {#see-also}

- [Lire un assembly sans son code source](assemblies.md)
- [Déboguer du code sans source](debugging.md#decompiled-code)
