<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Apprendre F#

Essayez tout de suite une ligne, puis écrivez un petit programme avec une union, deux fichiers et un point d'arrêt.

Ceci est la visite guidée **Apprendre F#** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Ouvrir F# Interactive {#interactive}

F# Interactive exécute le code au fur et à mesure que vous l'entrez, sans projet. Il s'ouvre dans le volet « Terminal ».

Bouton dans l'IDE : **F# Interactive**

## 2. Essayer quelques lignes {#try}

Entrez ces lignes dans F# Interactive et appuyez sur Entrée après chacune :

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Les réponses sont 3 et 55. Deux points-virgules terminent votre saisie, et \|> passe une valeur à la fonction suivante. Marquez ensuite cette étape comme terminée.

## 3. Créer un programme F# {#create}

Choisissez Fichier > Nouveau > Solution. Dans la fenêtre, choisissez « Application console » (Console App), réglez le langage sur F#, entrez un nom et créez la solution.

## 4. Écrire le programme {#write}

Ouvrez Program.fs depuis le volet « Projets » et remplacez son texte par ces lignes :

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape est une union : une de ses valeurs est soit un cercle, soit un rectangle. match a une ligne pour chaque cas.

## 5. Exécuter le programme {#run}

Appuyez sur F5. Le volet « Terminal » affiche les deux formes et leurs aires, 3.1 et 6.0.

## 6. Laisser le compilateur trouver ce qui manque {#case}

Ajoutez cette ligne sous celle qui contient Circle of radius :

```fsharp
    | Square of side: float
```

OpenDevelop affiche maintenant un avertissement sur match : le cas Square manque. Ajoutez cette ligne sous celle qui contient \| Circle radius, et l'avertissement disparaît :

```fsharp
    | Square side -> side * side
```

Marquez ensuite cette étape comme terminée.

## 7. Utiliser deux fichiers {#files}

Cliquez avec le bouton droit sur le projet, choisissez Ajouter > Nouvel élément et créez un fichier vide nommé Shapes.fs. Déplacez-y tout ce qui se trouve au-dessus de la ligne for et mettez ceci au début :

```fsharp
module Shapes
```

La première ligne de Program.fs devient :

```fsharp
open Shapes
```

F# compile les fichiers dans l'ordre du volet « Projets » ; Shapes.fs doit donc se trouver au-dessus de Program.fs. « Monter » et « Descendre », dans le menu contextuel d'un fichier, changent l'ordre. Marquez ensuite cette étape comme terminée.

## 8. S'arrêter à un point d'arrêt {#breakpoint}

Cliquez dans la marge à gauche de la ligne contenant \| Circle radius pour placer un point d'arrêt, puis appuyez sur F5. Quand le programme s'arrête, pointez sur radius ou regardez dans le volet « Variables locales » (Affichage > Déboguer > Variables locales). F10 passe à la ligne suivante, F5 continue.

## 9. Continuer à apprendre {#more}

Le manuel indique ce qui fonctionne dans les projets F#, et comment tester et mettre en forme le code.

[Ouvrir le manuel](../../../manual/fsharp.md)

## En savoir plus {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
