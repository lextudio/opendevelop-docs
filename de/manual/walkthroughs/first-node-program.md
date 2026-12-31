<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ein TypeScript-Programm schreiben

Erstellen, starten und debuggen Sie ein Programm für Node.js. Node.js muss installiert sein.

Dies ist die Einführung **Ein TypeScript-Programm schreiben** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein Programm erstellen {#create}

Wählen Sie Datei > Neu > Projektmappe. Wählen Sie im Fenster „Node Project“, stellen Sie die Sprache auf TypeScript, geben Sie einen Namen ein und erstellen Sie die Projektmappe.

## 2. Programm schreiben {#write}

Öffnen Sie index.ts im Ordner src und ersetzen Sie den Text durch diese Zeilen:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Die Vervollständigung von Namen und die Fehlermarkierungen kommen vom TypeScript-Sprachserver, den Sie einmal installieren. Speichern Sie die Datei, öffnen Sie den Bereich „Terminal“, führen Sie diese Zeile aus, und starten Sie OpenDevelop neu:

```bash
npm install -g typescript
```

Ohne den Server färbt der Editor den Text nur ein. Lassen Sie dann den nächsten Schritt aus.

## 3. Den Compiler einen Fehler finden lassen {#type}

Fügen Sie der Liste words die Zahl 7 hinzu. Der Editor markiert einen Fehler an der Stelle, an der words an longest übergeben wird, weil die Funktion nur Texte annimmt. Entfernen Sie die Zahl wieder.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Das Programm ausführen {#run}

Drücken Sie F5. Beim ersten Erstellen wird der TypeScript-Compiler mit npm heruntergeladen, daher dauert es länger. Das Programm gibt apple im Bereich „Ausgabe“ aus.

## 5. An einem Haltepunkt anhalten {#breakpoint}

Klicken Sie in den Rand links neben der Zeile mit return, um einen Haltepunkt zu setzen, und drücken Sie F5. Das Programm hält dort an, und der Bereich „Lokale Variablen“ (Ansicht > Debuggen > Lokale Variablen) zeigt list. F5 setzt fort.

## Mehr dazu {#read-more}

- [Projekte und Projektmappen](../projects.md#node-projects)
- [Debuggen](../debugging.md)
