# Keystone Shell: Produkte auf Basis des OpenDevelop-Hosts {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell ist ein Experiment, das OpenDevelop auf eigenständige Produkte zurückschneidet. Ein Produkt besteht aus dem Fenster und dem Add-In-Lader von OpenDevelop mit eigenem Namen und Symbol, nur den Teilen der IDE, die es braucht, und einer oder mehreren Erweiterungen. Visual Studio hatte mit seiner Isolated Shell dieselbe Idee. „Keystone Shell“ ist ein Codename, wie Keystone selbst.

Diese Seite erklärt, wie es funktioniert und warum. Sie beschreibt nicht, wie man ein Produkt erstellt, weil es dafür noch kein SDK gibt.

::: warning Stand
Der Standard ist ein Entwurf und während 6.x experimentell. Es gibt drei Produkte ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) und [OpenProbe](../tools/openprobe.md)), und ich habe sie nur lokal unter macOS mit Apple Silicon erstellt und ausprobiert. Nichts kann heruntergeladen werden, und Windows und Linux wurden nicht ausprobiert.
:::

## Die Idee {#the-idea}

Manches, was OpenDevelop kann, ist auch ohne eine IDE drumherum nützlich: Container verwalten, eine kompilierte Bibliothek lesen, ein Programm profilieren. Statt für jede Aufgabe eine zweite App zu schreiben, ist die Erweiterung, die die Arbeit erledigt, dieselbe, die auch die IDE lädt. Das Produkt fügt nur einen Namen, ein Symbol und eine Liste hinzu.

Daraus folgen vier Regeln:

- **Eine Erweiterung, zwei Zuhause.** Ein Produkt enthält keinen Funktionscode. Seine Funktionen stecken in Erweiterungen, die auch unverändert in der IDE laden, und eine Erweiterung fragt nie, in welchem Produkt sie läuft. Sie fragt, ob eine Fähigkeit vorhanden ist.
- **Nur Keystone.** Erweiterungen in einem Produkt verwenden ausschließlich die [Keystone-API](concepts.md). Das alte Add-In-System legt die Interna des Hosts offen, und ein darauf aufbauender Standard würde sie festschreiben.
- **Teile nur auf Wunsch.** Ein Produkt zeigt die Fenster des Hosts, die es auflistet, und sonst nichts. Ein Teil, den ein späterer Host hinzufügt, ist in den bestehenden Produkten ausgeschaltet, sodass eine Aktualisierung des Hosts ihnen nie ein Menü hinzufügt.
- **Kein gemeinsamer Zustand.** Ein Produkt hat seinen eigenen Einstellungsordner, seine eigene Einzelinstanz-Identität, seinen eigenen temporären Ordner und seine eigene macOS-Bundle-ID. Es liest oder schreibt nie die Einstellungen von OpenDevelop, sodass beide nebeneinander laufen können.

## Was ein Produkt ist {#what-a-product-is}

Ein Produkt ist ein Ordner mit einer Datei `product.json` im Stammverzeichnis der Anwendung. Der Host liest sie vor allem anderen, auch vor dem Startbildschirm. Ohne sie ist der Host OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` ist ein Reverse-DNS-Name. Der Einstellungsordner, die Einzelinstanz-Identität und die Bundle-ID leiten sich davon ab, daher ändert er sich nie.
- `name`, `version`, `publisher` und `icon` werden in der Titelleiste, im macOS-Menü, in Meldungsfenstern und im Info-Fenster verwendet. Es gibt keinen Ersatznamen: Ein Produkt ohne Namen wird nicht erstellt.
- `extensions` listet genau die Erweiterungen auf, die geladen werden. Alles andere im Ordner wird ignoriert.
- `workspace` ist der größte Arbeitsbereich, den das Produkt öffnen kann: `none`, `folder` oder `solution`. Der Host akzeptiert `solution` noch nicht.
- `updates` ist optional. Ohne diesen Eintrag sucht das Produkt nie nach Updates, und es verwendet nie den Feed von OpenDevelop.

## Teile {#parts}

Ein Teil ist ein benanntes Stück der eigenen Fenster des Hosts. Ein Produkt benennt Teile, nie Menüpfade oder Klassennamen, sodass der Host seine Menüs und Bereiche frei verschieben kann. Die erste Version hat diese:

| Teil | Was er hinzufügt |
|---|---|
| (immer) | Das Fenster, die Statusleiste und die Menüs Datei > Beenden, Ansicht, Fenster und Hilfe > Info |
| `options` | Extras > Optionen |
| `themes` | Die Auswahl des Designs. Ohne ihn folgt das Produkt dem System |
| `terminal` | Der Bereich „Terminal“ |
| `output` | Der Bereich „Ausgabe“ |
| `editor` | Textdokumente sowie die Menüs Bearbeiten, Format und Suchen |
| `folders` | Ordner öffnen, die Ordneransicht und das Arbeitsbereichsvertrauen. Benötigt `editor` |
| `decompiler` | Der Assemblybrowser und der Decompiler des ILSpy-Add-Ins mit ILSpys eigenen Menüeinträgen. Benötigt `editor` |

`properties`, `errors`, `projects` und `debugger` werden im Standard ebenfalls genannt, aber der Host implementiert sie noch nicht. Ein Name, den der Host nicht kennt, bricht den Start mit einer Meldung ab.

Ein Menü ohne Einträge wird nicht angezeigt. Ein Menü, dem eine aufgelistete Erweiterung Einträge hinzufügt, wird angezeigt, selbst wenn es ein Menü des Hosts ist, das das Produkt sonst nicht hätte, etwa Analyse in OpenProbe.

## Was der Host lädt {#what-the-host-loads}

Der Host lädt nur die Add-Ins hinter den aufgelisteten Teilen und die aufgelisteten Erweiterungen. Die drei Add-Ins, die zum Host selbst gehören, werden nach Teilen gefiltert. Was eine Erweiterung hinzufügt, ist ihre eigene Sache.

Eine Erweiterung kann von einem Add-In abhängen, das zu einem Teil gehört, den das Produkt weglässt. Der Profiler hängt zum Beispiel für seinen Befehl **Profile Selected Tests** vom Unit-Test-Add-In ab. Der Host lädt die Erweiterung dann ohne dieses Add-In und lässt die Verweise darauf weg. Das nennt man eine erlassene Abhängigkeit. Die Befehle, die den fehlenden Teil brauchen, müssen ausgeblendet werden.

## Nach einem Teil fragen {#asking-for-a-part}

Eine Erweiterung, die einen fehlenden Teil verwendet, erhält eine `ExtensibilityUnavailableException`, die den Teil nennt. Es passiert nie stillschweigend nichts. Um einen Befehl in einem Produkt auszublenden, dem ein Teil fehlt, verwenden Sie die Aktivierungseinschränkung:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Sie liest den Kontextwert `Shell.AbsentParts`, der die Teile auflistet, die ein Produkt weglässt. In der IDE ist jeder Teil vorhanden, sodass der Befehl wie zuvor erscheint. `ShellPart` ist eine eigene API von OpenDevelop ohne Gegenstück im Erweiterbarkeitsmodell von Visual Studio, daher ist sie experimentell und trägt die Diagnose `ODEXT003`.

## Warum sie so groß sind {#why-they-are-big}

Ein bisher erstelltes Produkt ist entpackt 180 bis 200 MB und gepackt etwa 50 MB groß. Etwa 24 MB davon entfallen auf die .NET-Laufzeit, die das Produkt mitbringt. OpenDevelop selbst ist 922 MB groß.

| App | Teile | Entpackt | Gepackt |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` und der Profiler | 180 MB | 48 MB |

Dies sind Builds für macOS mit Apple Silicon aus einem Debugbuild des Hosts. Der größte Teil der Ersparnis stammt von dem, was nie geladen wird: .NET lädt eine Assembly erst, wenn eine Methode, die sie verwendet, kompiliert wird, sodass ein Host ohne Projekte kein Roslyn, MSBuild oder NuGet braucht, solange kein Startpfad sie berührt. Innerhalb einer Assembly wird nichts entfernt. Der Host findet Typen anhand von Namen aus Manifesten und XAML, daher sind der IL-Linker und Native AOT nicht anwendbar.

## Was noch fehlt {#what-is-not-done}

- Windows und Linux. Das Packskript ist für sie geschrieben und wurde dort nicht ausgeführt.
- Ein SDK für Produkte: ein Projekttyp mit Buildprüfungen, F5, Packen und einem Konformitätstest. Heute wird ein Produkt mit einem Skript des OpenDevelop-Repositorys gepackt.
- Die Teile, die im Standard nur genannt werden.
- Kein Release erstellt ein Produkt, und das Schema ist nicht eingefroren. Das wird es, nachdem ein zweites, anderes Produkt darauf aufgebaut wurde.

## Siehe auch {#see-also}

- [So funktionieren Erweiterungen](concepts.md)
- [Eigenständige Werkzeuge](../tools/README.md): was die drei Produkte tun.
- Die Entwurfsnotiz [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) im OpenDevelop-Repository, die der maßgebliche Text ist.
