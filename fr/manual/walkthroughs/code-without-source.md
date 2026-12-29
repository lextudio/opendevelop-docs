<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Regarder dans du code sans sa source

Lisez comment fonctionne une bibliothèque et entrez-y avec le débogueur.

Ceci est la visite guidée **Regarder dans du code sans sa source** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer un programme {#create}

Créez un programme console et remplacez le texte de Program.cs (Program.vb) par ces lignes :

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Ouvrir le code d'une bibliothèque {#open}

Maintenez Ctrl enfoncée et cliquez sur Join. OpenDevelop retransforme en C# la bibliothèque compilée de .NET et ouvre la méthode. L'onglet porte un cadenas : vous pouvez lire ce code, mais pas le modifier. La bibliothèque est volumineuse, la première fois prend donc un moment.

Marquez ensuite cette étape comme terminée.

## 3. L'explorer {#browse}

Le volet « Projets » affiche la bibliothèque comme un projet en lecture seule, avec ses espaces de noms et ses types. « Aller à la définition » et « Trouver les références » y fonctionnent comme dans votre propre code. Cliquez avec le bouton droit sur une méthode et choisissez « Afficher l’IL » pour voir ce que l'ordinateur exécute.

Marquez ensuite cette étape comme terminée.

## 4. Autoriser le pas à pas dans les bibliothèques {#justmycode}

Ouvrez Outils > Options > Débogage en cours et désactivez « Utiliser 'Seulement mon code' pour le pas-à-pas ». Cette option maintient le débogueur dans votre propre code ; réactivez-la donc ensuite.

Marquez ensuite cette étape comme terminée.

## 5. Entrer dans la bibliothèque {#step}

Cliquez dans la marge à gauche de la ligne contenant Join pour placer un point d'arrêt, puis appuyez sur F5. Quand le programme s'arrête, F11 entre dans la bibliothèque et Maj+F11 en ressort. La première entrée dans une bibliothèque peut prendre une minute ou plus.

## 6. Ouvrir n'importe quel fichier .NET {#assembly}

Choisissez un .dll, un .exe ou un package NuGet. Aucune solution n'est nécessaire. « Enregistrer en tant que projet C# », dans son menu contextuel, écrit tout son code dans un dossier.

Bouton dans l'IDE : **Ouvrir un assembly**

## En savoir plus {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Débogage](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
