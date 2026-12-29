# Startseite und Menü „Hilfe“

Die **Startseite** wird geöffnet, wenn OpenDevelop ohne eine zu öffnende Projektmappe oder Datei startet. Sie listet die Projektmappen auf, die Sie früher geöffnet haben.
Das Menü **Hilfe** enthält die Links zu den Webseiten des Projekts, die Suche nach Updates und das Infofenster.

Diese Teile wurden unter macOS (Apple Silicon) mit OpenDevelop 5.9.8 und einer Testversion von 6.0.0 ausprobiert.

## Die Startseite {#the-start-page}

![Die Startseite einer früheren Version mit einer zuletzt verwendeten Projektmappe](../../manual/images/start-page.png)

Das Bild zeigt eine frühere Version. In 6.0.0 ist die Seite eine Registerkarte im Dokumentbereich mit diesen Teilen:

- Ein Banner mit dem Logo, dem Produktnamen und rechts der Version.
- Das Feld **Projekt auswählen**. Es listet Ihre zuletzt verwendeten Projektmappen auf. Jeder Eintrag zeigt den Namen, das Datum der letzten Änderung und den Pfad. Projektmappen, die auf dem
  Datenträger nicht mehr vorhanden sind, werden weggelassen.
- Die Schaltflächen **Projektmappe öffnen**, **Neue Projektmappe** und **GitHub-Repository öffnen...** unter der Liste. Wenn Sie sich bei [GitHub](../../manual/github.md) angemeldet haben, steht Ihr Name daneben.
- Der Abschnitt **Lernen**. Er zeigt die ersten [Einführungen](walkthroughs.md), die Sie noch nicht abgeschlossen haben, so viele, wie das Fenster Platz bietet. Wählen Sie eine aus, um ihre Schritte zu öffnen, oder **Alle Einführungen** für die
  ganze Liste. **Ausblenden** entfernt den Abschnitt.
- Unten der Copyrighthinweis und die Angabe, dass OpenDevelop unter der MIT-Lizenz steht.

Diese Liste stammt aus dem Programmcode. Ich habe die endgültige Seite noch nicht gesehen.

### Die Seite erneut öffnen {#open-the-page-again}

Wählen Sie **Ansicht > Startseite anzeigen**. Die Seite wird beim Start nur geöffnet, wenn nichts anderes geladen ist. Laut Programmcode gilt eine Projektmappe oder Datei, die
Sie auf der Befehlszeile übergeben, als geladen, und dann gibt es keine Startseite; ich habe das nicht ausprobiert. Eine Einstellung, die die Seite abschaltet, habe ich nicht gefunden.

### Eine zuletzt verwendete Projektmappe öffnen {#open-a-recent-solution}

Klicken Sie auf den Namen der Projektmappe, oder wählen Sie den Eintrag aus und drücken Sie die Eingabetaste. Die Projektmappe wird geöffnet, und die Startseite schließt sich von selbst. Ich habe die Eingabetaste mit dem Beispiel TipCalculator ausprobiert: Der
Bereich „Projekte“ zeigte die Projektmappe ein paar Sekunden später.

Ein Rechtsklick auf einen Eintrag öffnet ein Menü mit zwei Befehlen:

- **Enthaltenden Ordner im Explorer öffnen** zeigt den Ordner der Projektmappe im Dateimanager Ihres Systems.
- **Aus der Liste der kürzlich verwendeten Projekte entfernen** nimmt den Eintrag aus der Liste. Die Dateien der Projektmappe bleiben erhalten.

### Nicht ausprobiert {#not-tried}

Ein Klick auf den Namen einer Projektmappe, die Schaltflächen, das Kontextmenü der Liste, der Abschnitt **Lernen** und die Seite unter Windows und Linux.

## Das Menü „Hilfe“ {#the-help-menu}

Das Menü hat diese Einträge:

| Eintrag | Was er tut |
|---|---|
| Kontexthilfe (F1) | War im Test, bei dem nichts geöffnet war, abgeblendet. Sonst nicht ausprobiert. |
| Hilfethemen (Alt+F1) | Öffnet laut Menüdefinition `https://github.com/lextudio/OpenDevelop/blob/master/README.md` in Ihrem Browser. Ich habe nicht darauf geklickt. |
| Einführungen | Öffnet den Bereich mit allen [Einführungen](walkthroughs.md). |
| Web | Eine Liste von Links, siehe unten. |
| Nach Updates suchen… | Sucht nach einem neueren Release. Siehe [Installation](installation.md#updates). |
| Info... | Öffnet das Infofenster. |

OpenDevelop hat keine eigene Hilfeanzeige: Der Eintrag **Hilfethemen** öffnet eine Webseite.

### Das Untermenü „Web“ {#the-web-submenu}

Die Links sind „OpenDevelop auf GitHub“, Dokumentation, Downloads, „Problem melden“, „Mitwirken“, „Hinweise zu Drittanbietern“ und „OpenDevelop unterstützen“, dann
die Projekte, auf denen OpenDevelop aufbaut: AvalonEdit, AvalonDock, ILSpy, LibreWPF und SharpDbg. Die Einträge und ihre Webadressen stammen
aus der Menüdefinition. Ich habe sie nicht geöffnet.

### Das Infofenster {#the-about-window}

**Hilfe > Info...** öffnet **Info über OpenDevelop**. Die Registerkarte **Info** sagt, was OpenDevelop ist, und nennt die Version, die .NET-Version,
das Betriebssystem, die Kultur, ob der Prozess mit 32 oder 64 Bit läuft, und den verwendeten Speicher. Die Registerkarte **Versionsinformationen** wurde nicht geöffnet.
Unter den Registerkarten stehen die Version und das Copyright. Geben Sie die Angaben dieses Fensters an, wenn Sie ein Problem melden; siehe
[Problembehandlung](troubleshooting.md).
