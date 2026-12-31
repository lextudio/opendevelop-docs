# Génération

## Commandes de génération {#build-commands}

| Pour | Commande | Raccourci |
|---|---|---|
| Compiler ce qui a changé | **Construire > Construire la solution** | Ctrl+Maj+B (Cmd+Maj+B sous macOS) |
| Tout recompiler | **Construire > Reconstruire la solution** | Alt+F8 (Option+F8 sous macOS) |
| Supprimer la sortie de génération | **Construire > Nettoyer la solution** | |
| Arrêter une génération en cours | **Construire > Interrompre la construction** | |

**Interrompre la construction** met fin à `dotnet build` et à tout ce qu'il a démarré. Je n'ai pas essayé la commande pour cette page.

Quand un projet est sélectionné, le menu **Construire** propose aussi des commandes pour ce seul projet : Ctrl+B (Cmd+B sous macOS) le génère et Alt+F9 (Option+F9 sous macOS) le regénère.

La génération utilise MSBuild du SDK .NET sélectionné dans **Outils > Options > Général > .NET SDK**. Si un projet cible une version de .NET que ce SDK ne prend pas en charge, sélectionnez-en un autre. Sous Windows, vous pouvez aussi générer avec le MSBuild de Visual Studio, voir [Build Tools sous Windows](installation.md#build-tools).

## Configurations {#configurations}

Une solution a normalement une configuration Debug, la mieux adaptée pour trouver des erreurs, et une configuration Release, qui est optimisée. Choisissez-en une dans **Construire > Modifier la configuration**, et la plateforme dans **Construire > Choisir la plateforme**. Pour en ajouter ou les modifier, choisissez **Construire > Editer les configurations/plateformes**.

## Erreurs et sortie {#errors-and-output}

Le volet **Liste d'erreurs** répertorie les erreurs, les avertissements et les messages. Double-cliquez sur une entrée pour accéder au code. Le volet **Sortie** contient le texte complet de la génération ; choisissez la catégorie **Build** s'il affiche autre chose. Si un volet n'est pas visible, ouvrez-le avec **Affichage > Liste d'erreurs** ou **Affichage > Sortie**.

![Le volet Liste d'erreurs montre une erreur dans Program.cs](../../manual/images/error-list.png)

## Packages {#packages}

**Projet > Gestion des packages** trouve, installe, met à jour et supprime des packages NuGet. Il indique aussi quels packages sont obsolètes ou ont des vulnérabilités connues. **Projet > Restaurer les packages** télécharge les packages auxquels le projet fait déjà référence ; une génération le fait aussi quand c'est nécessaire.

La provenance des packages se définit dans **Outils > Options > Gestion des packages > Sources de packages**. Voir [Packages NuGet](packages.md) pour les étapes.

## Options de génération {#build-options}

**Outils > Options > Général > Projets et Solutions** définit

- le nombre de projets générés en même temps ;
- le niveau de détail que la génération écrit dans le volet **Sortie** ;
- ce qui est généré avant le démarrage d'un programme ;
- si une génération s'arrête après le premier projet en échec.

Une solution peut contenir des projets qu'OpenDevelop n'a pas pu charger. La fin de la sortie de génération les nomme, car ils n'ont pas été générés.

### Options d'un projet {#project-options}

Les options d'un seul projet se trouvent dans **Projet > Options du projet**. Deux de ses pages :

- **Compiler**, pour C# et F# : les options du compilateur, comme les symboles conditionnels et l'optimisation. Pour F#, aussi les appels terminaux, la version du langage, les types référence Nullable et d'autres indicateurs.
- **Informations sur l'Assembly**, pour C# : le titre, la société, le copyright, les versions et les autres détails du fichier programme. Si le projet conserve ces valeurs dans son code source, la page le signale et ne change rien.

Toutes les pages montrent les valeurs que la génération utilise réellement, y compris celles de `Directory.Build.props`. L'enregistrement n'écrit que ce que vous avez modifié. Je n'ai pas encore essayé ces pages.

## Si une génération ne démarre pas {#if-a-build-does-not-start}

Une solution en Mode restreint ne peut pas être générée. Choisissez **Outils > Approbation de l'espace de travail** si vous voulez approuver son dossier.
