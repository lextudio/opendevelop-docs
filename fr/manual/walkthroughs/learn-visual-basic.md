<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Apprendre Visual Basic

Écrivez un petit programme, regardez-le travailler et donnez une fenêtre au suivant.

Ceci est la visite guidée **Apprendre Visual Basic** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait.

## 1. Créer un programme console {#create}

Choisissez « Application console » (Console App), réglez le langage sur VB, entrez un nom et créez la solution.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Écrire vos premières lignes {#write}

Ouvrez Program.vb depuis le volet « Projets » et remplacez son texte par ces lignes :

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Exécuter le programme {#run}

Appuyez sur F5. Le programme demande votre nom dans le volet « Terminal ». Cliquez-y, tapez votre nom et appuyez sur Entrée.

Bouton dans l'IDE : **Démarrer le débogage**

## 4. Répéter une action {#loop}

Ajoutez une boucle au-dessus de End Sub et appuyez de nouveau sur F5 :

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Remplacez le 3 par un autre nombre et voyez ce qui se passe. Marquez ensuite cette étape comme terminée.

## 5. Observer le programme au travail {#breakpoint}

Cliquez dans la marge à gauche de la ligne de la boucle pour placer un point d'arrêt, puis appuyez sur F5. Le programme s'arrête à cet endroit. Pointez sur i ou name pour voir sa valeur, et appuyez sur F5 pour continuer.

## 6. Créer un programme avec une fenêtre {#window}

Arrêtez le programme avec Maj+F5. Créez ensuite une autre solution : choisissez « OpenAvalon Windows Forms App » et le langage VB. Il fonctionne sous Windows, macOS et Linux.

Bouton dans l'IDE : **Nouvelle solution**

## 7. Faire agir un bouton {#button}

Ouvrez Form1.vb et faites glisser un Button du volet « Boîte à outils » vers le formulaire. Double-cliquez dessus : l'éditeur ouvre la méthode de son clic. Écrivez cette ligne au-dessus de End Sub, appuyez sur F5 et cliquez sur votre bouton :

```vb
        MessageBox.Show("Hello!")
```

## 8. Continuer à apprendre {#more}

Le manuel en dit plus sur Visual Basic avec WPF et Windows Forms.

[Ouvrir le manuel](../../../manual/vb-fsharp-desktop.md)

## En savoir plus {#read-more}

- [Votre premier projet](../first-project.md)
