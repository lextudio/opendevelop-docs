<!-- Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE. -->

# C# dans un seul fichier

Écrivez, exécutez et déboguez un programme sans projet.

Ceci est la visite guidée **C# dans un seul fichier** de l'IDE. Dans l'IDE, **Aide > Visites guidées** montre les mêmes étapes et coche ce que vous avez fait. Elle n'existe pas dans la version web.

## 1. Créer le fichier {#create}

Choisissez « C# File-Based App » et enregistrez le fichier sous le nom hello.cs dans un dossier vide.

Bouton dans l'IDE : **Nouveau fichier**

## 2. Écrire le programme {#write}

Remplacez le texte du fichier par ces lignes, puis enregistrez-le :

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. L'exécuter {#run}

Cliquez avec le bouton droit dans l'éditeur et choisissez « Exécuter l'application basée sur un fichier », ou utilisez ce bouton. La sortie s'affiche dans le volet « Terminal ».

Bouton dans l'IDE : **Exécuter l'application basée sur un fichier**

## 4. S'arrêter à un point d'arrêt {#breakpoint}

Cliquez dans la marge à gauche de la ligne contenant Console.WriteLine pour placer un point d'arrêt, puis démarrez le débogueur avec ce bouton. Quand le programme s'arrête, regardez i et name dans le volet « Variables locales » (Affichage > Déboguer > Variables locales). F10 passe à la ligne suivante, F5 continue.

Bouton dans l'IDE : **Déboguer l'application basée sur un fichier**

## 5. Lui passer un argument {#arguments}

Choisissez Déboguer > Paramètres de lancement de l'application basée sur un fichier. Dans le fichier qui s'ouvre, définissez les arguments, enregistrez-le et exécutez à nouveau le programme :

```json
"commandLineArgs": "Ada"
```

## 6. Utiliser un package NuGet {#package}

Placez ces deux lignes au début de hello.cs :

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Ajoutez cette ligne à la fin et exécutez à nouveau le programme :

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. En faire un projet {#convert}

Quand le programme ne tient plus dans un seul fichier, ce bouton écrit un projet dans un dossier à côté. Votre fichier reste tel quel.

Bouton dans l'IDE : **Convertir l'application basée sur un fichier en projet**

## En savoir plus {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projets et solutions](../projects.md#file-based-apps)
