# Menüs und Symbolleisten

Sie können die Symbolleisten ein- und ausblenden, eigene erstellen und ändern, was in den Menüs, auf den Symbolleisten und in den Kontextmenüs steht. Das ist neu in OpenDevelop 6.0.1. Es gilt für die Desktopversion; die Web-, Android- und iPad-Versionen haben es nicht.

## Das Fenster „Anpassen“ öffnen {#open}

Es gibt drei Wege:

- Wählen Sie **Extras > Anpassen**.
- Klicken Sie mit der rechten Maustaste auf eine Symbolleiste oder die Menüzeile und wählen Sie **Anpassen**.
- Klicken Sie auf den Pfeil am Ende einer Symbolleiste des Hauptfensters, wählen Sie **Schaltflächen hinzufügen oder entfernen** und dann **Anpassen**.

Mit der Tastatur drücken Sie Alt, um zur Menüleiste zu wechseln, und dann Umschalt+F10 oder die Kontextmenütaste. Damit öffnet sich die Liste der Symbolleisten.

Eine Änderung wird sofort vorgenommen, es gibt also kein **Abbrechen**. Schließen Sie das Fenster mit **Schließen**.

## Symbolleisten ein- und ausblenden und hinzufügen {#toolbars}

Die Registerkarte **Symbolleisten** listet die Symbolleisten auf. Das Kontrollkästchen einer Symbolleiste blendet sie ein oder aus.

- **Neu** erstellt eine eigene Symbolleiste.
- **Umbenennen** und **Löschen** sind für Ihre eigenen Symbolleisten.
- **Zurücksetzen** stellt eine Symbolleiste der IDE wieder her, die Sie geändert haben. Es wird vorher nachgefragt.

Die Symbolleisten in den Bereichen stehen nicht in dieser Liste, und Sie können sie nicht ändern.

## Menüs und Symbolleisten ändern {#commands}

Wählen Sie auf der Registerkarte **Befehle**, was Sie ändern möchten: **Menüleiste** mit der Menüleiste oder einem ihrer Untermenüs, **Symbolleiste** mit einer Symbolleiste oder **Kontextmenü** mit einem Kontextmenü. Die Liste zeigt, was darin ist.

| Schaltfläche | Was sie tut |
|---|---|
| **Befehl hinzufügen** | Setzt einen Befehl vor den ausgewählten Eintrag. Wählen Sie ihn aus einer Kategorie, oder suchen Sie danach. |
| **Löschen** | Nimmt den ausgewählten Eintrag heraus. |
| **Nach oben**, **Nach unten** | Verschiebt den ausgewählten Eintrag. |
| **Gruppe beginnen** | Setzt eine Trennlinie vor den ausgewählten Eintrag oder entfernt sie. |
| **Auswahl ändern** | Ändert den Namen oder das Aussehen des ausgewählten Eintrags. Siehe [unten](#modify). |
| **Alle zurücksetzen** | Stellt alle Menüs und Symbolleisten wieder her und löscht Ihre eigenen Symbolleisten. Es wird vorher nachgefragt. |

Auch die Entf-Taste nimmt den ausgewählten Eintrag heraus, und Alt mit der Pfeiltaste nach oben oder unten verschiebt ihn.

Sie können die Befehle des Hauptmenüs, der Symbolleisten des Hauptfensters und der Toolfenster hinzufügen. Ein Befehl, den es nur in einem Kontextmenü gibt, kann nur diesem Menü hinzugefügt werden.

Ein Untermenü oder eine Liste, die Sie herausnehmen, kommt nur mit **Alle zurücksetzen** wieder.

Ein Befehl, den Sie aus einem Menü oder einer Symbolleiste entfernen, behält seine Tastenkombination. Um Tastenkombinationen zu ändern, wählen Sie **Tastatur**, was **Extras > Optionen > Tastatur** öffnet. Siehe [Tastenkombinationen](shortcuts.md).

### Kontextmenüs {#context-menus}

Die Liste der Kontextmenüs enthält die des Texteditors, der Registerkarten der Dokumente, der Arten von Einträgen im Bereich **Projekte**, des Bereichs **Ausgabe**, der **Fehlerliste** und anderer Bereiche, jeweils mit ihren Untermenüs. Sie können Einträge wie in der Menüleiste hinzufügen, entfernen, verschieben und gruppieren. Die Kontextmenüs des Bereichs **Threads**, der QuickInfos des Debuggers und des Windows Forms-Designers stehen nicht in der Liste.

Ein anderes Fenster der IDE, das geöffnet ist, zeigt eine Änderung nach einem Neustart oder nachdem Sie dort das nächste Mal etwas ändern.

### Namen und Aussehen {#modify}

Wählen Sie einen Eintrag aus und drücken Sie **Auswahl ändern**:

- **Name...** gibt dem Eintrag einen anderen Namen. Ein `&` im Namen markiert den Buchstaben, der sein Zugriffsschlüssel ist.
- **Standardformat**, **Nur Text (immer)**, **Nur Text (in Menüs)** und **Bild und Text** legen fest, was angezeigt wird. Ein Menü hat nur einen Namen.
- **Zurücksetzen** stellt den Namen und das Aussehen wieder her.

Das Bild eines Eintrags können Sie nicht ändern.

## Schaltflächen einer Symbolleiste {#add-or-remove-buttons}

Um eine Symbolleiste schnell zu ändern, klicken Sie auf den Pfeil an ihrem Ende und wählen **Schaltflächen hinzufügen oder entfernen**. Ein Häkchen zeigt, was auf der Symbolleiste ist. Die Liste bleibt offen, sodass Sie mehrere Schaltflächen ändern können.

## Eine Symbolleiste verschieben {#move}

Ziehen Sie eine Symbolleiste am Griff an ihrem linken Ende. Sie können sie an jeder Stelle einer Zeile ablegen, auch am Anfang, oder in einer eigenen Zeile.

## Wenn alles ausgeblendet ist {#get-back}

Klicken Sie mit der rechten Maustaste auf die Zeile der Menüleiste und wählen Sie **Anpassen**. Das funktioniert auch, wenn alle Symbolleisten ausgeblendet und alle Menüs leer sind.

## Wo die Änderungen gespeichert werden {#where}

Ihre Änderungen stehen in der Datei `CommandBars.xml` im [Einstellungsordner](windows.md#where-layouts-are-stored). Sie enthält nur, was von der IDE im Originalzustand abweicht, sodass eine spätere Version eigene Befehle hinzufügen kann.
