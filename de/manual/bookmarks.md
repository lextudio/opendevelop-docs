# Lesezeichen

Ein Lesezeichen markiert eine Zeile, zu der Sie zurückkehren möchten. Der Bereich **Lesezeichen** listet alle auf, und seine Schaltflächen springen von einem zum nächsten.

Diese Schritte wurden unter macOS in OpenDevelop 5.9.8 mit dem Beispiel TipCalculator aus [Ihr erstes OpenAvalon-Programm](../ui-framework/first-program.md) ausprobiert. Wo der Text 6.0 nennt, habe ich es in einer Testversion von 6.0.0 erneut ausprobiert.

## Ein Lesezeichen setzen {#set-a-bookmark}

Setzen Sie die Einfügemarke in eine Zeile und drücken Sie Strg+K, Strg+K, oder wählen Sie **Suchen > Lesezeichen setzen**. Ein Lesezeichensymbol erscheint im Rand links neben der Zeilennummer. Drücken Sie in derselben Zeile die beiden Tasten erneut, um es zu entfernen.

![Zwei Lesezeichen in Tip.cs und der Bereich „Lesezeichen“](../../manual/images/bookmarks.png)

Im Test wurden mit Strg+M, der Taste von 6.0.0, Lesezeichen in den Zeilen 10 und 21 von `Tip.cs` gesetzt. Das Symbol erschien in Zeile 10, und der Bereich **Lesezeichen** listete `Tip.cs @line 10` und `Tip.cs @line 21`.

## Der Bereich „Lesezeichen“ {#the-bookmarks-pad}

Der Bereich wird über den Eintrag **Tools** des Menüs „Fenster“ geöffnet. Seine Symbolleiste hat fünf Schaltflächen, von links nach rechts:

| Schaltfläche | Was sie tut |
|---|---|
| Setzt/entfernt ein Lesezeichen in der aktuellen Zeile | Wie Strg+K, Strg+K. |
| Gehe zu vorhergehendem Lesezeichen | Bewegt die Einfügemarke zum vorherigen Lesezeichen. |
| Gehe zu nächstem Lesezeichen | Bewegt die Einfügemarke zum nächsten Lesezeichen. |
| Lesezeichen löschen | Entfernt das ausgewählte Lesezeichen. |
| Lösche alle Lesezeichen in allen Dateien | Entfernt alle Lesezeichen in allen geöffneten Dateien. |

Mit der Einfügemarke in Zeile 1 bewegte **Gehe zu nächstem Lesezeichen** sie zu Zeile 10 und dann zu Zeile 21, und **Gehe zu vorhergehendem Lesezeichen** bewegte sie zurück zu Zeile 10. Die Statusleiste zeigte die Zeile. **Lesezeichen löschen** entfernte das ausgewählte Lesezeichen und behielt das andere. **Lösche alle Lesezeichen in allen Dateien** leerte die Liste. Die Taste in einer Zeile, die bereits ein Lesezeichen hat, entfernte es.

Als ich in 6.0 drei Zeilen am Anfang der Datei einfügte, wanderte das Symbol im Rand mit seiner Zeile nach unten. Der Bereich **Lesezeichen** folgte: Lesezeichen in den Zeilen 12 und 21 wurden nach der Änderung als `@line 15` und `@line 24` aufgelistet. In 5.9.8 behielt der Bereich die alten Zeilennummern. Im Test listete der Bereich die spätere Zeile zuerst auf, `@line 21` vor `@line 12` und `@line 24` vor `@line 15`. Ein Doppelklick auf einen Eintrag im Bereich wurde nach einer solchen Änderung nicht ausprobiert.

Das Menü **Suchen** hat dieselben Befehle: **Lesezeichen setzen**, **Vorheriges Lesezeichen**, **Nächstes Lesezeichen** und **Alle Lesezeichen löschen**. Mit dem Standard-Tastaturschema von 6.0.1 ist das vorherige Lesezeichen Strg+K, Strg+P und das nächste Strg+K, Strg+N. Diese beiden Tasten habe ich nicht ausprobiert.
