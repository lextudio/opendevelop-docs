<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Lire et améliorer du code

Repérez-vous dans le code, renommez une méthode partout et laissez l'éditeur modifier du code pour vous.

Ceci est la visite guidée **Lire et améliorer du code** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait.

## 1. Créer un programme {#create}

Créez un programme console en C# et remplacez le texte de Program.cs par ces lignes :

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Aller à la définition {#definition}

Maintenez Ctrl enfoncée et cliquez sur Sum dans la ligne qui commence par Console. Le point d'insertion va à la méthode. Ctrl+Entrée fait la même chose.

Marquez ensuite cette étape comme terminée.

## 3. Trouver où quelque chose est utilisé {#references}

Placez le point d'insertion sur items et appuyez sur F12. Le volet « Résultats de la recherche » liste chaque utilisation dans la solution. Un double-clic y mène.

Marquez ensuite cette étape comme terminée.

## 4. Renommer une méthode {#rename}

Placez le point d'insertion sur Sum, appuyez sur Ctrl+R et entrez Total. L'appel change aussi, dans chaque fichier de la solution.

Marquez ensuite cette étape comme terminée.

## 5. Utiliser l'ampoule {#bulb}

Placez le point d'insertion sur foreach. Une ampoule apparaît ; cliquez dessus pour voir ce que l'éditeur peut modifier pour vous, par exemple transformer la boucle en boucle for. Ctrl+Z annule la modification.

Marquez ensuite cette étape comme terminée.

## 6. Mettre en ordre {#format}

Supprimez quelques espaces au début des lignes et appuyez sur Ctrl+Maj+I. L'éditeur les remet. Outils > Options > Editeur de texte > Comportement peut le faire à chaque enregistrement.

Marquez ensuite cette étape comme terminée.

## En savoir plus {#read-more}

- [Editing code](../../../manual/editor.md)
