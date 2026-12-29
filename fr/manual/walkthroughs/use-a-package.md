<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Utiliser un package NuGet

Trouvez une bibliothèque écrite par d'autres, ajoutez-la à votre programme et utilisez-la.

Ceci est la visite guidée **Utiliser un package NuGet** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait.

## 1. Créer un programme {#create}

Choisissez Fichier > Nouveau > Solution. Dans la fenêtre, choisissez « Application console » (Console App), entrez un nom et créez la solution.

## 2. Ajouter un package {#add}

Recherchez Humanizer.Core dans l'onglet « Disponible » et sélectionnez la ligne « Humanizer Locale (en) ». À droite, vous voyez l'ID Humanizer.Core, qui a écrit le package et sa licence. Choisissez « Ajouter » sur la ligne.

Bouton dans l'IDE : **Gestion des packages**

## 3. Voir ce qui a changé {#look}

Cliquez avec le bouton droit sur le projet et choisissez « Modifier le fichier projet ». Une ligne contenant PackageReference nomme le package et sa version. Tous ceux qui génèrent le projet obtiennent le même package.

Marquez ensuite cette étape comme terminée.

## 4. L'utiliser {#use}

Remplacez le texte de Program.cs (Program.vb) par ces lignes :

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Marquez ensuite cette étape comme terminée.

## 5. Exécuter le programme {#run}

Appuyez sur F5. Le programme affiche "3 hours ago" et "5 cases".

## 6. Le tenir à jour {#update}

« Gestion des packages » liste les packages du projet dans l'onglet « Installé », où vous pouvez en supprimer un. L'onglet « Mises à jour » affiche les versions plus récentes.

Marquez ensuite cette étape comme terminée.

## En savoir plus {#read-more}

- [NuGet packages](../../../manual/packages.md)
