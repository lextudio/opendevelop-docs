# Marque-pages

Un marque-page marque une ligne à laquelle vous voulez revenir. Le volet **Marque-pages** les répertorie tous, et ses boutons permettent de passer de l'un à l'autre.

Ces étapes ont été essayées sous macOS dans OpenDevelop 5.9.8 avec l'exemple TipCalculator de [Votre premier programme OpenAvalon](../ui-framework/first-program.md). Là où le texte mentionne 6.0, je l'ai réessayé dans une version de test de 6.0.0.

## Poser un marque-page {#set-a-bookmark}

Placez le point d'insertion sur une ligne et appuyez sur Ctrl+M, ou choisissez **Rechercher > Activer/Désactiver un marque-page**. Une icône de marque-page apparaît dans la marge à gauche du numéro de ligne. Appuyez de nouveau sur Ctrl+M sur la même ligne pour le retirer.

![Deux marque-pages dans Tip.cs et le volet Marque-pages](../../manual/images/bookmarks.png)

Lors du test, des marque-pages ont été posés aux lignes 10 et 21 de `Tip.cs` avec Ctrl+M. L'icône est apparue à la ligne 10 et le volet **Marque-pages** a répertorié `Tip.cs @line 10` et `Tip.cs @line 21`.

## Le volet Marque-pages {#the-bookmarks-pad}

Le volet s'ouvre depuis l'élément **Outils** du menu Fenêtre. Sa barre d'outils comporte cinq boutons, de gauche à droite :

| Bouton | Ce qu'il fait |
|---|---|
| Activer/désactiver un marque-page à la ligne actuelle | Comme Ctrl+M. |
| Aller au marque-page précédent | Déplace le point d'insertion jusqu'au marque-page précédent. |
| Aller au marque-page suivant | Déplace le point d'insertion jusqu'au marque-page suivant. |
| Supprimer marque-page | Supprime le marque-page sélectionné. |
| Delete all bookmarks in all buffers | Supprime tous les marque-pages, dans tous les fichiers ouverts. |

Avec le point d'insertion à la ligne 1, **Aller au marque-page suivant** l'a déplacé à la ligne 10 puis à la ligne 21, et **Aller au marque-page précédent** l'a ramené à la ligne 10. La barre d'état montrait la ligne. **Supprimer marque-page** a supprimé le marque-page sélectionné et conservé l'autre. **Delete all bookmarks in all buffers** a vidé la liste. Ctrl+M sur une ligne qui avait déjà un marque-page l'a retiré.

Quand j'ai ajouté trois lignes en haut du fichier dans la 6.0, l'icône de la marge est descendue avec sa ligne. Le volet **Marque-pages** a suivi : les marque-pages qui étaient aux lignes 12 et 21 ont été répertoriés comme `@line 15` et `@line 24` après la modification. Dans la 5.9.8, le volet conservait les anciens numéros de ligne. Lors du test, le volet répertoriait la ligne la plus tardive en premier, `@line 21` avant `@line 12`, et `@line 24` avant `@line 15`. Le double-clic sur une entrée du volet n'a pas été essayé après une telle modification.

Le menu **Rechercher** a les mêmes commandes : **Activer/Désactiver un marque-page**, **Marque-page précédent**, **Marque-page suivant** et **Effacer les marque-pages**. Le menu affiche Ctrl+virgule et Ctrl+point pour le marque-page précédent et le suivant. Dans la 6.0, j'ai envoyé Ctrl+point deux fois et Ctrl+virgule une fois comme frappes depuis un outil de test, avec le point d'insertion sur une ligne qui avait un marque-page et un autre marque-page au-dessous. Le point d'insertion ne s'est pas déplacé vers l'autre marque-page ; les caractères `.` et `,` ont été saisis dans le fichier. Je ne peux pas dire si les touches fonctionnent sur un vrai clavier, car l'outil de test ne les envoie peut-être pas comme le fait un clavier.
