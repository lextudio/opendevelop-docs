# Packages NuGet

Un package NuGet est une bibliothèque que vous ajoutez à un projet. OpenDevelop ajoute, met à jour et supprime les packages dans la fenêtre **Gestion des packages** et écrit le résultat dans le fichier projet.

Ces étapes ont été essayées sous macOS avec un projet Windows Forms et la source de packages nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Utiliser un package NuGet](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Ajouter un package {#add-a-package}

1. Sélectionnez le projet dans le volet **Projets**.
2. Choisissez **Projet > Gestion des packages...**. La fenêtre s'ouvre avec l'onglet **Disponible** et une liste de packages populaires.
3. Saisissez un nom dans la zone de recherche et appuyez sur Entrée, ou choisissez un package dans la liste. Le volet de droite montre les détails du package sélectionné, comme l'auteur, la version, la licence et les dépendances.
4. Appuyez sur **Ajouter** sur la ligne du package.

![La fenêtre Gestion des packages avec l'onglet Disponible](../../manual/images/manage-packages.png)

OpenDevelop ajoute une ligne au fichier projet, par exemple :

```xml
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

Le package est restauré à la prochaine génération. **Projet > Restaurer les packages** télécharge les packages auxquels un projet fait référence, sans générer. D'ici là, l'onglet **Installé** indique « Not restored yet » pour le package.

**Restaurer les packages** utilise le SDK que vous avez choisi dans **Outils > Options > Général > .NET SDK**. Il ne s'exécute pas en [Mode restreint](workspace-trust.md). J'ai essayé les deux sous macOS.

## Supprimer ou mettre à jour un package {#remove-or-update-a-package}

L'onglet **Installé** répertorie les packages du projet. Appuyez sur **Retirer** sur une ligne pour enlever un package ; sa ligne est supprimée du fichier projet. L'onglet **Mises à jour** répertorie les packages qui ont une version plus récente. Il était vide pendant le test ; la mise à jour n'a donc pas été essayée.

La fenêtre a d'autres onglets : **Récents**, **Dépendances**, **Consolider** et **Packages centraux**. Ils n'ont pas été essayés.

## Sources de packages {#package-sources}

La liste déroulante au-dessus de la zone de recherche choisit l'endroit où la recherche s'effectue. La liste est celle de **Outils > Options > Gestion des packages > Sources de packages**. Cochez **Inclure les préversions** pour voir les versions préliminaires ; cela n'a pas été essayé.

## La vérification des signatures {#signatures}

NuGet vérifie la signature d'un package avant de l'installer. Quand cette vérification échoue sur votre ordinateur alors que le package est bon, vous pouvez la désactiver sous macOS et Linux : cochez **Ne pas vérifier les signatures des packages NuGet** dans **Outils > Options > Gestion des packages > Général**. Sans la vérification, personne ne remarque un package falsifié ou modifié ; laissez-la activée sauf si vous en avez besoin. Sous Windows, NuGet vérifie toujours. Je n'ai pas essayé cette option.

## La console du gestionnaire de packages {#the-package-manager-console}

**Affichage > Console de gestion des packages** ouvre un onglet du volet **Terminal** nommé « Package Manager Console » suivi du nom du projet. Il s'est ouvert et a affiché une invite vide. Ce qu'il accepte n'a pas été essayé.
