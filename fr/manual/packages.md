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
<PackageReference Include="Serilog" Version="4.4.2" />
```

Le package est restauré à la prochaine génération. **Projet > Restaurer les packages** télécharge les packages auxquels un projet fait référence, sans générer. D'ici là, l'onglet **Installé** indique « Not restored yet » pour le package.

**Restaurer les packages** utilise le SDK que vous avez choisi dans **Outils > Options > Général > .NET SDK**. Il ne s'exécute pas en [Mode restreint](workspace-trust.md). J'ai essayé les deux sous macOS.

## Supprimer ou mettre à jour un package {#remove-or-update-a-package}

L'onglet **Installé** répertorie les packages du projet. Appuyez sur **Retirer** sur une ligne pour enlever un package ; sa ligne est supprimée du fichier projet. L'onglet **Mises à jour** répertorie les packages qui ont une version plus récente. Il était vide pendant le test ; la mise à jour n'a donc pas été essayée.

La fenêtre a d'autres onglets : **Récents**, **Dépendances**, **Consolider** et **Packages centraux**. Ils n'ont pas été essayés.

## Packages de toute la solution {#solution-packages}

À partir de la 6.0.1, **Gestion des packages** fonctionne aussi sur tous les projets à la fois. Sélectionnez la solution dans le volet **Projets**, cliquez dessus avec le bouton droit et choisissez **Gestion des packages...**. Cela fonctionne avec les projets de style SDK. Une solution d'un seul projet compte comme ce projet.

- **Installé** comporte une ligne par package, avec la version la plus élevée utilisée par un projet. Les détails répertorient les projets et leurs versions.
- **Mises à jour** répertorie un package dès qu'un projet est en retard. **Tout mettre à jour** met à jour chaque projet en retard.
- **Gérer** sur une ligne répertorie les projets, chacun avec une case à cocher. Dans **Installé** et **Disponible**, une coche signifie que le projet a le package : cochez-la pour installer le package, décochez-la pour le supprimer. Un projet qui a le package garde sa version. Pour changer de version, utilisez **Mises à jour** ou **Consolider**. Dans **Mises à jour**, vous ne pouvez cocher que les projets qui ont une version plus ancienne.

Si votre solution conserve ses versions dans `Directory.Packages.props`, une mise à jour change la version partagée. Elle vaut alors aussi pour les projets que vous n'avez pas cochés, et ceux-ci sont restaurés à leur prochaine génération. Un projet avec `VersionOverride` ne change que sa propre version. Ces versions apparaissent aussi dans le gestionnaire de packages, le volet **Projets** et le volet **Propriétés**.

Un projet qui a plusieurs entrées `PackageReference` pour un même package, par exemple une par framework cible, n'est pas mis à jour. Le message demande de modifier le fichier projet. `packages.config` n'est pas pris en charge ici.

## Pendant qu'une opération s'exécute {#package-operations}

À partir de la 6.0.1, la ligne en bas de la fenêtre indique ce qui se passe, avec une barre de progression au-dessus. Elle nomme chaque changement et son numéro, par exemple **Mise à jour de Serilog vers 4.4.2 dans Lib (2 sur 4)**. Tous les projets sont d'abord modifiés, puis restaurés ensemble. Pendant la restauration, la ligne affiche le temps et la dernière ligne de la sortie.

Appuyez sur **Annuler** à côté de la ligne, ou sur Échap, pour arrêter. Ce qui est restauré à ce moment-là reste, et le reste revient à l'état antérieur. Fermer la fenêtre n'annule pas.

Si un projet ne peut pas être restauré, son fichier revient à ce qu'il était, comme dans Visual Studio. Les autres projets restent modifiés. Dans `Directory.Packages.props`, les versions utilisées par le projet en échec sont rétablies, pour tous les projets. OpenDevelop n'écrase pas un fichier qui contient d'autres modifications, et le message le signale.

## Sources de packages {#package-sources}

La liste déroulante au-dessus de la zone de recherche choisit l'endroit où la recherche s'effectue. La liste est celle de **Outils > Options > Gestion des packages > Sources de packages**. Cochez **Inclure les préversions** pour voir les versions préliminaires ; cela n'a pas été essayé.

## La vérification des signatures {#signatures}

NuGet vérifie la signature d'un package avant de l'installer. Quand cette vérification échoue sur votre ordinateur alors que le package est bon, vous pouvez la désactiver sous macOS et Linux : cochez **Ne pas vérifier les signatures des packages NuGet** dans **Outils > Options > Gestion des packages > Général**. Sans la vérification, personne ne remarque un package falsifié ou modifié ; laissez-la activée sauf si vous en avez besoin. Sous Windows, NuGet vérifie toujours. Je n'ai pas essayé cette option.

## La console du gestionnaire de packages {#the-package-manager-console}

**Affichage > Console de gestion des packages** ouvre un onglet du volet **Terminal** nommé « Package Manager Console » suivi du nom du projet. Il s'est ouvert et a affiché une invite vide. Ce qu'il accepte n'a pas été essayé.
