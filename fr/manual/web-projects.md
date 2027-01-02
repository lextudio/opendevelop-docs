# Projets web

OpenDevelop crée, génère et exécute les types de projets ASP.NET Core du SDK .NET. Cette page montre ce que chacun vous apporte et comment l'exécuter. Les étapes sont les mêmes pour tous ; elles viennent donc en premier.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Votre première page web](walkthroughs/first-web-page.md), [Écrire une application web avec Blazor](walkthroughs/first-blazor-app.md), [Écrire une API web](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Créer, exécuter et arrêter {#create-run-and-stop}

1. Choisissez **Fichier > Nouveau > Solution**, recherchez le modèle (voir [Types de projets et langages](templates.md)), saisissez un nom, vérifiez l'emplacement et choisissez **Créer**.
2. Vérifiez les ports dans `Properties/launchSettings.json`. Voir [Définir les ports](#set-the-ports).
3. Choisissez **Construire > Construire la solution**.
4. Choisissez **Déboguer > Exécuter sans débogueur**. L'application démarre avec `dotnet`. Le serveur affiche l'adresse sur laquelle il écoute, par exemple `Now listening on: http://localhost:5101`. L'endroit où ce texte apparaît dans l'IDE n'a pas été vérifié pour cette page.
5. Ouvrez cette adresse dans un navigateur. Si le profil de lancement dans `launchSettings.json` a `"launchBrowser": true`, la page s'ouvre d'elle-même dès que le serveur répond. **Déboguer > Exécuter** le fait aussi. Les développeurs d'OpenDevelop l'ont testé ; je ne l'ai pas essayé. Le navigateur s'ouvre aussi quand le programme n'écrit rien pendant son démarrage. Pour que le serveur exécute d'abord la page de démarrage, afin qu'un point d'arrêt s'y arrête avant l'ouverture du navigateur, sélectionnez **Demander la page de démarrage avant l'ouverture du navigateur** sur la page **Lancement ASP.NET Core** des options du projet. L'option est désactivée par défaut.

Pour vous arrêter à un point d'arrêt, démarrez plutôt avec **Déboguer > Exécuter**. Voir [Déboguer une application web](#debug-a-web-app).

## Définir les ports {#set-the-ports}

`Properties/launchSettings.json` contient les adresses sur lesquelles l'application écoute, une liste pour chaque profil (`http` et `https`). Dans la version utilisée pour cette page, un projet créé dans OpenDevelop peut recevoir le port `0` dans chaque adresse :

```json
"applicationUrl": "http://localhost:0"
```

L'application s'arrête alors au démarrage avec le message « Dynamic port binding is not supported when binding to localhost ». Cela a été constaté avec **ASP.NET Core Web API**. Examinez le fichier dans tout projet web que vous créez et remplacez un `0` par un numéro fixe, par exemple :

```json
"applicationUrl": "http://localhost:5100"
```

Dans le profil `https`, la valeur a deux adresses, par exemple `"https://localhost:7100;http://localhost:5100"`. Enregistrez le fichier avant d'exécuter le projet. Les autres projets de cette page ont été exécutés avec des ports fixés de cette façon.

## Les types de projets {#the-project-types}

| Modèle | Ce que vous obtenez | Exécutez-le, puis |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` qui répond à chaque requête par un texte | `GET /` renvoie `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` avec un point de terminaison `/weatherforecast`, un fichier `.http`, un document OpenAPI | `GET /weatherforecast` renvoie du JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` avec des pages `.cshtml` et leurs classes `.cshtml.cs` | `GET /` renvoie la page d'accueil |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` et `Views/` | `GET /` renvoie la page d'accueil |
| **Blazor Web App** | `Components/` avec `App.razor`, une disposition et des pages comme `Counter.razor` | `GET /` renvoie la page de l'application |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/` ; s'exécute dans le navigateur | `GET /` renvoie la page qui charge l'application |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` et `Services/GreeterService.cs` | répond aux clients gRPC |
| **Worker Service** | `Program.cs` et `Worker.cs` ; pas de page web | journalise une ligne chaque seconde |

Chacun se génère et démarre depuis OpenDevelop. Suit une section pour chacun, puis les fonctionnalités qu'ils partagent tous.

### Web API {#web-api}

`Program.cs` associe `GET /weatherforecast`, qui renvoie au format JSON une liste de cinq prévisions. Dans l'environnement Development, le modèle sert aussi un document OpenAPI à `/openapi/v1.json`. Le projet a un fichier `.http` avec une requête d'exemple.

### Razor Pages et MVC {#razor-pages-and-mvc}

Les deux produisent des pages sur le serveur. Un projet Razor Pages conserve chaque page dans un fichier `.cshtml` accompagné d'une classe `.cshtml.cs`, avec une disposition partagée dans `Pages/Shared`. Un projet MVC a `HomeController` dans `Controllers/` et une vue par action dans `Views/Home`.

### Blazor {#blazor}

Une **Blazor Web App** rend ses composants, comme `Counter.razor`, sur le serveur. Une **Blazor WebAssembly Standalone App** n'a pas de code serveur propre : le navigateur télécharge le runtime .NET et exécute les composants. Dans les deux cas, un composant est un fichier `.razor` avec du balisage et un bloc `@code`. L'éditeur traite les fichiers `.razor` comme du Razor et les fichiers `.razor.css` comme du CSS.

### gRPC {#grpc}

Le service est décrit dans `Protos/greet.proto`, et `Services/GreeterService.cs` l'implémente. Une simple requête d'un navigateur à l'adresse du service reçoit la réponse `400 Bad Request`, car l'adresse parle gRPC et non le HTTP ordinaire. Utilisez un client gRPC pour l'appeler. Aucun client n'a été essayé pour cette page.

### Worker Service {#worker-service}

Un service worker est un programme qui s'exécute en arrière-plan et n'a pas de page web. `Worker.cs` contient une boucle qui journalise l'heure une fois par seconde, et `Program.cs` le démarre. Exécutez-le avec **Déboguer > Exécuter sans débogueur** ; les lignes de journal apparaissent dans la sortie console du programme.

La fenêtre Nouveau projet peut répertorier deux modèles nommés **Worker Service**. L'un d'eux vient du package de modèles Microsoft identity, si ce package est installé dans votre SDK .NET, et c'est un projet différent et plus ancien. Sélectionnez l'entrée dont le nom court est `worker` ; la fenêtre affiche le nom court sous la description du modèle.

## Déboguer une application web {#debug-a-web-app}

Posez un point d'arrêt dans le code qui traite une requête, par exemple sur une ligne du gestionnaire `/weatherforecast` d'un projet Web API, et choisissez **Déboguer > Exécuter**. Quand l'application est lancée, envoyez une requête depuis un navigateur ou depuis le fichier `.http`. Le débogueur s'arrête sur la ligne, et le volet **Variables locales** montre les variables du gestionnaire. Dans un projet Web API essayé, le volet répertoriait `index` et `summaries`. Continuez avec les commandes décrites dans [Débogage](debugging.md).

Le code propre à la page se débogue dans Chrome, Edge ou Chromium. Arc n'est pas pris en charge. Pour utiliser un autre navigateur Chromium, définissez la variable `CHROME_PATH` sur son programme avant de démarrer OpenDevelop. Je n'ai pas essayé cela.

Le navigateur démarre avec un profil neuf et vide ; vous n'y êtes donc connecté à aucun site. Edge s'ouvre en invité, car sinon il se connecte avec le compte professionnel de Windows et synchronise vos données. OpenDevelop supprime le profil à la fin du débogage. J'ai lu cela dans le code et ne l'ai pas essayé.

## Déboguer dans Firefox {#debug-in-firefox}

L'AddIn **Débogueur Firefox**, tiré des [AddIns supplémentaires](extra-addins.md), débogue une page dans Firefox et dans les navigateurs qui en sont dérivés. Il nécessite [Node.js](https://nodejs.org/). Il est destiné à un dossier que vous avez ouvert avec son fichier `.vscode/launch.json`. Ajoutez une configuration avec `"type": "firefox"` et `"request": "launch"`, avec `"file"` pour une page sur le disque, ou `"url"` et `"webRoot"` pour une page provenant d'un serveur. Choisissez ensuite **Déboguer > Exécuter**. Une configuration `attach` n'est pas prise en charge. Un point d'arrêt dans du code exécuté pendant le chargement de la page peut être manqué la première fois. Rechargez la page.

Sous Ubuntu, Firefox est un snap et ne peut pas lire le profil temporaire. Le débogage se termine alors par « connect ECONNREFUSED » et Firefox reste ouvert. Définissez `"tmpDir"` dans la configuration sur un dossier de votre espace de travail.

Les développeurs ont débogué une page avec une build antérieure sous macOS avec Zen. Je ne l'ai pas essayé.

## Modifier les fichiers d'un projet web {#editing-the-files-of-a-web-project}

L'éditeur colore les fichiers `.razor` comme du Razor, les fichiers `.razor.css` comme du CSS et les fichiers `.cs` comme du C#. La complétion de code dans les fichiers `.razor` et `.cshtml` et le Rechargement à chaud d'une application web en cours d'exécution n'ont pas été essayés pour cette page.

## Publier {#publish}

Dans le volet **Projets**, faites un clic droit sur le projet web et choisissez **Publier dans un dossier...**. La commande existe pour les projets ASP.NET Core. Les autres programmes ont plutôt [**Publier…**](publishing.md). D'après le code qui la sous-tend, elle demande un profil, une configuration et un dossier de sortie (par défaut `bin/Release/publish`), exécute `dotnet publish` et ouvre le dossier en cas de réussite. Elle sait lire les profils `.pubxml`. Aucune publication n'a été lancée pour cette page. Pour d'autres cibles, comme les conteneurs ou les services cloud, exécutez `dotnet publish` avec les options dont la cible a besoin dans le [Terminal](terminal.md).

## Non couvert {#not-covered}

Les autres modèles web de la fenêtre Nouveau projet, par exemple ceux avec Microsoft identity, Angular ou React, n'ont pas été exécutés pour cette page.
