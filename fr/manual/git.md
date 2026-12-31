# Git

OpenDevelop affiche l'état Git de vos fichiers. Il a aussi deux vues pour un dépôt :

- **[Modifications Git](#stage-and-commit)** indexe et valide vos modifications.
- **[Git Workbench](#git-workbench)** montre le graphe de tous les commits et permet de travailler avec les branches, les tags et les entrées de stash.

Elles utilisent le `git` de votre ordinateur, avec vos paramètres, votre connexion et vos hooks. Si OpenDevelop ne le trouve pas, [définissez son chemin](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Gérer les versions avec Git](walkthroughs/use-git.md), [Fusionner des branches dans Git](walkthroughs/git-branches.md), [Travailler avec GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Ce que montre le volet Projets {#what-the-projects-pad-shows}

Quand le dossier d'une solution est un dépôt Git, un fichier que vous avez modifié porte une petite marque sur son icône dans le volet **Projets**.

![Un fichier modifié marqué dans le volet Projets](../../manual/images/git.png)

## Lignes modifiées dans l'éditeur {#changed-lines-in-the-editor}

Dans un fichier suivi par Git, une barre dans la marge à gauche du code marque les lignes qui diffèrent du dernier commit :

| Couleur | Signification |
|---|---|
| Vert | Lignes que vous avez ajoutées |
| Bleu | Lignes que vous avez modifiées, et la ligne au-dessus de lignes que vous avez supprimées |
| Jaune | Lignes que vous avez modifiées depuis le dernier enregistrement du fichier |

Une ligne ajoutée à côté d'une ligne modifiée est marquée en bleu, comme partie de la modification. Les barres apparaissent aussi pour un fichier qui n'est pas dans la solution ouverte.

Pointer sur une barre est censé montrer dans une info-bulle la version validée de ces lignes ; cela n'a pas été essayé.

## Commandes {#commands}

Faites un clic droit sur une solution, un projet, un dossier ou un fichier dans le volet **Projets**. Ces commandes sont à la fin du menu :

| Pour | Commande | Ce qui s'ouvre |
|---|---|---|
| Valider vos modifications | **Git Commit** | **Modifications Git** |
| Voir ce qui a changé | **Git Diff** | La [comparaison](#compare-a-file) d'un fichier, ou **Modifications Git** pour un dossier |
| Lire l'historique | **Git Show Log** | Le journal dans le volet **Sortie** |
| Voir le graphe du dépôt | **Afficher dans Git Workbench** | **Git Workbench** |

## Indexer et valider {#stage-and-commit}

Ouvrez **Affichage > Modifications Git**. Le volet est à droite.

À partir de la version 6.0.1, si la solution ou le dossier ouvert n'est pas dans un dépôt Git, choisissez **Créer un dépôt Git** dans le volet. Cela crée le dépôt dans ce dossier, ajoute un `.gitignore` pour .NET s'il n'y en a pas, et ne valide rien. La première branche est nommée selon votre paramètre Git `init.defaultBranch`. L'espace de travail doit être [approuvé](first-project.md#open-a-project-you-already-have).

1. Pointez sur un fichier sous **Not staged** et choisissez **Indexer**, ou **Tout indexer** au-dessus de la liste.
2. Écrivez le message de commit.
3. Choisissez **Valider**, ou appuyez sur Ctrl+Entrée dans le message.

Pour corriger le dernier commit, sélectionnez d'abord **Amender**. Si le message est vide, OpenDevelop y place celui du dernier commit.

**Abandonner les modifications** jette ce qui n'est pas indexé. OpenDevelop vous demande confirmation deux fois. Les nouveaux fichiers sont supprimés. C'est irréversible.

Les boutons en haut font un fetch, un pull, un push et un stash. Un nombre sur **Pull** ou **Push** indique combien de commits attendent.

À partir de la version 6.0.1, après une validation, le volet affiche son hachage et son sujet. Dans un dépôt sans dépôt distant, **Fetch**, **Pull** et **Push** sont grisés.

Un fichier apparaît dans la liste dès que vous l'enregistrez, le créez, le supprimez ou le renommez dans OpenDevelop.

## Comparer un fichier {#compare-a-file}

Double-cliquez sur un fichier dans **Modifications Git** ou dans les détails d'un commit. Un onglet montre le fichier entier avant et après, côte à côte. Alt+Bas et Alt+Haut vont à la modification suivante et précédente.

![Modifications Git à droite, et la comparaison de Program.cs](../../manual/images/git-changes.png)

Pour des modifications non validées, vous n'êtes pas obligé de prendre le fichier entier :

- **Une modification :** utilisez les boutons entre les deux côtés pour l'indexer, la désindexer ou l'abandonner.
- **Quelques lignes :** sélectionnez-les, faites un clic droit et choisissez **Indexer les lignes sélectionnées**, **Désindexer les lignes sélectionnées** ou **Abandonner les lignes sélectionnées**.

Un fichier qui n'est pas du texte UTF-8 ne peut être indexé qu'en entier.

## Git Workbench {#git-workbench}

Ouvrez **Affichage > Git Workbench**. Un onglet montre les 300 commits les plus récents avec leurs branches, leurs tags et les entrées de stash. **Charger plus** obtient les plus anciens.

![Le graphe d'un petit dépôt dans Git Workbench](../../manual/images/git-workbench.png)

| Pour | Comment |
|---|---|
| Voir un commit et ses fichiers | Sélectionnez-le |
| Comparer deux commits | Sélectionnez les deux |
| Trouver un commit | Saisissez un message, un auteur, une branche, un tag ou un hachage dans **Rechercher des commits**, et appuyez sur Entrée. Seuls les commits chargés sont parcourus |
| Montrer une seule branche, ou masquer les branches distantes | Utilisez la liste des branches et **Afficher les branches distantes** dans la barre d'outils |
| Créer une branche ou un tag, faire un cherry-pick, un revert, un checkout ou un reset | Faites un clic droit sur un commit |
| Faire un checkout, fusionner, rebaser, pousser, renommer ou supprimer une branche | Faites un clic droit sur son nom dans le graphe. Un double-clic en fait le checkout |
| Appliquer ou supprimer une entrée de stash | Faites un clic droit dessus |

Avant qu'une commande ne fasse perdre du travail, ne réécrive des commits ou ne modifie un dépôt distant, OpenDevelop vous demande confirmation.

Si un fichier ouvert contient du texte non enregistré, un checkout et un reset hard vous demandent d'abord confirmation. **Annuler** conserve le texte.

Si le dépôt a des sous-modules, choisissez-en un dans la liste des dépôts.

### Voir quels tags sont poussés {#see-which-tags-are-pushed}

| Le graphe montre | Le tag |
|---|---|
| `v1.0 \| origin` | Est sur le dépôt distant `origin` |
| `v1.0 \| ↑` | N'est sur aucun dépôt distant |
| `v1.0 \| origin ≠` | Est sur un autre commit sur `origin` |
| `v1.0` | Inconnu. Choisissez **Actualiser** pour interroger le dépôt distant |

Quand vous poussez une branche, OpenDevelop propose les tags que le dépôt distant n'a pas, mais ne les sélectionne pas : un tag peut déclencher une release. Pour pousser ou supprimer un seul tag, faites un clic droit dessus.

## Résoudre les conflits {#resolve-conflicts}

Quand une fusion, un rebase, un cherry-pick ou un revert s'arrête sur un conflit, **Modifications Git** s'ouvre et montre **Continuer** et **Interrompre**.

1. Double-cliquez sur un fichier en conflit. Les deux côtés sont en haut, et le résultat en dessous.
2. Pour chaque conflit, choisissez **Gauche**, **Droite** ou **Les deux** à gauche du résultat, ou modifiez le résultat. Alt+Bas va au conflit suivant, Alt+Haut au précédent.
3. Quand **Conflicts left** vaut 0, choisissez **Marquer comme résolu**. Cela enregistre le fichier, l'indexe et ferme l'onglet.
4. Quand tous les fichiers sont résolus, choisissez **Continuer** dans **Modifications Git**. Après une fusion, cela crée le commit de fusion.

![Trois conflits dans Plant.cs, avec Gauche, Droite et Les deux à côté de chacun](../../manual/images/git-merge.png)

Pour prendre un côté d'un fichier entier, faites un clic droit dessus dans **Modifications Git** et choisissez **Utiliser un seul côté**. C'est aussi la façon de faire pour les images et pour un fichier que l'un des côtés a supprimé.

**Interrompre** revient à l'état antérieur. Les conflits que vous avez résolus sont perdus.

## Options {#options}

Dans **Outils > Options > Git AddIn** :

| Option | Par défaut |
|---|---|
| **Ajouter automatiquement les nouveaux fichiers à Git** | Activé |
| **Retirer automatiquement de Git les fichiers supprimés** | Activé |
| **Chemin de git (vide : le rechercher)** | Vide |
| **Git Workbench : nombre de commits à charger à la fois** | 300 |
| **Git Workbench : demander leurs tags aux dépôts distants à l'ouverture d'un dépôt, pour montrer lesquels sont poussés** | Activé |

## Limites {#limits}

- Dans un dossier auquel vous ne faites pas [confiance](workspace-trust.md), vous pouvez consulter le dépôt, mais pas le modifier : `git` peut démarrer des programmes que le dépôt désigne.
- Il n'y a pas de rebase interactif, et vous ne pouvez ni ajouter ni modifier des dépôts distants.
- La [version web](web.md) a aussi ces vues, pour les dépôts de GitHub. Elle n'a [ni hooks, ni SSH, ni Git LFS](web.md#git).

Les développeurs ont essayé ces vues sous Windows et macOS, et l'onglet qui [résout les conflits](#resolve-conflicts) seulement sous Windows. Je ne les ai pas essayées.

## Autres travaux Git {#other-git-work}

Pour tout le reste, ouvrez le volet **Terminal** et utilisez-y `git`. **Git Workbench** montre le résultat de lui-même. Le terminal démarre dans le dossier du projet sur lequel vous faites un clic droit avec **Ouvrir dans le terminal**.

Pour cloner un dépôt de GitHub, voir [GitHub](github.md).
