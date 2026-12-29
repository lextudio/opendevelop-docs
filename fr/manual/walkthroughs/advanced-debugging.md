<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# Débogage avancé

Conditions, points de journalisation, exceptions, threads, Hot Reload et plus encore.

Ceci est la visite guidée **Débogage avancé** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Préparer un programme {#prepare}

Créez un programme console C# et remplacez le texte de Program.cs par ces lignes :

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. S'arrêter seulement quand c'est utile {#condition}

Cliquez dans la marge à gauche de la ligne contenant total += Square(i) pour placer un point d'arrêt, puis cliquez dessus avec le bouton droit. Choisissez « Conditionnel », saisissez i == 50 et appuyez sur F5. Le programme ne s'arrête qu'au 50e tour.

## 3. Examiner et modifier des valeurs {#inspect}

Placez le point d'insertion sur total et appuyez sur Maj+F9. « Espion express » affiche sa valeur et évalue aussi des expressions comme total / i. Dans le volet « Variables locales » (Affichage > Déboguer > Variables locales), vous pouvez donner une autre valeur à i ; le programme continue avec elle.

## 4. Avancer jusqu'où vous voulez {#step}

F11 entre dans Square, Maj+F11 en ressort, F10 passe par-dessus un appel. Cliquez avec le bouton droit sur une ligne et choisissez « Exécuter jusqu'au curseur » pour y aller directement, ou « Définir l'instruction suivante » pour continuer à partir de là sans exécuter les lignes intermédiaires.

## 5. Écrire dans la sortie au lieu de s'arrêter {#log}

Cliquez avec le bouton droit sur le point d'arrêt, effacez la condition, choisissez « Journal » et saisissez ce texte :

```text
{i}: {total}
```

Appuyez sur F5. Le programme ne s'arrête pas et le volet « Sortie » affiche les valeurs de chaque tour.

## 6. S'arrêter aux exceptions {#exceptions}

Le débogueur s'arrête à une exception que personne ne gère et affiche une fiche avec son type et son message. Pour s'arrêter aussi aux exceptions gérées, activez « Pause lors des exceptions gérées » dans Outils > Options > Débogage en cours. « Choisir les exceptions » permet de préciser lesquelles.

## 7. Examiner les threads et les tâches {#threads}

Quand un programme est en pause, Affichage > Déboguer propose des volets pour cela : « Piles parallèles » dessine les appels de tous les threads en une seule image, « Tâches » liste les travaux asynchrones non terminés et « Threads » permet de passer à un thread ou de le figer.

## 8. Modifier le code pendant l'exécution {#hot-reload}

Arrêtez le programme et remplacez les lignes situées au-dessus de Square par celles-ci :

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Appuyez sur F5. Remplacez ensuite n \* n par n + n et choisissez Déboguer > Appliquer les modifications Hot Reload. Le programme en cours d'exécution affiche le nouveau résultat.

## 9. Déboguer un programme déjà en cours {#attach}

Déboguer > Attacher au processus se connecte à un programme .NET en cours d'exécution, et « Détacher » le laisse continuer. Déboguer > Enregistrer l'image mémoire sous conserve l'état d'un programme en pause dans un fichier, que « Déboguer une image mémoire » ouvre plus tard.

## 10. Aller plus loin {#more}

Le manuel décrit toutes les fenêtres et commandes du débogueur.

[Ouvrir le manuel](../debugging.md)
