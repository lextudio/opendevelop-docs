# Azure Functions

L'AddIn Azure Functions crée des projets Azure Functions avec les Azure Functions Core Tools (`func`), ajoute des fonctions, les exécute sur votre ordinateur et démarre l'émulateur de stockage Azurite. Tout s'exécute localement : vous n'avez pas besoin d'un compte Azure et rien n'est déployé sur Azure.

> **Nouveau et en préversion.** L'AddIn fait partie de la release `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) et fonctionne avec OpenDevelop 6.0.0 et version ultérieure. Installez-le depuis le **Gestionnaire d'AddIns**, comme le décrit [AddIns supplémentaires](extra-addins.md).

## Ce qu'il vous faut d'abord {#what-you-need-first}

- Les [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), version 4. L'AddIn crée des projets pour le modèle de worker isolé avec .NET 8, .NET 9 ou .NET 10.
- Un [SDK .NET](dotnet-sdks.md) pour le framework que vous choisissez.
- Pour exécuter des fonctions à déclencheur temporel, de file d'attente et d'objet blob, qui ont besoin d'une connexion de stockage, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), par exemple avec `npm install -g azurite`. Les fonctions HTTP n'en ont pas besoin.

## Indiquer à OpenDevelop où se trouvent les outils {#tell-opendevelop-where-the-tools-are}

Si `func` ou Azurite est installé à un endroit où l'AddIn ne cherche pas, choisissez-le sous **Outils > Options > Outils > Azure Functions**. Chaque zone montre ce que trouve la recherche automatique ; laissez-la vide pour l'utiliser. Un fichier que vous choisissez est utilisé seul : s'il n'existe pas, la fenêtre Azure Functions le signale.

## Créer un projet {#create-a-project}

1. Choisissez **Outils > Azure Functions...**. La ligne d'état indique lesquels de `func`, du SDK .NET et d'Azurite ont été trouvés.
2. Choisissez **Nouveau projet...** et remplissez le formulaire : le dossier où créer le projet (**Parcourir...** le sélectionne), le nom du projet, le framework cible (`net8.0`, `net9.0` ou `net10.0`) et le modèle de déclencheur de la première fonction. Choisissez **OK**.
3. Attendez. Un vrai `func init` et un vrai `func new` ont pris chacun environ 30 secondes sur un Mac à puce Apple. La ligne en bas de la fenêtre indique « Created » avec le dossier du projet quand c'est terminé.
4. Ouvrez le nouveau `.csproj` avec **Fichier > Ouvrir > Solution**.

**New Function...** ajoute une fonction au projet de la solution ouverte qui possède un `host.json`.

## L'exécuter {#run-it}

Choisissez **Run (func start)**. Cela démarre `func start` dans le volet **Terminal**, dans le dossier du projet, et nécessite un dossier approuvé. Le terminal énumère les fonctions et leurs adresses ; une fonction HTTP répond à `http://localhost:7071/api/<name>`.

**Start Azurite** exécute Azurite dans le terminal, avec ses données dans le dossier de données d'application local d'OpenDevelop. **Use Azurite Storage** définit `AzureWebJobsStorage` sur `UseDevelopmentStorage=true` dans le fichier `local.settings.json` du projet. Un projet créé par `func init` a déjà cette valeur ; cela concerne donc les projets qui pointent ailleurs.

## Ce qui a été essayé {#what-was-tried}

L'ensemble du parcours a été suivi dans OpenDevelop 6.0 sous macOS avec Core Tools 4.17.0 et le SDK .NET 11, par un test qui pilote l'IDE : **Nouveau projet...** a créé un projet .NET 10 avec une fonction HTTP, le projet a été ouvert, **New Function...** a ajouté une fonction à déclencheur temporel, **Use Azurite Storage** a conservé le paramètre, et **Run (func start)** a démarré le projet dans le terminal, où il a répondu à `http://localhost:7071/api/Function1` avec « Welcome to Azure Functions! ». Cela a pris environ trois minutes et demie. Un deuxième essai, avec Azurite, a créé un projet avec une fonction à déclencheur temporel, a démarré Azurite avec **Start Azurite** et exécuté le projet ; l'hôte a signalé qu'il fonctionnait. Un troisième essai a créé un projet avec une fonction de file d'attente, a placé un message dans sa file, a exécuté le projet, et la fonction a retiré le message de la file. Sans Azurite, le même type de projet s'arrête au démarrage avec « Connection refused » sur le port 10000. Les autres modèles n'ont été essayés qu'à la main en dehors de l'IDE, et Windows et Linux n'ont pas été essayés.
