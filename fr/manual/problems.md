# Erreurs et tâches

Deux volets répertorient les problèmes et le travail en cours dans votre code : **Liste d'erreurs** pour ce que le compilateur a trouvé, et **Liste des tâches** pour les commentaires comme `TODO`. Pour la génération elle-même, voir [Génération](building.md).

Ces étapes ont été essayées sous macOS dans OpenDevelop 5.9.8 avec l'exemple TipCalculator de [Votre premier programme OpenAvalon](../ui-framework/first-program.md). Là où le texte mentionne 6.0, je l'ai réessayé dans une version de test de 6.0.0.

## Liste d'erreurs {#error-list}

![Le volet Liste d'erreurs avec ses trois boutons](../../manual/images/error-list-pad.png)

Le volet a trois boutons en haut. Chacun indique le nombre d'entrées : **Erreurs**, **Avertissements** et **Messages**. Le tableau en dessous comporte les colonnes `!` (le type d'entrée), **Ligne**, **Description**, **Fichier** et **Chemin**.

Deux listes déroulantes restreignent la liste :

| Liste déroulante | Choix |
|---|---|
| **Portée** | Solution entière, Documents ouverts, Projet actuel, Document actuel |
| **Source** | Build + analyse en direct, Build uniquement, Analyse en direct uniquement |

Les entrées de build viennent de la dernière génération. Les entrées d'analyse en direct viennent du service de langage pendant la saisie. Une erreur que les deux signalent n'est répertoriée qu'une fois. Dans la 6.0, j'ai vérifié le filtre au moyen de l'automatisation de l'IDE avec une erreur de génération, et non en choisissant dans les listes déroulantes.

J'ai placé une ligne erronée dans `Tip.cs` :

```csharp
int broken = "text";
```

L'éditeur la souligne en rouge pendant la saisie. Après une génération, le volet a affiché dans la 6.0 « 1 Errors, 0 Warnings, 0 Messages » et une ligne : « Cannot implicitly convert type 'string' to 'int' (CS0029) » avec sa ligne et sa colonne. Dans la 5.9.8, la même erreur était répertoriée deux fois, parce que `dotnet build` réaffiche chaque diagnostic dans son résumé final et que l'IDE lisait les deux lignes ; la 6.0 ne la répertorie qu'une fois. Le premier essai utilisait un projet ciblant Windows sous macOS ; la génération s'y arrêtait tôt avec un avertissement NETSDK1100, et j'ai ajouté `<EnableWindowsTargeting>true</EnableWindowsTargeting>` au projet pour atteindre le compilateur.

Ouvrez le volet avec **Affichage > Liste d'erreurs**. Un double-clic sur une entrée mène au code, comme dans [Génération](building.md#errors-and-output). Dans la 6.0, un double-clic sur l'erreur ci-dessus a ouvert `Tip.cs` avec le point d'insertion à la ligne 7, colonne 18 ; le premier clic ne faisait que sélectionner la ligne. Dans la Liste des tâches, cela fonctionnait aussi, comme indiqué plus bas.

## Liste des tâches {#task-list}

![Le volet Liste des tâches avec un TODO et un HACK](../../manual/images/task-list.png)

Le volet **Liste des tâches** rassemble les commentaires qui commencent par une balise. J'ai placé ces deux lignes dans `Tip.cs` :

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Le volet les a répertoriées toutes deux avec leur ligne (7 et 8), le texte et le fichier. Les colonnes sont `!`, **Ligne**, **Description**, **Fichier** et **Chemin**. Un double-clic sur la ligne `TODO` a placé le point d'insertion à la ligne 7, colonne 5, dans l'éditeur.

### Balises {#tags}

Il y a un bouton par balise en haut du volet : `TODO`, `HACK`, `FIXME`, `UNDONE` et `NOTE`. Un bouton enfoncé affiche les commentaires de cette balise. Avec `TODO` désactivé, la liste ne conservait que l'entrée `HACK`. **Outils > Options** a une page **Liste des tâches** pour les balises elles-mêmes ; voir [Options](options.md). Cette page répertorie les cinq balises dans sa **Liste des jetons**, avec la zone **Nom** et les boutons **Ajouter**, **Changer** et **Retirer**. Pour ajouter une balise de votre cru, saisissez-la dans la zone et appuyez sur **Ajouter**. Dans la 6.0, j'ai ajouté `MYTAG`, et un commentaire `// MYTAG: three` est apparu dans le volet. Je l'ai ajoutée au moyen de l'automatisation de l'IDE et n'ai pas redémarré l'IDE pour vérifier qu'elle reste.

### Quels commentaires sont trouvés {#which-comments-are-found}

Dans la 6.0, j'ai essayé ces commentaires dans un fichier C#, dans un fichier se terminant par `.vb`, dans un fichier se terminant par `.txt` et dans un fichier XAML. Le volet était réglé sur le fichier actif :

| Commentaire | Répertorié |
|---|---|
| `// TODO: text` et `//TODO no space` | Oui |
| `int a; // TODO: text` après du code | Oui |
| `//   TODO: text` avec plusieurs espaces | Oui |
| `// TODO` sans texte | Oui, avec le texte `TODO` |
| `var u = "http://x"; // TODO: y` | Oui |
| `// todo: text` en minuscules | Non |
| `/* TODO: text */` | Non |
| `/// <summary>TODO: text</summary>` | Non |
| `// not a TODO: text`, avec la balise au milieu | Non |
| `"TODO: text"` dans une chaîne | Non |
| `<!-- TODO: text -->` en XAML | Non |
| `' TODO: text` et `REM TODO: text` en Visual Basic | Oui |
| `' HACK: text` en Visual Basic | Oui |
| `// TODO: text` dans un fichier `.txt` | Oui |

La balise doit donc commencer le commentaire, en majuscules. Dans la 5.9.8, les commentaires Visual Basic n'étaient pas trouvés, et une ligne avec `//` dans une chaîne avant le commentaire n'était pas répertoriée ; les deux fonctionnent dans la 6.0. Une tabulation avant la balise n'a pas été réessayée.

### La liste ne suit pas toutes les modifications {#the-list-does-not-follow-every-edit}

Quand j'ai saisi `// TODO: live` puis une touche Entrée finale dans un fichier, l'entrée est apparue immédiatement. Quand j'ai ensuite annulé la saisie, l'entrée est restée dans la liste, avec un texte erroné : elle affichait `TODO: liveusing System.ComponentModel;`, ce qui réunit l'ancien commentaire et la ligne qui le suivait. Elle a disparu quand les fichiers ont été de nouveau analysés, ce que j'ai fait avec une commande de test. Dans la 5.9.8, un fichier était de nouveau analysé quand vous l'ouvriez, appuyiez sur Entrée dedans, et dans quelques autres cas ; je n'ai pas vérifié quels autres cas comptent encore dans la 6.0. L'enregistrement du fichier n'a pas été essayé cette fois. Si une entrée n'est plus à jour, rouvrez le fichier. Dans la 5.9.8, appuyer sur Entrée dans le fichier fonctionnait aussi.

### Portée {#scope}

La zone à gauche des boutons indique où le volet cherche. Elle affichait **Solution**. Le volet connaît ces portées : solution, projet, tous les fichiers ouverts, le fichier actif, l'espace de noms et la classe actuelle. Régler la portée sur le fichier actif a conservé les deux entrées, puisque les deux commentaires sont dans le fichier qui était ouvert. Je l'ai réglée par une commande de test. Ouvrir la liste d'un clic et choisir une entrée n'a pas changé la portée lors de mon test ; je ne peux donc pas dire comment elle se comporte à la souris.
