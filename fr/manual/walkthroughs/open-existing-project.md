<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Ouvrir un projet que vous avez déjà

Apportez une solution ou un dossier d'un autre éditeur, puis générez et exécutez le programme.

Ceci est la visite guidée **Ouvrir un projet que vous avez déjà** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. L'ouvrir {#open}

Choisissez une solution (.sln ou .slnx) ou un fichier projet. OpenDevelop fonctionne avec les projets de style SDK : leur première ligne nomme un Sdk. Les projets plus anciens doivent d'abord être convertis.

Bouton dans l'IDE : **Ouvrir un projet ou une solution**

## 2. Décider si vous lui faites confiance {#trust}

La génération d'un projet peut exécuter du code de son dossier ; OpenDevelop demande donc d'abord. Choisissez « Approuver le dossier » si vous savez d'où vient le code. En mode restreint, vous pouvez lire et modifier, mais pas générer ni exécuter. Outils > Approbation de l'espace de travail modifie votre décision. Marquez ensuite cette étape comme terminée.

## 3. Le générer {#build}

Appuyez sur F8. Si quelque chose ne va pas, le volet « Liste d'erreurs » l'indique ; double-cliquez sur une entrée pour aller à l'endroit concerné. Si le SDK .NET est absent ou n'est pas le bon, choisissez-en un autre dans Outils > Options > .NET SDK. Marquez ensuite cette étape comme terminée.

## 4. L'exécuter {#run}

Si la solution contient plusieurs programmes, cliquez avec le bouton droit sur celui à démarrer dans le volet « Projets » et choisissez « Définir comme projet de démarrage ». Appuyez ensuite sur F5.

Bouton dans l'IDE : **Démarrer le débogage**

## 5. Ou ouvrir un dossier {#folder}

Fichier > Ouvrir > Ouvrir un dossier ouvre un dossier sans solution, comme le font d'autres éditeurs. Le volet « Projets » affiche ses fichiers, et un programme Node.js ou une page web de .vscode/launch.json peut être démarré. Marquez ensuite cette étape comme terminée.

## 6. Aller plus loin {#more}

Le manuel en dit plus sur les solutions, les dossiers et les projets anciens.

[Ouvrir le manuel](../projects.md)

## En savoir plus {#read-more}

- [Votre premier projet](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
