# Menus et barres d'outils

Vous pouvez afficher et masquer les barres d'outils, créer les vôtres et changer ce qui se trouve dans les menus et sur les barres d'outils. C'est nouveau dans OpenDevelop 6.0.1. Cela concerne la version de bureau ; les versions web, Android et iPad ne l'ont pas.

## Ouvrir la fenêtre Personnaliser {#open}

Il y a trois façons :

- Choisissez **Outils > Personnaliser...**.
- Faites un clic droit sur une barre d'outils ou sur la ligne de menus et choisissez **Personnaliser...**.
- Cliquez sur la flèche à l'extrémité d'une barre d'outils de la fenêtre principale, choisissez **Ajouter ou supprimer des boutons**, puis **Personnaliser...**.

Une modification est appliquée immédiatement ; il n'y a donc pas de **Annuler**. Fermez la fenêtre avec **Fermer**.

## Afficher, masquer et ajouter des barres d'outils {#toolbars}

L'onglet **Barres d'outils** répertorie les barres d'outils. La case à cocher d'une barre d'outils l'affiche ou la masque.

- **Nouveau...** crée une barre d'outils personnelle.
- **Renommer...** et **Supprimer** concernent vos propres barres d'outils.
- **Réinitialiser** rétablit une barre d'outils de l'IDE que vous avez modifiée. Une confirmation est d'abord demandée.

Les barres d'outils des volets ne figurent pas dans cette liste, et vous ne pouvez pas les modifier.

## Modifier les menus et les barres d'outils {#commands}

Dans l'onglet **Commandes**, choisissez ce que vous voulez modifier : **Barre de menus** avec la barre de menus ou l'un de ses sous-menus, ou **Barre d'outils** avec une barre d'outils. La liste montre ce qu'elle contient.

| Bouton | Ce qu'il fait |
|---|---|
| **Ajouter une commande...** | Place une commande devant l'entrée sélectionnée. Choisissez-la dans une catégorie ou recherchez-la. |
| **Supprimer** | Retire l'entrée sélectionnée. |
| **Monter**, **Descendre** | Déplace l'entrée sélectionnée. |
| **Commencer un groupe** | Place une ligne de séparation devant l'entrée sélectionnée, ou la retire. |
| **Tout réinitialiser** | Rétablit tous les menus et toutes les barres d'outils et supprime vos propres barres d'outils. Une confirmation est d'abord demandée. |

La touche Suppr retire aussi l'entrée sélectionnée, et Alt avec la touche de direction Haut ou Bas la déplace.

Vous pouvez ajouter les commandes du menu principal, des barres d'outils de la fenêtre principale et des fenêtres Outil. Les commandes des menus contextuels ne sont pas proposées.

Une commande que vous retirez d'un menu ou d'une barre d'outils conserve son raccourci clavier. Pour changer les raccourcis, choisissez **Clavier...**, qui ouvre **Outils > Options > Clavier**. Voir [Raccourcis clavier](shortcuts.md).

## Boutons d'une barre d'outils {#add-or-remove-buttons}

Pour modifier rapidement une barre d'outils, cliquez sur la flèche à son extrémité et choisissez **Ajouter ou supprimer des boutons**. Une coche indique ce qui se trouve sur la barre d'outils. La liste reste ouverte ; vous pouvez donc changer plusieurs boutons.

## Déplacer une barre d'outils {#move}

Faites glisser une barre d'outils par la poignée à son extrémité gauche. Vous pouvez la placer n'importe où dans une ligne, y compris en premier, ou sur une ligne à elle.

## Si tout est masqué {#get-back}

Faites un clic droit sur la ligne de la barre de menus et choisissez **Personnaliser...**. Cela fonctionne aussi quand toutes les barres d'outils sont masquées et tous les menus vides.

## Où les modifications sont conservées {#where}

Vos modifications sont dans le fichier `CommandBars.xml` du [dossier des paramètres](windows.md#where-layouts-are-stored). Il ne contient que ce qui diffère de l'IDE tel qu'il est ; une version ultérieure peut ainsi ajouter ses propres commandes.
