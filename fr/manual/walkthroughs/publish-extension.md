<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Publier un complément

Créez le package de votre complément, testez-le et laissez les autres l'installer depuis GitHub.

Ceci est la visite guidée **Publier un complément** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Ouvrir votre complément {#open}

Ouvrez la solution d'un complément qui fonctionne. La visite guidée « Écrire un complément simple » montre comment en écrire un.

## 2. Créer le package {#pack}

Cliquez avec le bouton droit sur le projet, choisissez « Ouvrir dans le terminal » et entrez cette commande :

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

Le dossier bin/odaddin contient maintenant un fichier qui porte le nom du projet et se termine par .odaddin.

Marquez ensuite cette étape comme terminée.

## 3. Tester le package {#test}

Ouvrez Outils > Gestionnaire d'AddIns, choisissez « Installer depuis un fichier » et sélectionnez le fichier. Redémarrez OpenDevelop et essayez votre complément comme le feront vos utilisateurs.

Marquez ensuite cette étape comme terminée.

## 4. Le publier sur GitHub {#release}

Placez le code dans un dépôt GitHub public. Créez-y une version avec le tag v1.0.0 et joignez le fichier, sur le site web ou avec la CLI GitHub :

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Le tag doit correspondre à la version du package.

Marquez ensuite cette étape comme terminée.

## 5. Expliquer aux autres comment l'installer {#users}

Les utilisateurs entrent votre dépôt sous la forme owner/name dans Outils > Options > Add-Ins > Dépôts approuvés. Le Gestionnaire d'AddIns propose alors votre complément et ses mises à jour. Un complément a tous les droits de son utilisateur ; dites donc qui vous êtes.

Marquez ensuite cette étape comme terminée.

## 6. Continuer à apprendre {#more}

Le guide liste les règles pour les versions et les autres façons de publier.

[Ouvrir le guide](../../../extensibility/publishing.md)

## En savoir plus {#read-more}

- [AddIns](../../../manual/addins.md)
