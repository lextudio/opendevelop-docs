# Le runtime .NET et le SDK .NET

OpenDevelop utilise .NET dans deux rôles distincts. Cette page les explique pour que vous sachiez de quelle installation provient un problème. Pour choisir un SDK, voir [Installer OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Ouvrir un projet que vous avez déjà](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Le runtime exécute l'IDE {#the-runtime-runs-the-ide}

OpenDevelop est lui-même un programme .NET. Il a besoin du runtime .NET 11 et choisit ce runtime au démarrage. Ce choix ne détermine que la manière dont l'IDE s'exécute. Il ne détermine pas comment vos projets sont générés.

## Le SDK génère vos projets {#the-sdk-builds-your-projects}

La restauration, la génération, l'exécution, le débogage et les tests utilisent le SDK sélectionné dans **Outils > Options > Général > .NET SDK**. Si vous n'en avez sélectionné aucun, OpenDevelop utilise le SDK de l'installation .NET avec laquelle il a démarré.

OpenDevelop ne part pas à la recherche d'un autre SDK quand une génération échoue. Si un projet a besoin d'un SDK plus récent, sélectionnez-en un dans les options ; c'est le seul endroit où ce choix se fait. Les variables d'environnement comme `DOTNET_ROOT` ne l'emportent pas non plus.

## Pourquoi les deux sont séparés {#why-the-two-are-kept-apart}

Une génération utilise un seul SDK du début à la fin. Quand des parties de deux installations sont mélangées dans une même génération, MSBuild peut échouer avec des erreurs qui ne désignent en rien la cause, comme `MSB4018` ou `MSB4216`. Limiter la génération au SDK sélectionné évite cela et fait qu'une génération dans OpenDevelop se comporte comme `dotnet build` avec le même SDK.
