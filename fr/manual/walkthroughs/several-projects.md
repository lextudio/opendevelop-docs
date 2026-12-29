<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Travailler avec plusieurs projets

Placez du code dans sa propre bibliothèque et utilisez-le depuis votre programme.

Ceci est la visite guidée **Travailler avec plusieurs projets** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer un programme {#create}

Choisissez « Application console » (Console App), entrez un nom et créez la solution.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Ajouter une bibliothèque de classes {#library}

Cliquez avec le bouton droit sur la solution dans le volet « Projets » et choisissez Ajouter > Nouveau projet. Choisissez « Bibliothèque de classe » (Class Library) et nommez-la Greetings. Sa version de .NET ne doit pas être plus récente que celle du programme.

Marquez ensuite cette étape comme terminée.

## 3. Y écrire une classe {#class}

Ouvrez le fichier Class1.cs (Class1.vb) de Greetings et remplacez son texte par ces lignes :

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public la rend visible pour les autres projets.

Marquez ensuite cette étape comme terminée.

## 4. Ajouter une référence {#reference}

Cliquez avec le bouton droit sur le projet de votre programme et choisissez « Ajouter une référence ». Dans l'onglet « Projets », cochez la case de Greetings et choisissez « Ajouter ».

Marquez ensuite cette étape comme terminée.

## 5. Utiliser la bibliothèque {#use}

Remplacez le texte de Program.cs (Program.vb) par ces lignes :

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Marquez ensuite cette étape comme terminée.

## 6. Exécuter le programme {#run}

Appuyez sur F5. OpenDevelop génère d'abord Greetings, car le programme y fait référence, puis démarre le programme. Pour démarrer un autre projet, cliquez dessus avec le bouton droit et choisissez « Définir comme projet de démarrage ».

Bouton dans l'IDE : **Démarrer le débogage**

## En savoir plus {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projets et solutions](../projects.md)
