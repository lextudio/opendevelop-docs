# So funktionieren Erweiterungen

Fünf Ideen erklären den größten Teil der API.

## 1. Beiträge werden deklariert, nicht registriert {#1-contributions-are-declared-not-registered}

Eine Erweiterung besteht aus Klassen und statischen Eigenschaften, die mit `[Contribution]` markiert sind: Befehle, Toolfenster, Einstellungen und so weiter. Genau eine Klasse leitet von `Extension` ab und beschreibt die Erweiterung als Ganzes:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Das erste Argument ist die Identität der Erweiterung. Behalten Sie es in jeder Version bei, weil OpenDevelop daran Updates erkennt.

Der Build liest die Konfigurationen und schreibt sie in das `.addin`-Manifest. OpenDevelop kann daher Ihre Menüeinträge anzeigen, ohne Ihren Code zu laden. Das hat eine Folge: Eine Konfiguration wird zur Erstellungszeit ausgewertet und darf daher von nichts abhängen, das erst zur Laufzeit bekannt ist.

## 2. Eine Erweiterung läuft in einem eigenen Prozess {#2-an-extension-runs-in-its-own-process}

Standardmäßig startet OpenDevelop Ihre Erweiterung in einem separaten Prozess, sobald einer ihrer Beiträge zum ersten Mal verwendet wird. Stürzt die Erweiterung ab, läuft die IDE weiter.

Setzen Sie `RequiresInProcessHosting = true` in der `ExtensionConfiguration` nur, wenn Sie etwas brauchen, das nur im IDE-Prozess funktioniert, etwa einen Projekttyp oder eine Designeransicht. Damit geben Sie diesen Schutz auf.

Die API ist in beiden Fällen dieselbe.

## 3. Alles ist asynchron {#3-everything-is-asynchronous}

Jeder Aufruf an die IDE gibt einen `Task` zurück und nimmt als letzten Parameter ein `CancellationToken` entgegen. Ihr Code läuft in einem Hintergrundthread und nie im UI-Thread der IDE.

- Reichen Sie das Token weiter, das Sie erhalten haben.
- Blockieren Sie nicht mit `.Result` oder `.Wait()`.

## 4. Sie erhalten Momentaufnahmen und ändern Dinge stapelweise {#4-you-get-snapshots-and-you-change-things-in-batches}

Die API gibt Ihnen nie ein lebendes Objekt der IDE. Sie lesen eine *Momentaufnahme* (Snapshot), eine unveränderliche Kopie eines Dokuments oder Projekts zu einem Zeitpunkt. Um etwas zu ändern, senden Sie einen *Stapel* (Batch), der sich auf die Momentaufnahme bezieht:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Wenn der Benutzer nach Ihrer Momentaufnahme etwas eingegeben hat, schlägt der Stapel als Ganzes fehl und ändert nichts. Prüfen Sie `response.Succeeded`, nehmen Sie eine neue Momentaufnahme und versuchen Sie es erneut, wenn das sinnvoll ist.

## 5. Einschränkungen sind Daten {#5-constraints-are-data}

`EnabledWhen` und `VisibleWhen` entscheiden, wann ein Befehl verfügbar ist. Sie sind Beschreibungen, die die IDE selbst auswertet, nicht Ihr Code, sodass Ihre Erweiterung nicht geladen sein muss:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Kombinieren Sie Einschränkungen mit `&`, `|` und `!`. `ClientContextKey` listet die Werte, die Sie prüfen können.

## Die Bereiche der API {#the-areas-of-the-api}

Innerhalb eines Beitrags führt `Extensibility` zu diesen Bereichen:

| Bereich | Verwenden Sie ihn für |
|---|---|
| `Shell()` | Eingabeaufforderungen, Dialoge, Dateiauswahl, Fortschrittsanzeige, die Zwischenablage, Toolfenster |
| `Documents()` | Öffnen, Speichern und Schließen von Dateien sowie Dokumentereignisse |
| `Editor()` | Text, Auswahl und Optionen geöffneter Editoren sowie Änderungen |
| `Workspaces()` | [Die Projektmappe und ihre Projekte](projects.md) |
| `Views()` | Kanäle des Bereichs „Ausgabe“ |
| `Languages()` | Diagnosen und Sprachserver |
| `Settings()` | Lesen und Schreiben von Einstellungen |
| `Configuration()` | Daten, die Ihre Erweiterung für sich selbst speichert |

## Ihre eigenen Dienste {#your-own-services}

Überschreiben Sie `InitializeServices` in der Klasse `Extension`, um Dienste zu registrieren. Beiträge erhalten sie über ihre Konstruktoren:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versionen {#versions}

Die API hat eine eigene Version, die *Vertragsversion*, die von der Version von OpenDevelop unabhängig ist. Eine neue Nebenversion fügt der API nur etwas hinzu. Eine neue Hauptversion kann Teile davon entfernen oder ändern. Eine Erweiterung läuft in jedem OpenDevelop mit derselben Hauptversion und mindestens der Nebenversion, mit der sie erstellt wurde. Andernfalls deaktiviert OpenDevelop sie und sagt dem Benutzer, warum. Erstellen Sie also gegen das älteste OpenDevelop, das Sie unterstützen möchten.

Diese Zusage gilt nicht für:

- die [experimentelle API](#experimental-api) weiter unten
- die eigenen Klassen der IDE, etwa die, die eine `HostContribution` nennt. Sie sind für Erweiterungen mit `RequiresInProcessHosting` gedacht und können sich in jeder Version von OpenDevelop ändern.
- Namen, die Sie als Text schreiben: die Pfade von `CommandPlacement.AtPath` und Bildressourcen wie `Icons.16x16.FindIcon`. Verwenden Sie nach Möglichkeit `CommandPlacement.KnownPlacements` und `ImageMoniker.KnownValues`.

### Experimentelle API {#experimental-api}

Manche Typen und Member tragen keine Kompatibilitätszusage. Der Compiler meldet einen Fehler, wenn Sie sie verwenden, und die [API-Referenz](../../extensibility/reference/README.md) listet sie mit der Kennzeichnung **Experimental**:

| Fehler | Was er kennzeichnet |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, das visuelle Designer hinzufügt. Nur die eigenen Designer von OpenDevelop verwenden es, weil sich seine Form noch ändert. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` und einige andere Member, die die IDE selbst implementiert und aufruft. Erweiterungen brauchen sie nicht. |
| `ODEXT003` | Eigene API von OpenDevelop, für die VisualStudio.Extensibility nichts Vergleichbares hat. Ihre Form steht noch nicht fest. |

Sie können sich in jeder Version ändern oder verschwinden, auch in Nebenversionen. Wenn Sie einen Designer veröffentlichen möchten, [eröffnen Sie bitte ein Issue](https://github.com/lextudio/OpenDevelop/issues) und sagen Sie uns, was Sie brauchen.
