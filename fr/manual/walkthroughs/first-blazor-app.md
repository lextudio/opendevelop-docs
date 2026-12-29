<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Écrire une application web avec Blazor

Créez une page qui réagit à l'utilisateur, en C# et sans JavaScript.

Ceci est la visite guidée **Écrire une application web avec Blazor** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer une application Blazor {#create}

Choisissez « Application web Blazor » (Blazor Web App), entrez un nom et créez la solution.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Regarder les pages d'exemple {#run}

Appuyez sur F5. L'application s'ouvre dans le navigateur. Le bouton de la page Counter exécute la méthode C# de Components/Pages/Counter.razor.

Bouton dans l'IDE : **Démarrer le débogage**

## 3. Ajouter une page {#page}

Arrêtez le programme avec Maj+F5. Dans le dossier Components/Pages, créez un fichier vide nommé Greeting.razor et écrivez-y ces lignes :

```razor
@page "/greeting"
@rendermode InteractiveServer

<h1>Greeting</h1>

<input @bind="name" @bind:event="oninput" />
<p>Hello, @name!</p>

@code {
    string name = "world";
}
```

@bind relie la zone de texte à la variable dans les deux sens.

## 4. Ajouter un lien vers la page {#link}

Ouvrez Components/Layout/NavMenu.razor et ajoutez ces lignes au-dessus de \</nav> :

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Appuyez sur F5, choisissez Greeting et tapez un nom. Le texte en dessous change à chaque touche.

Marquez ensuite cette étape comme terminée.

## 5. S'arrêter à un point d'arrêt {#breakpoint}

Dans Counter.razor, cliquez dans la marge à gauche de la ligne contenant currentCount++ pour placer un point d'arrêt. Appuyez sur F5 et cliquez sur le bouton de la page Counter : le programme s'arrête à cette ligne. F5 continue.

## En savoir plus {#read-more}

- [Web projects](../../../manual/web-projects.md)
