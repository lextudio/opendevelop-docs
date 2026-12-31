# Automatiser OpenDevelop

OpenDevelop héberge un agent DevFlow. Un script peut démarrer l'IDE, ouvrir un projet, le générer et lire le résultat. La documentation d'OpenDevelop s'en sert pour réaliser ses captures d'écran et vérifier que chaque commande de menu et chaque raccourci nommés par le manuel existent. Les scripts se trouvent dans le dossier `tests` du [dépôt de documentation](https://github.com/lextudio/opendevelop-docs).

## Démarrer l'IDE pour un script {#start-the-ide-for-a-script}

Démarrez le programme avec ces paramètres :

| Paramètre | Pourquoi |
|---|---|
| Variable d'environnement `DEVFLOW_AGENT_PORT=<port>` | Le port de l'agent. La valeur par défaut est 9299. |
| Variable d'environnement `OD_TEST_MODE=1` | Ignore l'écran de démarrage et les questions de premier lancement. |
| Argument `-configdir:<folder>` | Un nouveau dossier pour les paramètres, afin que vos propres paramètres ne soient ni lus ni modifiés. |
| Argument `-addindir:<folder>` | Charge un add-in supplémentaire depuis un dossier. Facultatif. |

Choisissez un port libre, attendez que l'agent réponde à `GET /api/v1/agent/status`, puis patientez encore quelques secondes : une requête pendant le démarrage peut bloquer l'IDE.

## Actions de l'IDE {#actions-of-the-ide}

L'IDE propose plus de 500 actions personnalisées. `GET /api/v1/invoke/actions` les répertorie. Leurs noms commencent par `od.`. Voici quelques-unes de celles que ces pages ont utilisées :

| Action | Ce qu'elle fait |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Ouvrir la fenêtre Nouveau projet, la remplir et la valider. |
| `od.open-solution`, `od.open-file` | Ouvrir une solution et un fichier. |
| `od.build-solution` | Générer et renvoyer les erreurs. |
| `od.run-project`, `od.run-output` | Exécuter le projet de démarrage et lire sa sortie console. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Déboguer. |
| `od.menu.describe-path` | Répertorier les éléments de menu sous un chemin de l'arbre AddIn, comme `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | Le volet Tests unitaires. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Manipuler les concepteurs visuels. |

Une action s'appelle avec `POST /api/v1/invoke/actions/<name>` et le corps `{"args":[...]}`. Dans la réponse, vérifiez `success` et `returnValue` ; l'absence de réponse ne signifie pas la réussite.

L'arborescence des fenêtres et des contrôles de l'IDE se trouve à `GET /api/v1/ui/tree`. Ses limites sont relatives au contenu de la fenêtre. Les menus et les autres fenêtres contextuelles sont des nœuds distincts de type `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` prend une image d'une fenêtre à partir de son identifiant. Sous macOS, elle n'affiche que les fenêtres du programme lui-même, et un écran verrouillé donne des images vides.

## Le bail dans l'IDE {#the-lease-in-the-ide}

L'IDE exige le bail comme n'importe quel autre agent : une requête de modification sans un bail que vous détenez reçoit la réponse « Another DevFlow session is driving this app », même si personne d'autre n'en détient un. Voir [L'API HTTP](http-api.md#lease). L'IDE ne désactive la vérification que lorsqu'il démarre avec `OD_TEST_MODE=1`, ce qu'utilisent les scripts de la documentation ; ils ne prennent donc jamais de bail. Sans cette variable, prenez d'abord le bail.
