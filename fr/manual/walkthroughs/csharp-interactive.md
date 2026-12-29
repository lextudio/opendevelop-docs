<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Essayer C# tout de suite

Exécutez des lignes de C# isolées sans projet et envoyez du code depuis un fichier.

Ceci est la visite guidée **Essayer C# tout de suite** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Ouvrir C# Interactive {#open}

C# Interactive s'ouvre dans le volet « Terminal » et exécute chaque ligne au fur et à mesure que vous l'entrez.

Bouton dans l'IDE : **C# Interactive**

## 2. Regarder des valeurs {#values}

Entrez ces lignes et appuyez sur Entrée après chacune :

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

La deuxième ligne affiche 55. Sans point-virgule à la fin, C# Interactive affiche la valeur de la ligne.

Marquez ensuite cette étape comme terminée.

## 3. Écrire une fonction {#function}

Entrez ces lignes. Une saisie incomplète se poursuit à la ligne suivante :

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

La dernière ligne affiche "cba". Ce que vous définissez reste disponible pour les lignes suivantes.

Marquez ensuite cette étape comme terminée.

## 4. Envoyer du code depuis un fichier {#send}

Ouvrez un fichier C#, sélectionnez quelques lignes et appuyez sur Alt+Entrée. C# Interactive les exécute. Il ne connaît ni les autres fichiers du projet, ni ses packages.

Marquez ensuite cette étape comme terminée.

## 5. Connaître les commandes {#commands}

\#help liste les commandes, #reset oublie tout, Tab complète un nom, Alt+Haut rappelle une saisie précédente, et Ctrl+C arrête un code qui s'exécute trop longtemps.

Marquez ensuite cette étape comme terminée.

## En savoir plus {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
