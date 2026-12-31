# DevFlow

DevFlow permet à un programme ou à un script d'observer une application de bureau en cours d'exécution et de la manipuler : lire l'arborescence de ses contrôles, prendre une capture d'écran, cliquer, saisir du texte et appeler des fonctions que l'application propose à cet effet. OpenDevelop s'en sert pour se tester lui-même, et il peut faire de même pour votre propre application.

## Fonctionnement {#how-it-works}

Une application qui inclut un **agent** DevFlow démarre un petit serveur web sur la machine locale. Le serveur répond aux requêtes HTTP en JSON. Tout ce qui peut envoyer des requêtes HTTP peut alors l'utiliser : un script shell, un test ou un assistant de programmation IA. Le serveur écoute sur `localhost` ; il n'est pas destiné à être accessible depuis d'autres ordinateurs.

Les composants sont les suivants :

| Composant | Ce qu'il fait |
|---|---|
| Agent | Un package NuGet que vous ajoutez à votre application. Il héberge le serveur web et connaît votre framework d'interface utilisateur. |
| API HTTP | Les requêtes auxquelles un agent répond. Voir [L'API HTTP](http-api.md). |
| Actions personnalisées | Des fonctions de votre propre code que vous marquez pour qu'un appelant puisse les invoquer par leur nom. |
| Pilote | Une bibliothèque cliente .NET pour l'API HTTP. |
| Outils en ligne de commande | Une commande `devflow` qui enveloppe l'API. Chaque framework d'interface utilisateur a son propre outil. |
| Inspecteur et broker | Une vue dans le navigateur d'une application en cours d'exécution, et un service en arrière-plan qui trouve les agents sur une machine. |

Les pages indiquent pour chaque requête si elle a été exécutée pour elles. Les outils en ligne de commande, l'inspecteur et le broker n'ont pas du tout été essayés.

## Les agents {#the-agents}

Il existe un package d'agent par framework d'interface utilisateur. Les sources se trouvent dans le [dépôt ui-labs](https://github.com/lextudio/ui-labs).

| Package | Pour |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform et WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Tous répondent aux mêmes requêtes ; un script qui fonctionne avec l'un fonctionne donc avec les autres.

## Pour continuer {#where-to-go-next}

- [Ajouter DevFlow à votre application](add-to-your-app.md) : le package, trois lignes de code et une première requête.
- [L'API HTTP](http-api.md) : toutes les requêtes, et le bail qu'un appelant doit obtenir avant de modifier quoi que ce soit.
- [Automatiser OpenDevelop](opendevelop.md) : démarrer l'IDE pour un script et utiliser les actions qu'il propose.
