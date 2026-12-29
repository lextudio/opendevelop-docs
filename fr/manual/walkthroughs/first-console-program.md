<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Votre premier programme console

Écrivez un jeu où il faut deviner un nombre, jouez-y et regardez à l'intérieur.

Ceci est la visite guidée **Votre premier programme console** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait.

## 1. Créer un programme console {#create}

Choisissez « Application console » (Console App), entrez un nom et créez la solution.

Bouton dans l'IDE : **Nouvelle solution**

## 2. Écrire le jeu {#write}

Ouvrez Program.cs depuis le volet « Projets » et remplacez son texte par ces lignes :

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Un nombre de 1 à 10 : ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Trop petit" : guess > secret ? "Trop grand" : "Exact !");
}
```

## 3. Exécuter le programme {#run}

Appuyez sur F5. Le programme demande un nombre dans le volet « Terminal ». Cliquez-y, tapez un nombre et appuyez sur Entrée, jusqu'à trouver le bon.

Bouton dans l'IDE : **Démarrer le débogage**

## 4. S'arrêter à un point d'arrêt {#breakpoint}

Cliquez dans la marge à gauche de la ligne contenant int.TryParse pour placer un point d'arrêt, puis appuyez sur F5. Le programme s'arrête à cette ligne. Pointez sur secret : vous connaissez le nombre avant de deviner. F5 continue, F10 passe à la ligne suivante.

## En savoir plus {#read-more}

- [Votre premier projet](../first-project.md)
- [Débogage](../debugging.md)
