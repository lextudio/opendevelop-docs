# C# et F# Interactive

Une fenêtre interactive exécute le code à mesure que vous le saisissez, sans projet. Servez-vous-en pour essayer une expression ou quelques lignes d'un fichier. OpenDevelop dispose de **C# Interactive** et de **F# Interactive**, tous deux dans le volet [**Terminal**](terminal.md).

Les deux font partie d'OpenDevelop à partir de 6.0.0. Les versions plus anciennes n'ont pas C# Interactive, et leur F# Interactive a besoin de `fsi.exe` du .NET Framework ; il ne fonctionne donc pas sous macOS ni Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Essayer C# tout de suite](walkthroughs/csharp-interactive.md), [Apprendre F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## En ouvrir une {#open}

Choisissez **Affichage > C# Interactive** ou **Affichage > F# Interactive**. Elle s'exécute avec le SDK .NET sélectionné dans **Outils > Options > .NET SDK**, voir [SDK .NET](dotnet-sdks.md). Elle travaille dans le dossier de la solution ouverte, ou dans le dossier ouvert.

Ceci exécute du code ; elle ne démarre donc pas tant que le dossier est en Mode restreint. Voir [Approbation de l'espace de travail](workspace-trust.md).

## Saisir du code {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- En C#, omettez le point-virgule final pour voir la valeur d'une expression. Une ligne avec point-virgule n'affiche rien.
- Ce que vous définissez reste disponible pour les saisies suivantes.
- Une saisie incomplète continue à la ligne suivante, qui commence par un point. Elle s'exécute quand elle est complète.
- C# Interactive connaît les espaces de noms d'un nouveau projet console ; `List<int>` ou `File` ne nécessitent donc pas de `using`.
- En F#, terminez une saisie par `;;`.

## Envoyer du code depuis l'éditeur {#send-code}

Sélectionnez du code dans un fichier C# ou F# et appuyez sur **Alt+Enter**, ou choisissez **Envoyer à C# Interactive** ou **Envoyer à F# Interactive** dans le menu du clic droit de l'éditeur ou dans le menu **Editer**. Sur un Mac, Alt est la touche Option.

Sans sélection, OpenDevelop envoie la ligne du point d'insertion et déplace le point d'insertion à la ligne suivante ; vous pouvez donc appuyer plusieurs fois sur la touche pour parcourir un fichier. La fenêtre s'ouvre si elle ne l'est pas encore, et le clavier reste dans l'éditeur. Pour F#, OpenDevelop ajoute le `;;`.

C# Interactive ne connaît pas votre projet : il n'a aucune référence aux types propres au projet ni à ses packages.

## Commandes de C# Interactive {#commands}

| Commande ou touche | Ce qu'elle fait |
|---|---|
| `#help` | Répertorie les commandes et affiche le dossier et la version de .NET |
| `#reset` | Oublie tout et recommence |
| `#clear` | Vide l'écran |
| `#r "path.dll"` | Ajoute une référence |
| `#load "file.csx"` | Exécute un fichier dans la fenêtre |
| `#exit` | La termine |
| Tab | Complète un nom |
| Alt+Haut, Alt+Bas | Saisies précédentes et suivantes |
| Ctrl+C | Arrête le code en cours d'exécution |

Si le code ne s'arrête pas dans les deux secondes après Ctrl+C, C# Interactive redémarre et ses variables sont perdues. C'est le cas d'une boucle sans fin.

F# Interactive est le `dotnet fsi` du SDK. `#help;;` répertorie ses commandes et `#quit;;` le termine. Envoyez de nouveau du code pour en démarrer un nouveau.

Pour vous arrêter à des points d'arrêt, déboguez plutôt le fichier : voir [Applications basées sur un fichier C#](projects.md#file-based-apps).

## Ce que j'ai essayé {#what-i-tried}

Sous macOS avec une puce Apple et le SDK .NET 11, avec une version de test de 6.0.0 : les deux fenêtres, Alt+Enter ligne par ligne dans les deux langages, une erreur C# et une exception, `#help`, Ctrl+C dans une boucle sans fin et le redémarrage de F# Interactive après `#quit;;`. Je n'ai pas essayé `#r`, `#load`, `#reset`, la complétion, ni Windows et Linux.
