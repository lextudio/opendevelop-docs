# Wie Code seine Farben bekommt

Diese Seite erklärt, woher die Farben im Editor kommen. Wie Sie sie ändern, steht unter [Schriftarten, Farben und Designs](appearance.md#colors-of-the-code).

## Zwei Schichten {#two-layers}

Die Farben einer Datei stammen aus zwei Schichten, die übereinander liegen.

**Die Grammatik.** Jede Sprache mit Farben, C# eingeschlossen, wird durch eine TextMate-Grammatik gefärbt: die gleiche Art von Grammatik, die VS Code verwendet. Die Grammatik liest den Text und weist Schlüsselwörtern, Zeichenfolgen, Kommentaren und anderen Teilen ihre Arten zu. Das ausgewählte Syntaxdesign macht aus jeder Art eine Farbe. Der Editor wählt die Grammatik nach der Dateierweiterung, sodass eine Datei mit unbekannter Erweiterung keine Farben hat.

**Der Sprachdienst.** Für C# und einige andere Sprachen weiß der Sprachdienst mehr als die Grammatik: Er weiß, welcher Name eine Klasse, eine Struktur, eine Methode oder ein Feld ist. Er färbt diese Namen über die Farben der Grammatik.

Der Sprachdienst braucht das Projekt und seine Verweise. In einer Projektmappe im eingeschränkten Modus läuft er nicht, sodass nur die Farben der Grammatik bleiben; siehe [Warum OpenDevelop fragt, ob Sie einem Ordner vertrauen](workspace-trust.md).

## Was jede Einstellung ändert {#what-each-setting-changes}

| Einstellung | Ändert |
|---|---|
| **Text-Editor > Syntaxdesign** | Die Farben beider Schichten |
| **Text-Editor > Hervorhebung** | Die Farben rund um den Code: Hintergrund, normaler Text, Auswahl, Zeilennummern, Markierungen |
| **Text-Editor > Benutzerdefinierte Syntaxdesigns** | Eigene Designs für beide Schichten, aus einer Kopie oder einem Import erstellt |

Beide Schichten beziehen ihre Farben aus dem Syntaxdesign. Für einen Namen wie eine Klasse oder einen Parameter verwendet der Editor die erste Farbe, die er findet: die in einem benutzerdefinierten Design für diese Art von Name festgelegte Farbe, dann die Farbe des Designs für die passende Art von Code, dann eine feste Farbe.

## Wenn Sie von SharpDevelop kommen {#coming-from-sharpdevelop}

SharpDevelop färbte Code mit eigenen `.xshd`-Definitionen. OpenDevelop verwendet sie nicht mehr und liest keine `.xshd`-Dateien. Eine Sprache ohne TextMate-Grammatik hat keine Farben.
