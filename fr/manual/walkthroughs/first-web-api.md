<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Écrire une API web

Répondez en JSON aux requêtes d'autres programmes et déboguez une requête.

Ceci est la visite guidée **Écrire une API web** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer une API web {#create}

Choisissez « API web ASP.NET Core » (ASP.NET Core Web API), entrez un nom et créez la solution.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Ajouter une adresse {#write}

Ouvrez Program.cs depuis le volet « Projets » et ajoutez cette ligne au-dessus de app.Run :

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

La partie entre accolades est extraite de l'adresse, et ce que vous renvoyez devient du JSON.

## 3. L'essayer {#run}

Appuyez sur F5. Le volet « Terminal » affiche l'adresse du serveur, par exemple `http://localhost:5241`. Ouvrez-la dans le navigateur en ajoutant /hello/Ada à la fin. La réponse contient un message d'accueil et l'heure.

Bouton dans l'IDE : **Démarrer le débogage**

## 4. Déboguer une requête {#breakpoint}

Arrêtez le programme avec Maj+F5. Cliquez sur new dans votre ligne, appuyez sur F9 pour y placer un point d'arrêt, puis sur F5. Rechargez l'adresse dans le navigateur : le programme s'arrête et le volet « Variables locales » affiche le nom. F5 envoie la réponse.

## 5. Décrire l'API aux autres {#openapi}

Pendant que le programme s'exécute, ouvrez /openapi/v1.json dans le navigateur. Ce document liste toutes les adresses avec leurs paramètres, et d'autres outils peuvent le lire. Le fichier qui se termine par .http contient des exemples de requêtes.

Marquez ensuite cette étape comme terminée.

## En savoir plus {#read-more}

- [Web projects](../../../manual/web-projects.md)
