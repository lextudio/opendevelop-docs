# Visual Basic et F# avec WPF et Windows Forms

Un programme WPF ou Windows Forms peut aussi s'écrire en Visual Basic ou en F#, et avec [OpenAvalon](../ui-framework/openavalon.md) il s'exécute sous Windows, macOS et Linux. Cette page indique ce qui fonctionne dans chaque langage. Pour tout le reste concernant F#, voir [Projets F#](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pour suivre les étapes dans l'IDE, utilisez une visite guidée : [Votre premier programme WPF](walkthroughs/first-wpf-program.md), [Votre premier programme Windows Forms](walkthroughs/first-windows-forms-program.md), [Apprendre Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Modèles {#templates}

| Modèle | Nom court | Langages |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application et les bibliothèques WPF du SDK .NET, pour le WPF de Microsoft | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App et les bibliothèques du SDK .NET, pour le Windows Forms de Microsoft | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Choisissez **Fichier > Nouveau > Solution** et saisissez `openavalon` dans la zone de recherche pour trouver les deux premiers. Le SDK .NET lui-même n'a de modèle F# pour aucun des deux.

Un projet Visual Basic issu d'un modèle du SDK .NET nécessite une modification, la première ligne du fichier projet :

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Migrer un programme](../ui-framework/migrating.md) en dit davantage à ce sujet.

## Le concepteur {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Fonctionne, événements compris | Fonctionne, événements compris |
| F# | Fonctionne, événements compris | Non disponible. Écrivez le formulaire dans le code |

Dans une fenêtre Visual Basic, un nouveau bouton a été ajouté au XAML, et l'étape d'événement y a écrit `Click="okButton_Click"` et cette méthode dans `MainWindow.xaml.vb` :

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Dans un formulaire Visual Basic, le concepteur a écrit le bouton, son texte et son événement dans `Form1.Designer.vb`, et la méthode vide dans `Form1.vb`. [Concepteurs visuels](designers.md#edit-a-window-or-a-form) donne les étapes.

## Événements dans une fenêtre F# {#events-in-an-f-window}

F# n'a pas de classes partielles. La génération crée la classe `MainWindow` entière à partir de `MainWindow.xaml` ; les méthodes d'événement vont donc dans une classe qui en hérite :

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Démarrez le programme avec cette classe, et non avec `MainWindow`. Chaque élément ayant un `x:Name` est un champ de la fenêtre ; vous pouvez donc aussi attacher un événement dans le code : `window.okButton.Click.Add(fun _ -> ...)`.

L'étape d'événement du concepteur ajoute la méthode à la classe qui hérite de la fenêtre et écrit `Click="okButton_Click"` dans le XAML. Un seul **Défaire** annule les deux. La nouvelle méthode ne fait encore rien :

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

Le modèle **OpenAvalon WPF Application** a cette classe. C'est `MainWindowCode` dans `MainWindow.fs`, et `Program.fs` démarre le programme avec elle. Un projet que vous avez créé auparavant n'a pas de classe de ce type. Le concepteur laisse alors le XAML tel quel, et un message montre la ligne à ajouter. Écrivez la classe, démarrez le programme avec elle et choisissez de nouveau l'événement.

Vous pouvez aussi [saisir le nom de la méthode](designers.md#event-names) dans la liste des événements. Le concepteur ajoute alors de la même façon une méthode portant ce nom.

Sans la méthode, le programme se génère quand même, mais il s'arrête au démarrage avec « Method 'MainWindow.okButton_Click' not found ». À partir d'OpenAvalon 12.0.0-preview.225, la génération vous avertit. L'avertissement `LWXSG1004` nomme la ligne du XAML, la méthode et la classe qui en a besoin. Je l'ai vu dans un projet issu du nouveau modèle, et il a disparu quand j'ai ajouté la méthode. Dans une version de test de 6.0.0 sous macOS, le concepteur a aussi ajouté la méthode à `MainWindowCode`, et le programme s'est généré et a démarré.

## Générer avec OpenAvalon {#building-with-librewpf-and-librewinforms}

Ces projets se génèrent sous macOS avec une puce Apple, .NET 11 et `OpenAvalon.Sdk` 12.0.0-preview.242. Avec 12.0.0-preview.220, je les ai aussi démarrés, et ils ont continué à fonctionner pendant douze secondes :

| Projet | Langage |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` avec la première ligne modifiée | Visual Basic |
| `winforms` avec la première ligne modifiée | Visual Basic |

J'ai essayé le concepteur et les événements d'une fenêtre F# dans des versions de test de 6.0.0, au moyen de l'automatisation de l'IDE. Je n'ai pas essayé Windows, Linux, ni les projets qui utilisent WPF de Microsoft ou Windows Forms de Microsoft, qui ne s'exécutent que sous Windows.
