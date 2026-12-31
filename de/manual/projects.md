# Projekte und Projektmappen

Eine **Projektmappe** fasst zusammengehörende Projekte zusammen, und ein **Projekt** erzeugt ein Programm oder eine Bibliothek. Der Bereich **Projekte**
zeigt beides als Baum: die Projektmappe, ihre Projekte und die Dateien und Abhängigkeiten jedes Projekts. Ist der Bereich nicht
sichtbar, öffnen Sie ihn über das Menü **Ansicht**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein vorhandenes Projekt öffnen](walkthroughs/open-existing-project.md), [Mit mehreren Projekten arbeiten](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Eine Projektmappe öffnen {#open-a-solution}

Wählen Sie **Datei > Öffnen > Projekt/Projektmappe** (Strg+Umschalt+O) und dann eine Projektmappendatei (`.sln` oder `.slnx`) oder eine Projektdatei aus.
Eine Projektdatei wird in einer eigenen Projektmappe geöffnet. Wie Sie eine neue anlegen, steht unter [Ihr erstes Projekt](first-project.md).

### Wenn OpenDevelop bereits geöffnet ist {#choose-a-window}

Ab 6.0.1: Wenn Sie OpenDevelop erneut mit zu öffnenden Dateien starten, zum Beispiel über einen Dateimanager oder die Befehlszeile, erscheint die Frage **In welchem Fenster soll** … geöffnet werden? Wählen Sie eines der offenen Fenster oder **Neues Fenster** und klicken Sie auf **OK**. **Abbrechen** öffnet nichts. Eine Projektmappe, ein Projekt oder ein Ordner wird immer in einem eigenen Fenster geöffnet.

## Projekte müssen im SDK-Stil sein {#sdk-style}

OpenDevelop unterstützt nur Projekte im SDK-Stil. Die Datei eines solchen Projekts nennt ein SDK, meist in der ersten Zeile:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Eine alte Projektdatei hat eine `ToolsVersion`, importiert Dateien wie `Microsoft.CSharp.targets` selbst und listet jede Quelldatei auf. Oft liegt eine
`packages.config` daneben. Ein solches Projekt wird nicht unterstützt, auch wenn manches daran zu funktionieren scheint. Konvertieren Sie es zuerst:

- **Mit einem Werkzeug:** Bitten Sie in Visual Studio unter Windows den Modernisierungs-Agenten von GitHub Copilot, Ihre Projekte in den SDK-Stil zu konvertieren. Er stellt auch
  `packages.config` auf Paketverweise um. Siehe [SDK-style conversion](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) in der Dokumentation von Microsoft (englisch). Der ältere .NET Upgrade
  Assistant ist veraltet.
- **Von Hand:** Legen Sie ein neues Projekt desselben Typs an und fügen Sie ihm Ihre Quelldateien, Pakete und Verweise hinzu. Microsoft beschreibt
  [die Projektdatei (englisch)](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Ich habe das Werkzeug nicht ausprobiert.

C++-Projekte (`.vcxproj`) sind die Ausnahme. Sie brauchen ein Add-In und funktionieren nur unter Windows: siehe [C++-Projekte](cpp-projects.md).

## Einen Ordner öffnen {#open-a-folder}

**Datei > Öffnen > Ordner öffnen** öffnet einen Ordner, der keine Projektmappe braucht. Der Bereich **Projekte** zeigt dann eine **Ordneransicht** seiner Dateien, ohne `node_modules`, und nennt sie im Titel. Die Schaltfläche **Zwischen Projektmappen und verfügbaren Ansichten wechseln** des Bereichs wechselt zwischen dem Ordner und den darin gefundenen Projektmappen.

Die Ordneransicht folgt Dateien und Ordnern, die andere Programme anlegen, umbenennen oder löschen, Sie brauchen also kein
**Aktualisieren**. Ich habe das unter macOS mit Apple Silicon geprüft, nicht unter Windows oder
Linux.

## Dateibasierte C#-Apps {#file-based-apps}

Eine einzelne `.cs`-Datei mit `#:`-Direktiven, die `dotnet run` ohne Projekt ausführt, funktioniert in der IDE. Öffnen Sie
ihren Ordner, dann die Datei: Der Editor analysiert sie als ein solches Programm. **Erstellen > Dateibasierte App erstellen** erstellt sie, und
**Erstellen > Dateibasierte App in Projekt konvertieren** schreibt ein Projekt in einen Ordner neben der Datei und behält die Datei.

Die Datei braucht keine Direktive: Eine `.cs`-Datei mit Anweisungen der obersten Ebene oder einer statischen Methode `Main` funktioniert auch, sofern ihr Ordner und die
Ordner darüber kein C#-Projekt (`.csproj` oder `.shproj`) enthalten. Sonst gehört die Datei zu diesem Projekt.

| Aufgabe | Befehl |
|---|---|
| Die Datei mit Haltepunkten debuggen | F5 oder **Dateibasierte App debuggen** im Kontextmenü des Editors |
| Sie im Bereich **Terminal** ausführen | Strg+F5 (unter macOS Alt+F5) oder **Dateibasierte App ausführen** im Kontextmenü des Editors |

Die beiden Befehle des Kontextmenüs funktionieren auch ohne geöffneten Ordner oder bei geöffneter Projektmappe. Ist eine Projektmappe geöffnet, startet F5 die Projektmappe.

In einem geöffneten Ordner starten F5 und Strg+F5 die Datei im aktiven Editor. Kann diese Datei nicht allein ausgeführt werden, suchen sie ein anderes Programm im Ordner,
etwa die einzige `.cs`-Datei dieser Art auf seiner obersten Ebene. Gibt es mehrere, bittet OpenDevelop Sie, die auszuführende zu öffnen.

Um dem Programm Argumente oder Umgebungsvariablen mitzugeben, wählen Sie **Debuggen > Starteinstellungen der dateibasierten App**. Damit wird eine Datei neben dem Programm geöffnet, etwa
`hello.run.json` für `hello.cs`. Legen Sie dort `commandLineArgs` fest. F5 und Strg+F5 verwenden sie.

Ich habe das mit einem kleinen Programm in einer Testversion von 6.0.0 unter macOS mit Apple Silicon ausprobiert: Haltepunkt, Variablen und Ausgabe funktionierten. Die Argumente habe ich über die Automatisierung der IDE ausprobiert. Windows und Linux habe ich nicht ausprobiert.

## Node-Projekte {#node-projects}

OpenDevelop kennt auch Node-Projekte (`.nodeproj`). In einem Ordner mit einer `package.json` bietet **Zwischen Projektmappen und verfügbaren Ansichten wechseln** an, eines anzulegen.

Ein neues Projekt wird unter macOS geladen. Windows und Linux habe ich nicht geprüft.

## Ein Projekt erweitern {#add-to-a-project}

Das Menü **Projekt** und das Kontextmenü des Bereichs **Projekte** haben beide die Befehle unter **Hinzufügen**:

| Aufgabe | Befehl |
|---|---|
| Ein Projekt in der Projektmappe anlegen | **Hinzufügen > Neues Projekt** |
| Eine Datei aus einer Vorlage anlegen, etwa eine Klasse | **Hinzufügen > Neues Element** |
| Eine leere Datei oder einen leeren Ordner anlegen | **Hinzufügen > Neue Datei**, **Hinzufügen > Neuer Ordner** |
| Eine vorhandene Datei oder einen vorhandenen Ordner verwenden | **Hinzufügen > Vorhandene Datei hinzufügen**, **Hinzufügen > Vorhandenen Ordner hinzufügen** |

Einige Befehle erscheinen nur dort, wo sie sinnvoll sind. **Hinzufügen > Neues Projekt** zum Beispiel wird bei einer Projektmappe angeboten.

Ab 6.0.1 enthält **Hinzufügen > Neues Element** Vorlagen für **WPF-Fenster**, **WPF-Benutzersteuerelement**, **WPF-Seite** und **WPF-Ressourcenwörterbuch** sowie für **Windows Form** und **Windows Forms-Benutzersteuerelement**, jeweils in C# und Visual Basic. Sie stehen am Anfang der Liste und erscheinen nur in einem Projekt, das WPF oder Windows Forms verwendet (`UseWPF` oder `UseWindowsForms`). Eine neue C#-Datei erhält den Stammnamespace des Projekts, gefolgt von den Namen ihrer Ordner.

Ein neuer Ordner erscheint sofort im Bereich, und Sie geben seinen Namen in der Zeile ein, wie beim [Umbenennen](#rename).

### Dateien ablegen, kopieren und verschieben {#drop-and-paste}

Sie können Dateien mit der Maus oder der Zwischenablage in ein Projekt bringen:

- **Aus dem Explorer oder Finder:** Legen Sie Dateien oder Ordner auf einem Projekt, einem Ordner oder einer Datei im Bereich **Projekte** ab, oder kopieren Sie sie dort und fügen Sie sie im Bereich ein. OpenDevelop kopiert sie in das Projekt.
- **Innerhalb des Bereichs:** Ziehen Sie eine Datei in einen anderen Ordner, um sie zu verschieben. Halten Sie Strg gedrückt, um sie zu kopieren. Eine Datei, die Sie in ein anderes Projekt ziehen, wird kopiert.
- **Mit der Tastatur:** Strg+X, Strg+C und Strg+V funktionieren im Bereich.

Wenn Sie eine Datei auf einer anderen Datei des Projekts ablegen, fragt OpenDevelop, wohin sie soll. **Unter diese Datei** ordnet sie dieser Datei unter, wie `Form1.Designer.cs` zu `Form1.cs` gehört. **In deren Ordner** legt sie neben die Datei.

Eine Datei mit demselben Namen wird nur nach einer Rückfrage ersetzt. Wenn Sie ein Formular oder ein Fenster verschieben, umbenennen, kopieren, ausschließen, einschließen oder löschen, gehen seine Designer- und Ressourcendateien mit.

Der Bereich zeigt auch jede Datei eines Projekts, etwa Razor-Seiten, Stylesheets und Bilder.

Dieser Abschnitt stammt aus dem Quellcode und den Versionshinweisen. Ich habe es nicht ausprobiert.

Der Bereich folgt Dateien, die ein anderes Programm in einem Projektordner anlegt oder löscht. Sie können auch im Bereich mit der rechten Maustaste klicken und **Aktualisieren** wählen, um den Baum neu vom Datenträger zu laden.

### Festlegen, wie eine Datei erstellt wird {#file-properties}

Wählen Sie eine Datei im Bereich **Projekte** aus. Der Bereich **Eigenschaften** hat diese Einstellungen der Datei:

- **Erstellungsaktion** sagt, was beim Erstellen mit der Datei geschieht, etwa `Compile`, `Content`, `Resource` oder `None`. Die Liste enthält die Aktionen des Projekts.
- **Ins Ausgabeverzeichnis kopieren** sagt, ob die Datei neben das Programm kopiert wird.
- **Benutzerdefiniertes Tool** und **Namespace des benutzerdefinierten Tools** nennen das Tool, das aus der Datei Code erzeugt, wie bei [Textvorlagen](text-templates.md).

Eine Änderung wird sofort in die Projektdatei geschrieben. Das gilt nicht für C++-Projekte. Ich habe es noch nicht ausprobiert.

## Die Typen und Member einer Datei sehen {#types-in-a-file}

Sie können eine C#-Datei eines Projekts im Bereich **Projekte** aufklappen. Darunter stehen ihre Typen, und unter einem Typ seine Member.

- Doppelklicken Sie auf einen Typ oder ein Member, um die Datei in dieser Zeile zu öffnen. Ein einfacher Klick wählt nur aus.
- Doppelklicken Sie auf die Datei selbst, um sie wie bisher zu öffnen.
- Auch die Eingabetaste öffnet die ausgewählte Datei. Diese Taste habe ich noch nicht ausprobiert.

Die Liste folgt dem Editor: Wenn Sie den Code ändern, ist sie einen Moment nach dem Ende der Eingabe auf dem neuesten Stand. Sie müssen die Datei nicht speichern.

Code, den `#if` in der aktuellen Konfiguration des Projekts weglässt, steht nicht in der Liste. Eine Datei, die nur Anweisungen der obersten Ebene enthält, hat keine Typen anzuzeigen. Zusammengehörende Dateien wie `Form1.Designer.cs`
bleiben unter ihrer Hauptdatei, über den Typen.

Ich habe das mit Klassen, Records, Enumerationen und Schnittstellen in einer Testversion von 6.0.0 unter macOS mit Apple Silicon über die Automatisierung der IDE ausprobiert. Die Entwickler von OpenDevelop
haben es unter Windows ausprobiert. Für eine kompilierte Assembly siehe [Einen Typ oder ein Member finden](assemblies.md#find-a-type).

## Dateien löschen {#delete}

Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf eine Datei oder einen Ordner und wählen Sie **Löschen**. Beim ersten Mal fragt OpenDevelop auch,
wohin gelöschte Dateien kommen: **In den Papierkorb** oder **Endgültig löschen**. **Abbrechen** löscht nichts, und die Frage kommt beim nächsten Mal wieder. Unter macOS und Linux ist der Papierkorb der des Systems.

OpenDevelop merkt sich Ihre Antwort. Ändern können Sie sie mit **Papierkorb zum Löschen von Dateien verwenden** unter **Extras > Optionen > Allgemein > Laden/Speichern**.
Wenn der Papierkorb eine Datei nicht annimmt, bleibt die Datei, wo sie ist.

In der Ordneransicht funktionieren **Umbenennen** und **Löschen** für Dateien. Im Menü eines Ordners
gibt es sie nicht.

Die Taste Entf tut dasselbe für die Auswahl, auch für mehrere Dateien auf einmal. Auf einem Mac ist das die Löschtaste (Rückschritt). Ein Ordner bleibt
im Bereich, wenn seine letzte Datei gelöscht wird.

**Alle Dateien anzeigen** in der Symbolleiste des Bereichs zeigt auch die Dateien, die nicht zum Projekt gehören. Um eine hinzuzufügen, klicken Sie mit der rechten Maustaste darauf und wählen **In Projekt einschließen**.
Ich habe die Schaltfläche und den Befehl der Taste Entf mit der letzten Datei eines Ordners in einer Testversion von 6.0.0 unter macOS über die Automatisierung der IDE ausprobiert. Nicht ausprobiert habe ich
die Taste selbst, mehrere Dateien und **In Projekt einschließen**.

**Löschen** im Menü habe ich unter macOS mit Apple Silicon ausprobiert, nicht unter Windows oder Linux.

## Eine fehlende Datei entfernen {#missing-files}

Ein Projekt kann eine Datei nennen, die nicht mehr auf dem Datenträger liegt. Um sie aus dem Projekt zu nehmen, klicken Sie im Bereich **Projekte** mit der rechten Maustaste darauf und wählen **Entfernen** oder
**Aus Projekt entfernen**. **Entfernen** habe ich unter macOS ausprobiert.

## Verweise und Pakete {#references-and-packages}

**Projekt > Verweis hinzufügen** fügt dem ausgewählten Projekt ein anderes Projekt oder eine Assembly hinzu. **Projekt > Pakete verwalten**
installiert NuGet-Pakete; siehe [Erstellen](building.md#packages).

## Das Startprojekt {#the-startup-project}

Ausführen und Debuggen starten das **Startprojekt**. Klicken Sie mit der rechten Maustaste auf ein Projekt und wählen Sie **Als Startprojekt festlegen**, um es zu ändern. Hat
eine Projektmappe mehr als ein Programm, klicken Sie mit der rechten Maustaste auf die Projektmappe und wählen **Startprojekte konfigurieren**.

F5 (debuggen) und Strg+F5 (ohne Debugger ausführen) starten immer das Startprojekt, unabhängig davon, was im Bereich **Projekte** ausgewählt ist.

Unter Windows hält Strg+F5 das Fenster eines Konsolenprogramms offen, bis Sie eine Taste drücken. Ich habe das nicht ausprobiert. Unter macOS und Linux läuft das Programm im Bereich **Terminal**, außer Sie schalten **Konsolenprogramme im Terminalfenster ausführen, das ihre Eingabe entgegennimmt** unter **Extras > Optionen > Debugger** aus.

F5 debuggt jedes Projekt, das auf **Starten** eingestellt ist, nicht nur das erste. **Beenden** beendet alle, und
**Neu starten** erstellt und startet sie alle erneut. Siehe [Mehrere Programme debuggen](debugging.md#debug-several-programs). Je Lauf werden nur eine Webseite
und eine Android-App debuggt; die anderen Seiten werden in Ihrem normalen Browser geöffnet, und eine weitere Android-App läuft
ohne Debugger. Die Ausgabe „Debuggen“ nennt die Seite, die nicht debuggt wird.

F5 und **Beenden** habe ich mit zwei Konsolenprojekten unter macOS mit Apple Silicon ausprobiert, und F5 und Strg+F5 mit ausgewählter Datei oder Projektmappe unter Windows, jeweils mit Testversionen von 6.0.0. Nicht ausprobiert habe ich **Neu starten**, Webseiten und
Android-Apps.

Die Befehle **Projekt starten** und **Projekt ohne Debugger starten** im selben Menü starten ein einzelnes Projekt, unabhängig davon, welches das Startprojekt
ist.

## Dockerfile und Containerfile {#dockerfile-and-containerfile}

Eine Datei namens `Dockerfile` oder `Containerfile` gehört zu den Dateien eines Projekts. Andere Dateien ohne
Erweiterung, etwa `README` und `Makefile`, gehören nicht dazu.

Ein `Dockerfile`, das ich außerhalb der IDE in den Ordner eines Konsolenprojekts geschrieben habe, erschien von selbst.

## Freigegebene Projekte {#shared-projects}

Ein freigegebenes Projekt (`.shproj`) enthält Quelldateien, die andere Projekte als ihre eigenen kompilieren. Es hat keine eigene Ausgabe.
OpenDevelop lädt es: Es erscheint mit seinen Dateien im Bereich **Projekte**, und ein Projekt, das seine
`.projitems`-Datei importiert, erstellt sie mit. Ich habe das mit einem Konsolenprojekt unter macOS ausprobiert; die Dateien waren von Hand geschrieben, nicht in
der IDE angelegt.

## Die Projektdatei bearbeiten {#edit-the-project-file}

Klicken Sie mit der rechten Maustaste auf ein Projekt und wählen Sie **Projektdatei bearbeiten**, um seine `.csproj` im Editor zu ändern. **Projekt > Projektoptionen**
zeigt die Einstellungen des Projekts in einem Fenster; siehe [Optionen eines Projekts](building.md#project-options). Wählen Sie **Eigenschaften**, um die Eigenschaften des ausgewählten Elements zu sehen.

Wenn Sie eine Datei ändern, die ein Projekt importiert, etwa `Directory.Build.props`, `Directory.Build.targets` oder `Directory.Packages.props`, wirkt die Änderung ab 6.0.1 ohne Neustart. Das gilt auch für eine neue Datei mit diesen Namen und für eine Änderung durch Git oder einen anderen Editor. OpenDevelop prüft diese Dateien, wenn Sie zu seinem Fenster zurückkehren, wenn Sie eine davon speichern und nach einem Git-Befehl in der IDE. Für Änderungen von außen muss **Überwache Dateien auf externe Änderungen** unter **Extras > Optionen > Allgemein > Laden/Speichern** eingeschaltet sein, wie es standardmäßig der Fall ist.

## Die Dateien auf dem Datenträger finden {#find-the-files-on-disk}

Klicken Sie für diese Befehle mit der rechten Maustaste auf ein Projekt oder eine Datei:

- **Ordner im Explorer öffnen** zeigt den Ordner in Ihrem Dateimanager. Ab 6.0.1 heißt der Befehl unter macOS **Ordner im Finder öffnen** und unter Linux **Ordner im Dateimanager öffnen**.
- **Ausgabeordner öffnen** zeigt, wohin das Programm beim Erstellen geschrieben wird.
- **Im Terminal öffnen** startet ein Terminal in diesem Ordner.

Die ersten beiden Befehle verwenden den Dateimanager Ihres Systems.
Unter macOS und Linux habe ich sie nicht ausprobiert.

## Umbenennen {#rename}

Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf eine Datei, einen Ordner, ein Projekt oder einen Projektmappenordner und wählen Sie **Umbenennen**. F2 tut dasselbe für das
ausgewählte Element, und auch die Projektmappe können Sie umbenennen. Ihre Einstellungsdatei bekommt dann ebenfalls den neuen Namen.

Sie geben den neuen Namen in der Zeile des Baums ein:

- Der bisherige Name ist ausgewählt, bei einer Datei nur der Teil vor dem ersten Punkt.
- Die Eingabetaste übernimmt den neuen Namen, ebenso ein Klick an eine andere Stelle. Esc behält den alten.
- Ein unmöglicher Name wird während der Eingabe markiert, mit dem Grund darunter. Die Eingabetaste tut dann nichts. Wenn Sie die Zeile verlassen, bleibt der alte Name, und die Statusleiste sagt, warum.

Die Eingabe dort habe ich noch nicht ausprobiert.

Eine im Editor geöffnete Datei bleibt unter ihrem neuen Namen geöffnet, mit den noch nicht gespeicherten Änderungen. Ein neuer Name, den schon eine andere Datei hat, ändert nichts.

Nur die Datei bekommt den neuen Namen. Wie Sie eine Klasse in allen Dateien umbenennen, die sie verwenden, steht unter [Code bearbeiten](editor.md#rename).

Mit Testversionen von 6.0.0 habe ich unter macOS mit Apple Silicon eine Projektmappe, eine Datei, eine geöffnete Datei mit nicht gespeicherten Änderungen und einen Ordner über die Automatisierung der IDE umbenannt. Linux habe ich nicht ausprobiert.
