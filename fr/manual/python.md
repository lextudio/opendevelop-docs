# Python

L'AddIn Python ajoute la complétion, les vérifications, l'exécution, le débogage et les tests pour les fichiers et projets Python.

> **Nouveau et en préversion.** L'AddIn fait partie de la release `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) et fonctionne avec OpenDevelop 6.0.0 et version ultérieure. Installez-le depuis le **Gestionnaire d'AddIns**, comme le décrit [AddIns supplémentaires](extra-addins.md).

## Ce dont vous avez besoin {#what-you-need}

L'AddIn ne contient ni Python ni ses outils. Installez-les vous-même :

- **Python.**
- **ty**, pour la complétion, la vérification des types et la navigation : `uv tool install ty`. Sans lui, un fichier Python est coloré, et la **Liste d'erreurs** indique que ty est nécessaire.
- **Ruff**, pour les corrections de lint et la mise en forme. Sans lui, ty fonctionne seul et rien n'indique que Ruff est absent.
- **debugpy**, pour le débogage, installé dans le Python qui exécute votre programme : `python -m pip install debugpy`.
- **pytest**, pour les tests.

OpenDevelop utilise l'environnement virtuel (`.venv` ou `venv`) situé à côté de votre fichier ou au-dessus, et sinon `python3` présent dans le `PATH`. Choisissez-en un autre dans **Outils > Options > Python**.

## Exécuter et déboguer un fichier {#run-and-debug-a-file}

Ouvrez un fichier `.py` et choisissez **Déboguer > Run Python File** pour l'exécuter dans le terminal, ou **Déboguer > Debug Python File** pour le déboguer avec des points d'arrêt, le pas à pas, la **Pile des appels**, les **Variables locales** et les **Espions**. Les deux commandes figurent aussi dans le menu contextuel de l'éditeur.

**Déboguer > Attach to debugpy...** se connecte à un programme que vous avez démarré avec `python -m debugpy --listen 5678 app.py`.

La page **Outils > Options > Python** contient l'interpréteur, les arguments de votre programme, **Just My Code**, la destination de la sortie, et l'indication d'installer ou non les packages d'un projet à son ouverture.

## Projets {#projects}

La fenêtre Nouveau projet propose un modèle **Python Application**. Il crée un projet `.pyproj` avec un `main.py`. **F5** le débogue et **Ctrl+F5** l'exécute. Dans le menu **Projet**, **Create Python Environment** crée un environnement virtuel et **Select Python Interpreter** choisit l'interpréteur du projet.

## Tests {#tests}

Le volet **Tests unitaires** répertorie les tests pytest des projets Python et des dossiers qui contiennent un fichier de projet pytest ou Python. Voir [Tests unitaires](unit-testing.md).

## Ce qui a été essayé {#what-was-tried}

Les développeurs ont installé l'AddIn avec le Gestionnaire d'AddIns dans OpenDevelop 6.0.2 sous Ubuntu (ARM64). Un fichier `.py` s'est ouvert en couleurs et, sans ty, la **Liste d'erreurs** le réclamait. La complétion, le débogage, les tests et le modèle `.pyproj` n'ont pas été essayés avec cette release. Je n'ai pas essayé cet AddIn.
