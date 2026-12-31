# Menüs und Symbolleisten

Sie können die Symbolleisten ein- und ausblenden, eigene erstellen und ändern, was in den Menüs und auf den Symbolleisten steht. Das ist neu in OpenDevelop 6.0.1. Es gilt für die Desktopversion; die Web-, Android- und iPad-Versionen haben es nicht.

## Das Fenster „Anpassen“ öffnen {#open}

Es gibt drei Wege:

- Wählen Sie **Extras > Anpassen**.
- Klicken Sie mit der rechten Maustaste auf eine Symbolleiste oder die Menüzeile und wählen Sie **Anpassen**.
- Klicken Sie auf den Pfeil am Ende einer Symbolleiste des Hauptfensters, wählen Sie **Schaltflächen hinzufügen oder entfernen** und dann **Anpassen**.

Eine Änderung wird sofort vorgenommen, es gibt also kein **Abbrechen**. Schließen Sie das Fenster mit **Schließen**.

## Symbolleisten ein- und ausblenden und hinzufügen {#toolbars}

Die Registerkarte **Symbolleisten** listet die Symbolleisten auf. Das Kontrollkästchen einer Symbolleiste blendet sie ein oder aus.

- **Neu** erstellt eine eigene Symbolleiste.
- **Umbenennen** und **Löschen** sind für Ihre eigenen Symbolleisten.
- **Zurücksetzen** stellt eine Symbolleiste der IDE wieder her, die Sie geändert haben. Es wird vorher nachgefragt.

Die Symbolleisten in den Bereichen stehen nicht in dieser Liste, und Sie können sie nicht ändern.

## Menüs und Symbolleisten ändern {#commands}

Wählen Sie auf der Registerkarte **Befehle**, was Sie ändern möchten: **Menüleiste** mit der Menüleiste oder einem ihrer Untermenüs, oder **Toolbar** mit einer Symbolleiste. Die Liste zeigt, was darin ist.

| Schaltfläche | Was sie tut |
|---|---|
| **Befehl hinzufügen** | Setzt einen Befehl vor den ausgewählten Eintrag. Wählen Sie ihn aus einer Kategorie, oder suchen Sie danach. |
| **Löschen** | Nimmt den ausgewählten Eintrag heraus. |
| **Nach oben**, **Nach unten** | Verschiebt den ausgewählten Eintrag. |
| **Gruppe beginnen** | Setzt eine Trennlinie vor den ausgewählten Eintrag oder entfernt sie. |
| **Alle zurücksetzen** | Stellt alle Menüs und Symbolleisten wieder her und löscht Ihre eigenen Symbolleisten. Es wird vorher nachgefragt. |

Auch die Entf-Taste nimmt den ausgewählten Eintrag heraus, und Alt mit der Pfeiltaste nach oben oder unten verschiebt ihn.

Sie können die Befehle des Hauptmenüs, der Symbolleisten des Hauptfensters und der Toolfenster hinzufügen. Die Befehle von Kontextmenüs werden nicht angeboten.

Ein Befehl, den Sie aus einem Menü oder einer Symbolleiste entfernen, behält seine Tastenkombination. Um Tastenkombinationen zu ändern, wählen Sie **Tastatur**, was **Extras > Optionen > Tastatur** öffnet. Siehe [Tastenkombinationen](shortcuts.md).

## Schaltflächen einer Symbolleiste {#add-or-remove-buttons}

Um eine Symbolleiste schnell zu ändern, klicken Sie auf den Pfeil an ihrem Ende und wählen **Schaltflächen hinzufügen oder entfernen**. Ein Häkchen zeigt, was auf der Symbolleiste ist. Die Liste bleibt offen, sodass Sie mehrere Schaltflächen ändern können.

## Eine Symbolleiste verschieben {#move}

Ziehen Sie eine Symbolleiste am Griff an ihrem linken Ende. Sie können sie an jeder Stelle einer Zeile ablegen, auch am Anfang, oder in einer eigenen Zeile.

## Wenn alles ausgeblendet ist {#get-back}

Klicken Sie mit der rechten Maustaste auf die Zeile der Menüleiste und wählen Sie **Anpassen**. Das funktioniert auch, wenn alle Symbolleisten ausgeblendet und alle Menüs leer sind.

## Wo die Änderungen gespeichert werden {#where}

Ihre Änderungen stehen in der Datei `CommandBars.xml` im [Einstellungsordner](windows.md#where-layouts-are-stored). Sie enthält nur, was von der IDE im Originalzustand abweicht, sodass eine spätere Version eigene Befehle hinzufügen kann.
