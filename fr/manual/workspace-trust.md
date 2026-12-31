# Pourquoi OpenDevelop demande si vous faites confiance à un dossier

Quand vous ouvrez une solution depuis un dossier nouveau pour lui, OpenDevelop demande si vous faites confiance à ce dossier. Cette page explique pourquoi. La manière de répondre est dans [Votre premier projet](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Ouvrir un projet que vous avez déjà](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Ouvrir un projet peut exécuter son code {#opening-a-project-can-run-its-code}

Une solution est plus que du texte. Plusieurs choses qu'un IDE en fait exécutent du code venu avec la solution :

| Travail | Exécute du code du dossier parce que |
|---|---|
| Restauration et génération | MSBuild exécute les cibles et les tâches que nomment les fichiers projet |
| Analyse du code | Les analyseurs Roslyn et les générateurs de source sont chargés dans l'IDE |
| Exécution, débogage et tests | Le programme et ses tests sont démarrés |
| Concepteurs | La vue de conception charge les assemblys du projet et exécute les constructeurs de ses contrôles |
| Services de langage | La complétion et les erreurs ont besoin des références, ce qui démarre les hôtes de langage |
| Terminal | Un shell démarre dans le dossier |

Un dossier d'origine inconnue peut donc faire n'importe quoi sur votre ordinateur dès que l'un de ces travaux démarre.

## Mode restreint {#restricted-mode}

Si vous ne faites pas confiance au dossier, OpenDevelop ouvre la solution en Mode restreint. Aucun des travaux ci-dessus ne s'exécute : vous pouvez lire et modifier les fichiers, avec les couleurs de la grammaire seulement, et rien n'est généré ni démarré. Le Terminal l'indique dans la barre d'état. **Restaurer les packages** et **Exécuter sans débogueur** vérifient aussi l'approbation.

Une décision de confiance couvre le dossier et tout ce qu'il contient. OpenDevelop ne vous laisse pas approuver un lecteur entier ni votre dossier utilisateur, car cela couvrirait beaucoup trop.
