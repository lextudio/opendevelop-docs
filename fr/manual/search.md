# Rechercher

**Rechercher > Rechercher...** (Ctrl+Maj+F) ouvre la fenêtre **Rechercher dans les fichiers**. Elle recherche du texte dans les fichiers de votre solution et affiche les correspondances dans le volet **Résultats de la recherche**. Pour renommer un symbole, voir [Modifier du code](editor.md).

Ces étapes ont été essayées sous macOS avec l'exemple TipCalculator de [Votre premier programme OpenAvalon](../ui-framework/first-program.md). La fenêtre et les options ont été réessayées dans une version de test de 6.0.0, comme indiqué ci-dessous ; les tests antérieurs ont été faits dans la 5.9.8.

## La fenêtre Rechercher dans les fichiers {#the-find-in-files-window}

![La fenêtre Rechercher dans les fichiers](../../manual/images/find-in-files.png)

| Champ | Ce qu'il fait |
|---|---|
| **Rechercher** | Le texte à chercher. La liste mémorise les recherches précédentes. |
| **Rechercher dans** | Où chercher : **Document actuel**, **Sélection actuelle**, **Tous les documents ouverts**, **Projet entier** ou **Toute la solution**. |
| **Types de fichiers** | Un modèle de nom de fichier, `*.*` au départ. |
| **Respecter la casse** | Distingue `Percent` de `percent`. Sans elle, les deux correspondent. |
| **Mot entier** | Ne trouve le texte que comme mot entier. |
| **Utiliser les expressions régulières** | Lit le texte comme une expression régulière. |

**Tout rechercher** lance la recherche et répertorie toutes les correspondances. **Rechercher suivant** n'est pas disponible tant que vous n'avez pas saisi de texte. Dans la 6.0, j'ai saisi `Percent` et appuyé trois fois sur **Rechercher suivant**. À chaque fois, l'éditeur a sélectionné la correspondance suivante, sans Respecter la casse : `percent` à la ligne 8, `Percent` à la ligne 18 et `percent` à la ligne 20 de `Tip.cs`. La fenêtre est restée ouverte pendant ce temps. J'ai envoyé F3 une fois depuis un outil de test après avoir fermé la fenêtre ; la sélection n'a pas bougé, mais l'outil n'envoie peut-être pas la touche comme le fait un clavier ; F3 et **Rechercher > Rechercher suivant** ne sont donc pas confirmés.

Les noms de **Rechercher dans** viennent du code source d'OpenDevelop ; la fenêtre montrait cinq entrées, et la recherche dans toute la solution a été essayée. Les options ont été essayées avec une commande de test qui lance la même recherche sur les fichiers ouverts, avec une copie de l'exemple qui avait un fichier `Words.cs` dont la première ligne est `// Percent percent PERCENT PercentX xPercent` :

- Sans **Respecter la casse**, une recherche de `Percent` a trouvé toutes les graphies, y compris `PercentX` et `xPercent`. Avec elle, uniquement la graphie exacte.
- **Mot entier** a écarté `PercentX` et `xPercent`. Avec **Respecter la casse** activé aussi, seul le mot entier exact a été trouvé.
- Avec **Utiliser les expressions régulières**, `a.b` a trouvé `a.b`, `a1b` et `a+b`. Sans elle, uniquement `a.b`. Un motif avec une parenthèse manquante, `(`, a donné l'erreur « Invalid pattern '(' at offset 1. Not enough )'s. » et aucun résultat.
- **Types de fichiers** : dans la 5.9.8, ce champ n'avait aucun effet lors du test. Dans la 6.0, la même commande de test, lancée sur toute la solution et sur les fichiers ouverts, a trouvé des correspondances dans les fichiers `.cs` et `.xaml` avec `*.*` et avec `*.cs;*.xaml`, uniquement dans les fichiers `.cs` avec `*.cs`, uniquement dans les fichiers `.xaml` avec `*.xaml`, et rien avec `*.txt`. J'ai ensuite placé les mêmes modèles dans le champ **Types de fichiers** de la fenêtre elle-même et appuyé sur **Tout rechercher**. Le volet Résultats de la recherche a montré 6 correspondances pour `*.cs`, 2 pour `*.xaml`, 8 pour `*.cs;*.xaml` et aucune pour `*.txt`.


## Le volet Résultats de la recherche {#the-search-results-pad}

Appuyez sur **Tout rechercher**, et le volet **Résultats de la recherche** s'ouvre en bas de la fenêtre.

![Le volet Résultats de la recherche avec les correspondances de Percent](../../manual/images/search-results.png)

La ligne du haut indique ce qui a été cherché et combien de correspondances il y a dans combien de fichiers, par exemple « Occurrences of 'Percent' (8 occurrences in 2 files) ». Chaque correspondance est une ligne avec sa ligne et sa colonne entre crochets, le texte de la ligne avec la correspondance en gras, et le fichier. Sans **Respecter la casse**, la recherche de `Percent` a aussi trouvé `percent`.

L'élément **Outils** du menu Fenêtre répertorie le volet Résultats de la recherche (non essayé sur cette version). Les deux boutons à flèche à la fin de la barre d'outils du volet développent et réduisent tous les groupes. Les deux boutons à icône de loupe au début n'ont pas été essayés.

## Remplacer {#replace}

**Rechercher > Remplacer...** (Ctrl+H) est la même fenêtre pour modifier du texte. J'ai essayé le remplacement avec une commande de test, qui fait le même travail sur le texte de l'éditeur ouvert et n'enregistre pas le fichier :

- Une expression régulière avec un groupe, `foo\((\d+)\)` remplacée par `bar[$1]`, a changé `foo(1)` en `bar[1]` et `foo(22)` en `bar[22]`.
- Avec **Respecter la casse** et **Mot entier**, le remplacement de `Percent` par `Q` n'a changé que l'unique `Percent` isolé, et ni `percent`, ni `PERCENT`, ni `PercentX`, ni `xPercent`.

La fenêtre elle-même, avec ses boutons **Remplacer** et **Tout remplacer**, n'a pas été ouverte pour cette page.
