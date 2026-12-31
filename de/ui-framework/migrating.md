# Ein WPF- oder Windows Forms-Programm migrieren

Für viele Programme besteht die Migration zu [OpenAvalon](openavalon.md) aus einer Zeile in der Projektdatei. Diese Seite führt sie in OpenDevelop mit zwei kleinen Beispielen durch. Die Bilder stammen von macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein WPF- oder Windows Forms-Programm auf jedem System ausführen](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Bevor Sie beginnen {#before-you-start}

- Verwenden Sie OpenDevelop 6.0.0 oder neuer.
- Committen Sie Ihre Arbeit, damit Sie zurückkehren können.
- Die Projektdatei muss im SDK-Stil sein: Ihre erste Zeile nennt ein `Sdk`. [Konvertieren Sie zuerst ein altes Projekt](../manual/projects.md#sdk-style) unter Windows.
- Das Projekt muss .NET 10 oder .NET 11 als Ziel haben. Hat es .NET Framework oder ein älteres .NET als Ziel, aktualisieren Sie es zuerst unter Windows und prüfen Sie, ob es noch funktioniert.
- Suchen Sie nach den Teilen in [Was mehr Arbeit braucht](#what-needs-more-work).

## WPF {#wpf}

Das Beispiel ist [TipCalculator](../../ui-framework/samples/TipCalculator), ein Fenster mit einem Textfeld, einem Schieberegler und Datenbindung.

### 1. Das Projekt öffnen {#1-open-the-project}

Wählen Sie **Datei > Öffnen > Projekt/Projektmappe** und wählen Sie `TipCalculator.csproj`. Unter macOS und Linux sagt die Entwurfsansicht von `MainWindow.xaml`, dass sie ein Projekt für Microsofts WPF nicht anzeigen kann:

![Die Entwurfsansicht sagt, dass das Projekt Microsoft WPF verwendet, das nur unter Windows läuft](../../ui-framework/images/wpf-before.png)

**Erstellen > Projektmappe erstellen** schlägt dort ebenfalls fehl. Der Bereich **Fehlerliste** sagt, dass ein Projekt mit Zielplattform Windows auf diesem Betriebssystem nicht erstellt werden kann. Unter Windows funktioniert beides.

### 2. Das SDK ändern {#2-change-the-sdk}

Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf das Projekt und wählen Sie **Projektdatei bearbeiten**. Ändern Sie die erste Zeile und nichts anderes:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Speichern Sie die Datei. OpenDevelop lädt das Projekt neu.

![Die Projektdatei mit der neuen ersten Zeile und darunter die Fehler des letzten Builds](../../ui-framework/images/wpf-project-file.png)

Das Zielframework bleibt `net10.0-windows`, und `UseWPF` bleibt ebenfalls. Das Programm läuft trotzdem auf jedem System.

### 3. Erstellen und das Fenster ansehen {#3-build-and-look-at-the-window}

Wählen Sie **Erstellen > Projektmappe erstellen**. Der erste Build lädt OpenAvalon herunter. Die Entwurfsansicht von `MainWindow.xaml` zeigt dann das Fenster, und die Zeile darunter nennt OpenAvalon:

![Die Entwurfsansicht zeigt das Fenster des Trinkgeldrechners](../../ui-framework/images/wpf-after.png)

### 4. Ausführen {#4-run-it}

Wählen Sie **Debuggen > Ohne Debugger ausführen**. Die XAML- und C#-Dateien sind noch dieselben wie zuvor.

## Windows Forms {#windows-forms}

Das Beispiel ist [Notes](../../ui-framework/samples/Notes), ein Formular mit einem Textfeld, einer Schaltfläche und einer Liste. Die Schritte sind dieselben, und es ist dieselbe Zeile:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` und das Zielframework bleiben unverändert.

Nach dem Build zeigt die Entwurfsansicht das Formular:

![Die Entwurfsansicht zeigt das Formular des Notizenprogramms](../../ui-framework/images/winforms-after.png)

## Projektmappen mit mehreren Projekten {#solutions-with-several-projects}

Schreiben Sie die Version einmal, in eine Datei `global.json` im Ordner der Projektmappe:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Die Projekte verwenden dann `Sdk="OpenAvalon.Sdk"` ohne Version. Haben Sie bereits eine `global.json`, fügen Sie ihr den Teil `msbuild-sdks` hinzu. Ändern Sie jedes Projekt, das WPF oder Windows Forms verwendet. Projekte, die keines von beiden verwenden, bleiben unverändert.

## Wenn der Editor weiterhin Fehler anzeigt {#if-the-editor-still-shows-errors}

Erstellen Sie die Projektmappe. Der Editor kann die Typen des neuen SDK und andere Namen als Fehler markieren, bis ein Build die Pakete heruntergeladen und den fehlenden Code erzeugt hat.

## Was mehr Arbeit braucht {#what-needs-more-work}

Ein Programm, das sich erstellen lässt, ist noch nicht fertig. Diese Teile hängen von Windows ab, sehen Sie sie sich also einzeln an:

| Ihr Programm verwendet | Was zu erwarten ist |
|---|---|
| Windows-Funktionen über `DllImport`, Fensterhandles (`HWND`) oder COM | Sie gibt es unter macOS und Linux nicht. Ersetzen Sie sie, oder rufen Sie sie nur unter Windows auf. |
| `D3DImage`, Direct3D oder native Steuerelemente in einem Fenster | Nicht portabel. Planen Sie einen Ersatz ein. |
| Drucken in einem WPF-Programm | Verwendet unter macOS und Linux CUPS. Testen Sie es mit Ihren eigenen Dokumenten. |
| Drucken in einem Windows Forms-Programm | Funktioniert nur unter Windows. Ab 12.0.0-preview.225 öffnet sich auch die Druckvorschau unter macOS und Linux, aber ihre Schaltfläche **Print** schlägt dort fehl. |
| `NotifyIcon`, ein Symbol im Infobereich | Das Programm läuft unter macOS und Linux, aber dort erscheint kein Symbol. Machen Sie es nicht zum einzigen Weg, ein Fenster zu öffnen oder zu schließen. |
| `RenderTargetBitmap`, zum Beispiel um ein Fenster als Bild zu speichern | Funktionierte in einem kleinen Programm unter macOS. Testen Sie es auf den anderen Systemen. |
| Screenreader und andere Hilfsmittel für Barrierefreiheit | Teilweise unter Windows und macOS, und unter Linux noch nichts. |
| Bibliotheken anderer Firmen | Viele funktionieren ohne Änderung. Testen Sie jede, vor allem wenn sie selbst Windows aufruft. |
| Dateipfade | Verwenden Sie `Path.Combine`. Dateinamen unterscheiden auf den meisten Linux-Systemen zwischen Groß- und Kleinschreibung. |

[Was OpenAvalon bietet](openavalon.md#what-openavalon-provides) nennt den Stand jedes Teils.

Testen Sie dann das Programm auf jedem System, das Sie unterstützen möchten.

Wenn etwas mit Microsofts Version funktioniert und hier nicht, [eröffnen Sie bitte ein Issue](README.md#getting-help) mit einem kleinen Programm, das es zeigt.

Ich habe beide Beispiele in einer Testversion von 6.0.0 unter macOS mit Apple Silicon über die Automatisierung der IDE ausprobiert: Mit .NET 11 wurden sie erstellt, im Designer geöffnet und gestartet. Mit .NET 10 wurden sie erstellt und gestartet. Das war mit 12.0.0-preview.220. Mit 12.0.0-preview.242 habe ich sie nur erstellt. Windows und Linux habe ich nicht ausprobiert.
