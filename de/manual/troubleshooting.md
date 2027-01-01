# Problembehandlung

Suchen Sie das Symptom und folgen Sie dann dem Link. Jeder Eintrag beschreibt etwas, das in OpenDevelop in seiner heutigen Form vorkommt.

## Das Erstellen beginnt nicht oder schlägt sofort fehl {#the-build-does-not-start-or-it-fails-at-once}

- **Die Projektmappe ist im eingeschränkten Modus.** Eine Projektmappe, der OpenDevelop nicht vertraut, kann gelesen und bearbeitet, aber nicht erstellt, ausgeführt,
  debuggt oder getestet werden. Wählen Sie **Extras > Arbeitsbereichsvertrauen**, um ihrem Ordner zu vertrauen. Siehe [Ihr erstes Projekt](first-project.md#open-a-project-you-already-have).
- **Das Projekt braucht ein neueres .NET.** Zum Erstellen wird das SDK verwendet, das unter **Extras > Optionen > Allgemein > .NET SDK** ausgewählt ist. Wenn das Projekt
  eine .NET-Version als Ziel hat, die dieses SDK nicht unterstützt, wählen Sie ein anderes SDK, oder wählen Sie **Benutzerdefinierten Pfad hinzufügen** für eines in einem
  Ordner. Siehe [OpenDevelop installieren](installation.md#choose-the-net-sdk) und [Erstellen](building.md).
- **Die Projektdatei ist veraltet.** OpenDevelop unterstützt nur Projekte im SDK-Stil. Siehe
  [ein altes Projekt erkennen und konvertieren](projects.md#sdk-style).

## Der Build bricht mit MSB3086 und al.exe ab {#al-exe}

Unter Windows kann mit dem [MSBuild von Visual Studio](installation.md#build-tools) ein Projekt mit Ressourcen in einer zweiten Sprache, etwa `Strings.de.resx`, mit `MSB3086: Task could not find al.exe` abbrechen. Das Werkzeug `al.exe` gehört zu den .NET Framework SDK-Tools. Dasselbe passiert mit MSBuild außerhalb von OpenDevelop. Tun Sie eines der folgenden Dinge:

- Installieren Sie die .NET Framework SDK-Tools mit dem Visual Studio Installer.
- Fügen Sie Folgendes in die Projektdatei ein. Das .NET SDK schreibt diese Dateien dann selbst, ohne `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## Das erste Erstellen dauert lange {#the-first-build-takes-a-long-time}

Beim ersten Erstellen eines Projekts werden seine NuGet-Pakete heruntergeladen, was einige Minuten dauern kann. Ein Projekt, das OpenAvalon verwendet,
lädt auch dieses herunter. Danach geht das Erstellen schnell. Siehe [Erstellen](building.md#packages).

## Der Editor markiert Fehler, die es beim Erstellen nicht gibt {#the-editor-marks-errors-that-the-build-does-not-have}

Vor dem ersten Erstellen kann der Editor Typen und andere Namen markieren, die er noch nicht findet. Das Erstellen
lädt die Pakete herunter und erzeugt den fehlenden Code, und dann verschwinden die Markierungen. Erstellen Sie die Projektmappe. Siehe
[Ihr erstes OpenAvalon-Programm](../ui-framework/first-program.md).

## Die Entwurfsansicht ist leer oder meldet, dass sie nicht zeichnen kann {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Ein Programm, das noch nie erstellt wurde, hat nichts anzuzeigen.** Erstellen Sie zuerst die Projektmappe. Siehe [Visuelle Designer](designers.md).
- **Unter macOS und Linux kann ein Programm, das Microsoft WPF verwendet, nicht gezeichnet werden.** Die Entwurfsansicht weist darauf hin. Stellen Sie das Projekt auf
  OpenAvalon um. Siehe [Ein WPF- oder Windows Forms-Programm migrieren](../ui-framework/migrating.md).
- **Das Projekt verwendet ein neueres OpenAvalon als die IDE.** Die Entwurfsansicht bittet Sie dann, OpenDevelop zu aktualisieren. Das Programm lässt sich weiterhin erstellen und ausführen.
  Siehe [Updates](installation.md#updates).
- **Ein Windows-Formular zeigt Kästen anstelle seiner Steuerelemente.** Auf einem langsamen Computer kann das erste Formular, das Sie nach dem Start der
  IDE öffnen, in einem Projekt mit OpenAvalon ein Drahtgitter bleiben. Der Designer zeichnet das Formular von selbst, sobald sein Bild fertig ist. Ihr Code ist nicht betroffen.

## Ein Meldungsfenster bleibt unter Linux auf dem Bildschirm {#message-box-stays}

Mit X11 kann ein Meldungsfenster über einem Dialog nach der Auswahl von **OK** sichtbar bleiben, bis sich das nächste Fenster öffnet. Es hat keine Funktion mehr, und nichts geht verloren. Das ist eine bekannte Einschränkung von OpenDevelop 6.0.1.

## Fenster flackern oder bleiben unter Linux mit Wayland schwarz {#wayland}

Ab 6.0.1 werden Fenster unter Wayland auf eine neue Weise angezeigt, getestet nur unter GNOME mit den Mesa-Treibern. Wenn Fenster flackern, schwarz bleiben oder nicht mehr aktualisiert werden, starten Sie OpenDevelop so und [teilen Sie uns](https://github.com/lextudio/OpenDevelop/issues) Ihren Treiber und Desktop mit:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Unter Wayland holt die Schaltfläche **Live-Struktur der visuellen Elemente** des Hot-Reload-Badges OpenDevelop nicht in den Vordergrund. Wechseln Sie selbst zu seinem Fenster.

## Ein Menü oder eine Taste verhält sich unter GNOME seltsam {#gnome}

- Ein geöffnetes Menü bleibt nach einem Klick auf den Desktop offen. Drücken Sie Esc, um es zu schließen.
- GNOME verwendet Strg+Alt+F10 selbst. Wählen Sie für **Ausführung bis Cursor erzwingen** eine andere Taste unter **Extras > Optionen > Allgemein > Tastatur**.

## Der Bereich „Unit-Tests“ zeigt keine Tests oder kann sie nicht ausführen {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Der Bereich führt Tests nur über Microsoft.Testing.Platform aus. Ein Projekt aus der xUnit-, MSTest- oder NUnit-Vorlage von .NET 10
verwendet das ältere VSTest. Siehe [Microsoft.Testing.Platform verwenden](unit-testing.md#microsoft-testing-platform).

## Ein Haltepunkt wird nie erreicht {#a-breakpoint-is-never-hit}

Erstellen Sie die Debugkonfiguration, und erstellen Sie erneut, wenn sich der Code seit dem letzten Erstellen geändert hat. Siehe
[Debuggen](debugging.md#if-a-breakpoint-is-not-hit).

## Keine Vorschläge oder keine Farben in einer Datei {#no-suggestions-or-no-colors-in-a-file}

Die Sprache einer Datei wird an ihrer Erweiterung erkannt. Prüfen Sie diese zuerst. Eine Projektmappe im eingeschränkten Modus hat nur einfache
Farben. Siehe [Schriftarten, Farben und Designs](appearance.md) und [HTML-IntelliSense](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Weiterhin ein Problem {#still-stuck}

Eröffnen Sie ein Issue auf [GitHub](https://github.com/lextudio/OpenDevelop/issues). Nennen Sie Ihre Version, zu finden unter **Hilfe > Info**,
Ihr Betriebssystem und was Sie getan haben. Auch Fragen und Ideen sind dort willkommen.
