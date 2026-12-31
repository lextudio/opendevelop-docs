# Comment le code reçoit ses couleurs

Cette page explique d'où viennent les couleurs de l'éditeur. Pour les modifier, voir [Polices, couleurs et thèmes](appearance.md#colors-of-the-code).

## Deux couches {#two-layers}

Les couleurs d'un fichier viennent de deux couches, l'une par-dessus l'autre.

**La grammaire.** Tout langage coloré, C# compris, est coloré par une grammaire TextMate : le même type de grammaire que VS Code utilise. La grammaire lit le texte et attribue leur catégorie aux mots-clés, chaînes, commentaires et autres parties. Le thème syntaxique sélectionné transforme chaque catégorie en couleur. L'éditeur choisit la grammaire selon l'extension du fichier ; un fichier d'extension inconnue n'a donc pas de couleurs.

**Le service de langage.** Pour C# et quelques autres langages, le service de langage en sait plus que la grammaire : il sait quel nom est une classe, une struct, une méthode ou un champ. Il colore ces noms par-dessus les couleurs de la grammaire.

Le service de langage a besoin du projet et de ses références. Dans une solution en Mode restreint, il ne s'exécute pas ; il ne reste donc que les couleurs de la grammaire ; voir [Pourquoi OpenDevelop demande si vous faites confiance à un dossier](workspace-trust.md).

## Ce que change chaque paramètre {#what-each-setting-changes}

| Paramètre | Change |
|---|---|
| **Editeur de texte > Thème syntaxique** | Les couleurs des deux couches |
| **Editeur de texte > Surlignement** | Les couleurs autour du code : arrière-plan, texte normal, sélection, numéros de ligne, marqueurs |
| **Editeur de texte > Thèmes syntaxiques personnalisés** | Vos propres thèmes pour les deux couches, créés à partir d'une copie ou d'une importation |

Les deux couches tirent leurs couleurs du thème syntaxique. Pour un nom tel qu'une classe ou un paramètre, l'éditeur utilise la première couleur qu'il trouve : la couleur définie dans un thème personnalisé pour ce type de nom, puis la couleur du thème pour le type de code correspondant, puis une couleur fixe.

## Venir de SharpDevelop {#coming-from-sharpdevelop}

SharpDevelop colorait le code avec ses propres définitions `.xshd`. OpenDevelop ne les utilise plus et ne lit pas les fichiers `.xshd`. Un langage sans grammaire TextMate n'a pas de couleurs.
