# Erste Schritte

Diese Anleitung erstellt eine Erweiterung mit einem Befehl, führt sie aus und zeigt, wie es weitergeht.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein einfaches Add-In schreiben](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Bevor Sie beginnen {#before-you-start}

Sie benötigen:

- OpenDevelop 6.0.0 oder neuer, das die API und die zugehörigen Build-Tools enthält;
- das .NET 11 SDK.

Den Quellcode von OpenDevelop brauchen Sie nicht.

## Das Projekt anlegen {#create-the-project}

Wählen Sie in OpenDevelop **Datei > Neu > Projektmappe** und dann die Vorlage **OpenDevelop Extension**. Sie legt drei Dateien an:

| Datei | Zweck |
|---|---|
| Die Projektdatei | Setzt `OpenDevelopUseExtensibility` und findet das installierte OpenDevelop, gegen das erstellt wird |
| `ExtensionEntryPoint.cs` | Benennt die Erweiterung, ihre Version und ihren Herausgeber |
| `HelloCommand.cs` | Ein Befehl im Menü **Extras** |

Sie können auch von einer Kopie des Beispiels [HelloCommand](../../extensibility/samples/HelloCommand) ausgehen. Die Beispiele halten ihre gemeinsamen Projekteinstellungen in [Directory.Build.props](../../extensibility/samples/Directory.Build.props), kopieren Sie also auch diese Datei.

## Den Befehl ansehen {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` teilt dem Build mit, dass diese Klasse der IDE etwas hinzufügt.
- `CommandConfiguration` sagt, wie der Befehl heißt und wo er erscheint.
- `ExecuteCommandAsync` wird ausgeführt, wenn der Benutzer den Befehl wählt.
- `Extensibility` ist der Zugang zu jedem Teil der API. `Shell()` ist einer ihrer Bereiche.

Ein Manifest müssen Sie nicht schreiben. Der Build erzeugt die `.addin`-Datei aus Ihren `[Contribution]`-Klassen.

## Ausführen und debuggen {#run-and-debug-it}

Drücken Sie in OpenDevelop **F5**. Ein zweites OpenDevelop startet mit Ihrer geladenen Erweiterung und einer eigenen Konfiguration, sodass Ihre normalen Einstellungen nicht betroffen sind. Wählen Sie **Extras > Say Hello**; der Befehl der Vorlage hat einen ähnlichen Namen.

Ohne die IDE erstellen Sie das Projekt und starten OpenDevelop mit dem Ausgabeordner:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Verwenden Sie unter Windows und Linux den Pfad Ihres eigenen OpenDevelop.

## Wenn etwas nicht funktioniert {#if-something-does-not-work}

| Symptom | Ursache |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop befindet sich nicht am Standardspeicherort. Setzen Sie `OPENDEVELOP_APP_PATH` auf seine ausführbare Datei. |
| Der Build findet OpenDevelop, aber nicht `OpenDevelop.Extensibility` | Dieses OpenDevelop ist zu alt. Installieren Sie 6.0.0 oder neuer. |
| Der Befehl fehlt im Menü | Die Klasse hat kein `[Contribution]`-Attribut, oder ihre Konfiguration hat keine Platzierung. |

## Wie es weitergeht {#next}

Lesen Sie [So funktionieren Erweiterungen](concepts.md), dann die Anleitung für den Teil, den Sie brauchen.
