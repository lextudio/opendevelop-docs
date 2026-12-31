# Schriftarten, Farben und Designs

## Design der IDE {#theme-of-the-ide}

Wählen Sie das Design der Fenster und Menüs unter **Extras > Optionen > Allgemein > IDE-Design**: Visual Studio Light, Dark oder Blue.

Die Titelleisten des Fensters und der Dialoge folgen unter Windows dem Design. Unter Windows 10 sind sie nur hell oder dunkel. Unter Linux folgen sie ihm dort, wo der Desktop dem Programm die Wahl lässt. Das habe ich nicht ausprobiert.

Auch die Titelleiste eines Dialogs unter macOS ist je nach Design hell oder dunkel.

Unter macOS bestimmt **Extras > Optionen > Allgemein > macOS Window**, ob sich das Menü in der macOS-Menüleiste befindet und ob das Fenster durchscheinend ist.

## Fragen und Warnungen {#message-boxes}

Die Fenster mit Fragen und Warnungen folgen dem Design. Drücken Sie Y oder N, um eine Ja/Nein-Frage zu beantworten, und Strg+C, um den Text zu kopieren, zum Beispiel für einen Fehlerbericht. Escape bricht ab, aber eine Frage, die nur **Ja** und **Nein** anbietet, bleibt offen. Das habe ich noch nicht ausprobiert.

## Editor-Schriftart {#editor-font}

Wählen Sie die Schriftart und ihre Größe unter **Extras > Optionen > Text-Editor > Allgemein**. Dieselbe Seite schaltet Ligaturen ein. Die Editor-Schriftart ändert nichts an Menüs und Bereichen.

Standard ist OpenMono, das mit OpenDevelop ausgeliefert wird und daher nicht installiert werden muss. Das Terminal hat seine eigene Schriftart unter **Extras > Optionen > Allgemein > Terminal**.

Um eine andere Schriftart zu verwenden, installieren Sie sie zuerst im Betriebssystem:

- Windows: Wählen Sie **Installieren** im Kontextmenü der Schriftartdatei.
- macOS: Öffnen Sie die Datei in der App „Schriftsammlung“ (Font Book).
- Linux: Kopieren Sie die Datei nach `~/.local/share/fonts` und führen Sie `fc-cache` aus.

Starten Sie OpenDevelop neu, wenn die Schriftart nicht in der Liste steht. Wählen Sie eine nichtproportionale Schriftart, sonst stehen die Spalten des Codes nicht untereinander. Zeichen, die die Schriftart nicht hat, etwa Chinesisch oder Emoji, werden in einer anderen Schriftart angezeigt.

Beachten Sie

- Unter Windows verwendet OpenDevelop ClearType.
- Unter macOS verwendet OpenDevelop für kleinen Text im Editor, in Menüs und Bereichen Core Text.
- Unter Linux verwendet OpenDevelop FreeType. Fehlt die FreeType-Bibliothek des Systems, verwendet OpenDevelop den eingebauten Renderer.

## Farben des Codes {#colors-of-the-code}

**Extras > Optionen > Text-Editor > Syntaxdesign** wählt die Farben des Codes in jeder Datei, die Farben hat, C# eingeschlossen. Sie wählen ein Design für die hellen IDE-Designs und eines für die dunklen. Der Editor wechselt mit der IDE zwischen ihnen, und eine neue Auswahl gilt sofort.

| Für | Designs |
|---|---|
| Helle IDE-Designs | AtomOneLight, HighContrastLight, Light, LightPlus (Standard), QuietLight, SolarizedLight, VisualStudioLight |
| Dunkles IDE-Design | Abbys, AtomOneDark, Dark, DarkPlus (Standard), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Das Design färbt auch die Namen, die der Sprachdienst kennt, etwa Klassen, Methoden, Parameter und Felder.

### Eigene Syntaxdesigns {#your-own-syntax-themes}

Benutzerdefinierte Syntaxdesigns sind neu in 6.0.0. Sie finden sich auf der Seite **Extras > Optionen > Text-Editor > Benutzerdefinierte Syntaxdesigns**. Jedes Design hat einen Namen und bleibt erhalten, bis Sie es löschen. Es erscheint unter **Syntaxdesign** als „*Name* (custom)“, auf der hellen oder der dunklen Seite.

So ändern Sie einige Farben eines Designs, das Ihnen gefällt:

1. Wählen Sie das Design unter **Syntaxdesign**.
2. Wählen Sie unter **Benutzerdefinierte Syntaxdesigns** **Aktuelles kopieren** und geben Sie der Kopie einen Namen.
3. Wählen Sie **Farben bearbeiten**. Jeder Eintrag, etwa Comment, Keyword oder Klassenname, hat eine Farbe (`#RRGGBB`), ein Kästchen **Fett** und **Zurücksetzen**. Eine leere Farbe behält die Farbe des Designs.
4. Wählen Sie die Kopie unter **Syntaxdesign**.

Um ein Design aus einem anderen Editor zu übernehmen, wählen Sie **Importieren** unter **Benutzerdefinierte Syntaxdesigns** und geben dem Design einen Namen. Jeder Import legt ein neues Design an. Der Import nimmt:

| Datei | Hinweise |
|---|---|
| Visual Studio `.vssettings` | Die Farben des Codes. Der Hintergrund von Plain Text entscheidet über hell oder dunkel. Auf automatisch gesetzte Farben stammen aus dem Design Visual Studio Light oder Dark. |
| Visual Studio `.vstheme` | Nur die Farben des Text-Editors. Das Format kennt kein Fett, daher ist nichts fett. |
| VS Code-Farbdesign `.json` | Sein `type` entscheidet über hell oder dunkel. Eine Art von Code, die das Design ohne Farbe lässt, erhält die Farbe von Light+ oder Dark+, nicht die Farbe des einfachen Texts. |

Eine VS Code-Erweiterung (`.vsix`) wird nicht gelesen. Entpacken Sie sie und importieren Sie die `.json`-Datei aus ihrem Ordner `themes`. Auch eine `.tmTheme`-Datei wird nicht gelesen.

**Umbenennen** und **Löschen** befinden sich auf derselben Seite; Löschen fragt vorher nach. Wenn Sie das verwendete Design löschen, kehrt der Editor zu LightPlus oder DarkPlus zurück.

Diese Schritte wurden in einer Testversion von 6.0.0 unter macOS über die Automatisierung der IDE geprüft, nicht von Hand. Das Fenster **Farben bearbeiten** selbst wurde nicht geöffnet.

**Extras > Optionen > Text-Editor > Hervorhebung** ändert die Farben rund um den Code: Hintergrund und normalen Text, Auswahl, Zeilennummern, Markierungen und das Spaltenlineal. Seine Importschaltfläche übernimmt diese Farben aus einer Visual Studio-Datei `.vssettings` und ignoriert die Farben des Codes. Der Import wurde nicht ausprobiert.

Diese Einstellungen ändern nur Farben. Vervollständigung, Fehler und Navigation hängen nicht von ihnen ab.

## Wenn eine Datei keine Farben hat {#if-a-file-has-no-colors}

Die Sprache einer Datei wird an ihrer Erweiterung erkannt, prüfen Sie diese also zuerst. Eine Projektmappe im eingeschränkten Modus hat nur eine einfache Farbgebung; siehe [Ihr erstes Projekt](first-project.md#open-a-project-you-already-have).
