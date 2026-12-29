<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Votre première page web

Écrivez un petit serveur web et ouvrez sa page dans le navigateur.

Ceci est la visite guidée **Votre première page web** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer un projet web {#create}

Choisissez « ASP.NET Core Empty », entrez un nom et créez la solution.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Écrire la page {#write}

Ouvrez Program.cs depuis le volet « Projets ». Remplacez la ligne contenant app.MapGet par celle-ci :

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Exécuter le programme {#run}

Appuyez sur F5. Le serveur web démarre et votre page s'ouvre dans le navigateur.

Bouton dans l'IDE : **Démarrer le débogage**

## 4. Ajouter une deuxième adresse {#address}

Arrêtez le programme avec Maj+F5 et ajoutez cette ligne au-dessus de app.Run :

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Appuyez de nouveau sur F5 et ajoutez /time à l'adresse dans le navigateur. Chaque fois que vous chargez la page, elle affiche la nouvelle heure. Marquez ensuite cette étape comme terminée.

## En savoir plus {#read-more}

- [Web projects](../../../manual/web-projects.md)
