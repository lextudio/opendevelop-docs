# Fenêtres Outil et boîtes de dialogue

Votre extension s'exécute dans un autre processus ; elle ne peut donc pas créer de contrôles dans l'IDE. À la place, elle fournit deux choses : le XAML et un contexte de données. OpenDevelop affiche le XAML et maintient les liaisons à jour entre les processus.

Le code complet de ce guide se trouve dans l'exemple [WordCount](../../extensibility/samples/WordCount).

## La fenêtre Outil {#the-tool-window}

```csharp
[Contribution]
public sealed class WordCountToolWindow : ToolWindow
{
	public override ToolWindowConfiguration ToolWindowConfiguration => new("Word Count") {
		Placement = ToolWindowPlacement.Bottom,
		AllowAutoCreation = false,
	};

	public override Task<RemoteUserControl> GetContentAsync(CancellationToken cancellationToken)
		=> Task.FromResult(new RemoteUserControl(WordCountData.Shared, Xaml));
}
```

`Placement` est l'endroit où la fenêtre apparaît la première fois : `Left`, `Right`, `Bottom`, `Floating`, ou `Document` pour un onglet à côté des fichiers ouverts. Avec `AllowAutoCreation = false`, elle reste fermée jusqu'à ce que l'utilisateur ou votre code l'affiche.

## Le XAML {#the-xaml}

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Margin="8">
  <TextBlock Text="{Binding Summary}" />
  <Button Content="Clear" Command="{Binding Clear}" />
</StackPanel>
```

Le XAML a les limites suivantes :

- Il ne peut utiliser que les types WPF standard, pas vos propres contrôles ni convertisseurs.
- Il n'a ni code-behind ni gestionnaires d'événements. Utilisez des liaisons et des commandes.
- Pour afficher une image que vous fournissez, liez-la à son URI `file:///`, et non à un simple chemin.

## Le contexte de données {#the-data-context}

Dérivez de `NotifyPropertyChangedObject`. Définissez les propriétés avec `SetProperty` et utilisez `AsyncCommand` pour les boutons :

```csharp
public sealed class WordCountData : NotifyPropertyChangedObject
{
	string summary = "";

	public WordCountData()
		=> Clear = new AsyncCommand((parameter, cancellationToken) => {
			Summary = "";
			return Task.CompletedTask;
		});

	public string Summary {
		get => summary;
		set => SetProperty(ref summary, value);
	}

	public AsyncCommand Clear { get; }
}
```

Les propriétés peuvent être du texte, des nombres, des booléens, d'autres objets de ce type et des listes de ceux-ci. Utilisez `ObservableList<T>` pour une liste qui change. Si votre processus se termine, l'IDE recrée la fenêtre Outil avec un nouveau contexte de données ; enregistrez donc tout ce qui ne doit pas être perdu.

## L'afficher {#show-it}

```csharp
await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
```

## Invites et boîtes de dialogue {#prompts-and-dialogs}

Pour poser une question, vous n'avez besoin d'aucun XAML :

```csharp
bool confirmed = await Extensibility.Shell().ShowPromptAsync("Delete the file?", PromptOptions.OKCancel, cancellationToken);
string? name = await Extensibility.Shell().ShowPromptAsync("Name:", InputPromptOptions.Default, cancellationToken);
```

Pour votre propre contenu, passez un `RemoteUserControl` à `ShowDialogAsync` :

```csharp
DialogResult result = await Extensibility.Shell().ShowDialogAsync(
	new RemoteUserControl(data, Xaml), "Title", DialogOption.OKCancel, cancellationToken);
```

D'autres membres figurent dans la référence pour [ToolWindows](../../extensibility/reference/OpenDevelop.Extensibility.ToolWindows.md) et [Shell](../../extensibility/reference/OpenDevelop.Extensibility.Shell.md).
