<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Votre premier programme WPF

Concevez une fenêtre, faites agir un bouton et déboguez-le.

Ceci est la visite guidée **Votre premier programme WPF** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait.

## 1. Créer un projet WPF {#create}

Choisissez une application WPF, entrez un nom et créez la solution. « OpenAvalon WPF Application » fonctionne sous Windows, macOS et Linux.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Concevoir la fenêtre {#design}

Ouvrez MainWindow.xaml. Faites glisser un Button du volet « Boîte à outils » vers la fenêtre, puis modifiez son Content dans le volet « Propriétés ».

## 3. Faire agir le bouton {#code}

Double-cliquez sur le bouton dans le concepteur. L'éditeur ouvre son gestionnaire Click. Écrivez-y cette ligne :

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Exécuter le programme {#run}

Appuyez sur F5, puis cliquez sur votre bouton dans la fenêtre qui s'ouvre.

Bouton dans l'IDE : **Démarrer le débogage**

## 5. S'arrêter à un point d'arrêt {#breakpoint}

Cliquez dans la marge à gauche de la ligne contenant MessageBox.Show pour placer un point d'arrêt. Appuyez sur F5 et cliquez de nouveau sur le bouton : le programme s'arrête à cette ligne. F5 continue, F10 passe à la ligne suivante.

## En savoir plus {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
