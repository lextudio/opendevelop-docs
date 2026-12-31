# Lesezeichen

Ein Lesezeichen markiert eine Zeile, zu der Sie zurückkehren möchten. Der Bereich **Lesezeichen** listet alle auf, und seine Schaltflächen springen von einem zum nächsten.

Diese Schritte wurden unter macOS in OpenDevelop 5.9.8 mit dem Beispiel TipCalculator aus [Ihr erstes OpenAvalon-Programm](../ui-framework/first-program.md) ausprobiert. Wo der Text 6.0 nennt, habe ich es in einer Testversion von 6.0.0 erneut ausprobiert.

## Ein Lesezeichen setzen {#set-a-bookmark}

Setzen Sie die Einfügemarke in eine Zeile und drücken Sie Strg+M, oder wählen Sie **Suchen > Lesezeichen setzen**. Ein Lesezeichensymbol erscheint im Rand links neben der Zeilennummer. Drücken Sie in derselben Zeile erneut Strg+M, um es zu entfernen.

![Zwei Lesezeichen in Tip.cs und der Bereich „Lesezeichen“](../../manual/images/bookmarks.png)

Im Test wurden mit Strg+M Lesezeichen in den Zeilen 10 und 21 von `Tip.cs` gesetzt. Das Symbol erschien in Zeile 10, und der Bereich **Lesezeichen** listete `Tip.cs @line 10` und `Tip.cs @line 21`.

## Der Bereich „Lesezeichen“ {#the-bookmarks-pad}

Der Bereich wird über den Eintrag **Tools** des Menüs „Fenster“ geöffnet. Seine Symbolleiste hat fünf Schaltflächen, von links nach rechts:

| Schaltfläche | Was sie tut |
|---|---|
| Setzt/entfernt ein Lesezeichen in der aktuellen Zeile | Wie Strg+M. |
| Gehe zu vorhergehendem Lesezeichen | Bewegt die Einfügemarke zum vorherigen Lesezeichen. |
| Gehe zu nächstem Lesezeichen | Bewegt die Einfügemarke zum nächsten Lesezeichen. |
| Lesezeichen löschen | Entfernt das ausgewählte Lesezeichen. |
| Delete all bookmarks in all buffers | Entfernt alle Lesezeichen in allen geöffneten Dateien. |

Mit der Einfügemarke in Zeile 1 bewegte **Gehe zu nächstem Lesezeichen** sie zu Zeile 10 und dann zu Zeile 21, und **Gehe zu vorhergehendem Lesezeichen** bewegte sie zurück zu Zeile 10. Die Statusleiste zeigte die Zeile. **Lesezeichen löschen** entfernte das ausgewählte Lesezeichen und behielt das andere. **Delete all bookmarks in all buffers** leerte die Liste. Strg+M in einer Zeile, die bereits ein Lesezeichen hat, entfernte es.

Als ich in 6.0 drei Zeilen am Anfang der Datei einfügte, wanderte das Symbol im Rand mit seiner Zeile nach unten. Der Bereich **Lesezeichen** folgte: Lesezeichen in den Zeilen 12 und 21 wurden nach der Änderung als `@line 15` und `@line 24` aufgelistet. In 5.9.8 behielt der Bereich die alten Zeilennummern. Im Test listete der Bereich die spätere Zeile zuerst auf, `@line 21` vor `@line 12` und `@line 24` vor `@line 15`. Ein Doppelklick auf einen Eintrag im Bereich wurde nach einer solchen Änderung nicht ausprobiert.

Das Menü **Suchen** hat dieselben Befehle: **Lesezeichen setzen**, **Vorheriges Lesezeichen**, **Nächstes Lesezeichen** und **Alle Lesezeichen löschen**. Das Menü zeigt Strg+Komma und Strg+Punkt für das vorherige und das nächste Lesezeichen. In 6.0 habe ich Strg+Punkt zweimal und Strg+Komma einmal als Tastenanschläge aus einem Testwerkzeug gesendet, mit der Einfügemarke in einer Zeile mit Lesezeichen und einem weiteren Lesezeichen darunter. Die Einfügemarke ging nicht zum anderen Lesezeichen; die Zeichen `.` und `,` wurden in die Datei getippt. Ich kann nicht sagen, ob die Tasten auf einer echten Tastatur funktionieren, weil das Testwerkzeug sie möglicherweise nicht so sendet wie eine Tastatur.
