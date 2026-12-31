# Fenster, Bereiche und Layouts

Das IDE-Fenster besteht aus **Bereichen** um den Editor. Der Bereich „Projekte“, der Bereich „Eigenschaften“ und der Bereich „Ausgabe“ sind Bereiche. Ein **Layout** ist eine Anordnung davon.

Teile dieser Seite stammen aus dem Lesen des Quellcodes von OpenDevelop und wurden nicht in der IDE ausprobiert. Diese Teile sagen das.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [OpenDevelop kennenlernen](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Einen Bereich anzeigen und ausblenden {#show-and-hide-a-pad}

Das Menü **Ansicht** listet die Bereiche auf: Tools, Gliederung, Fehler, Aufgabenliste, Ausgabe, Eigenschaften (F4), Projekte, Paket-Manager-Konsole und WPF Designer Miniaturansicht. Der Eintrag **Tools** darunter enthält weitere: Suchergebnisse, Lesezeichen, Definitionsansicht, Unit-Tests und XPath Abfrage. Der Eintrag **Debuggen** enthält die Bereiche zum Debuggen: Haltepunkte, Aufrufliste, Konsole, Module, Lokale Variablen, Threads und Überwachen. **Terminal**, [C# Interactive und F# Interactive](interactive.md) stehen ebenfalls im Menü „Ansicht“.

Ein nicht geöffneter Bereich wird im Fenster nicht angezeigt. Wählen Sie seinen Eintrag im Menü „Ansicht“, um ihn anzuzeigen. Die Schaltfläche zum Schließen in der Titelleiste eines Bereichs blendet ihn wieder aus. Ein von Ihnen ausgeblendeter Bereich öffnet sich wieder an seiner eigenen Seite, etwa das Terminal unten. In einem neuen Fenster ist der Bereich „Gliederung“ auf der linken Seite ausgeblendet, und die Bereiche „Suchergebnisse“, „Lesezeichen“ und „Definitionsansicht“ sind unten ausgeblendet.

Dem Quellcode zufolge hat die Titelleiste eines Bereichs drei Schaltflächen:

- Der Pfeil öffnet ein Menü mit den Befehlen „Unverankert“, „In Fenster abtrennen“, „Andocken“, „Automatisch ausblenden“ und „Ausblenden“. Prüfen Sie die genauen Namen auf dem Bildschirm.
- Die Stecknadel schaltet das automatische Ausblenden ein und aus. Ein Bereich, der sich automatisch ausblendet, klappt an den Rand des Fensters ein.
- Das Kreuz schließt den Bereich.

Ziehen Sie einen Bereich an eine andere Seite des Fensters oder lassen Sie ihn schweben. Die Docking-Bibliothek unterstützt das, und nichts in OpenDevelop schaltet es ab; es wurde nicht ausprobiert. Es gibt keinen Befehl, der einen einzelnen Bereich zurücksetzt.

Unter macOS und Linux können Sie einen Bereich oder ein Dokument auch in ein schwebendes Fenster herausziehen, dieses Fenster an seiner einzigen Registerkarte verschieben und es wieder andocken, auch in ein anderes schwebendes Fenster. Unter Linux mit Wayland kann ein Programm nicht festlegen, wo seine Fenster erscheinen. Daher öffnet sich ein schwebender Bereich wieder an einer Stelle, die das System wählt; Größe, Andocken und automatisches Ausblenden bleiben erhalten.

Wenn Sie die letzte Registerkarte einer Gruppe oder eines Fensters schließen, wird das zuvor verwendete Dokument aktiv, sodass die Befehle des Menüs **Fenster** verfügbar bleiben.

## Layouts {#layouts}

Ein Layout ist die Anordnung der Bereiche, unter einem Namen gespeichert. Die Layouts stehen im Menü **Fenster** von OpenDevelop 6.0:

| Menüeintrag | Was er tut |
|---|---|
| **Fensterlayout speichern** | Speichert die aktuelle Anordnung unter einem Namen, den Sie eingeben. |
| **Fensterlayout anwenden** | Ein Untermenü. Es listet **Standard-Layout**, **Decompiler-Layout** und **Nur Dokumente** auf und dann die von Ihnen gespeicherten Layouts. |
| **Fensterlayouts verwalten** | Öffnet ein Fenster für Ihre gespeicherten Layouts. |
| **Fensterlayout zurücksetzen** | Kehrt zur Standardanordnung zurück. |

Ab 6.0.1 wählen Sie nach **Nur Dokumente** oder einem gespeicherten Layout das angehakte Layout erneut, um Ihre eigene Anordnung zurückzubekommen. Änderungen, die Sie dazwischen an den Bereichen vorgenommen haben, gehen verloren.

Die ältere Symbolleistenliste, die **Standard-Layout** anzeigte, und der Eintrag **&lt;Edit&gt;** mit seinem Fenster **Edit layouts** sind in dieser Version nicht vorhanden.

Diese Schritte wurden mit einer Testversion von 6.0.0 unter macOS über die Automatisierung der IDE ausprobiert, die tut, was die Menüeinträge ohne ihre Fenster tun. **Fensterlayout speichern**, **Fensterlayouts verwalten** oder das Untermenü **Fensterlayout anwenden** habe ich nicht mit der Maus geöffnet; die Namen im Untermenü stammen aus der Menüliste der Automatisierung:

- Mit geöffneten Bereichen „Projekte“, „Eigenschaften“ und „Aufgabenliste“ habe ich das Layout als `Mine` gespeichert. Dann habe ich jeden Bereich ausgeblendet. Das Fenster zeigte nur die Symbolleisten und den Editorbereich. Das Anwenden von `Mine` brachte die drei Bereiche an ihren Plätzen zurück.
- **Nur Dokumente** blendete jeden Bereich auf dieselbe Weise aus.
- Das Umbenennen und das Löschen eines Layouts funktionierten, und die gespeicherte Liste folgte. Das Anwenden eines nicht vorhandenen Namens meldete einen Fehlschlag und änderte nichts.
- **Fensterlayout zurücksetzen** setzte die Registerkarten „Projekte“, „Unit-Tests“ und „Tools“ wieder nach links, den Bereich „Eigenschaften“ nach rechts und behielt die Aufgabenliste unten, wie im Standard-Layout. Der geöffnete Bereich „Aufgabenliste“ blieb geöffnet.

Mehr aus derselben Version:

- Ein von mir gespeichertes Layout war noch aufgeführt, nachdem ich die IDE geschlossen und mit demselben Einstellungsordner erneut gestartet hatte, und das Anwenden meldete Erfolg.
- Das Umschalten auf das **Decompiler-Layout** legte die Registerkarten „Projekte“, „Toolbox“ und „Unit-Tests“ nach links, den Suchbereich über den Editor, die Registerkarten „Eigenschaften“ und „Chat“ nach rechts und die Bereiche „Analysieren“, „Fehlerliste“, „Ausgabe“ und „Aufgabenliste“ nach unten.
- Ich habe ein kleines Konsolenprogramm bis zu einem Haltepunkt debuggt. Während der Sitzung hieß das aktive Layout Debug, und nachdem ich die Sitzung beendet hatte, war es wieder Default.

Was ich nicht ausprobiert habe: **Fensterlayout speichern** und **Fensterlayouts verwalten** mit der Maus zu öffnen. Als ich diese Befehle aus der Automatisierung der IDE ausführte, erschien kein Fenster, ich konnte also nicht sehen, wie sie aussehen. Die Menüs selbst sind Popupfenster, die mein Testwerkzeug nicht anklicken kann.

## Vollbild {#full-screen}

**Ansicht > Ganzer Bildschirm** lässt das Fenster den gesamten Hauptbildschirm ohne Rahmen bedecken. Wählen Sie den Befehl erneut, um den Modus zu verlassen. Er hat keine Tastenkombination. Dies stammt aus dem Quellcode; wie es unter macOS aussieht, wurde nicht geprüft.

## Wo Layouts gespeichert werden {#where-layouts-are-stored}

Die gespeicherten Layouts sind Dateien im Ordner `layouts/saved` des Einstellungsordners. Eine Datei, `Index.xml`, listet sie auf, und jedes Layout ist eine Datei mit einem erzeugten Namen, etwa `27bb7569974c484eadfeae97ace0019a.xml`. Die eingebaute Anordnung ist `layouts/Default.xml`.

| System | Einstellungsordner |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Ich habe mir die Dateien nur im Einstellungsordner eines Testlaufs unter macOS angesehen; die Ordner unter Windows und Linux stammen aus dem Quellcode. Die Startoption `-configdir:<folder>` verlegt den gesamten Einstellungsordner.
