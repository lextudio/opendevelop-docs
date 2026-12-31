# Fehler und Aufgaben

Zwei Bereiche listen die Probleme und die offene Arbeit in Ihrem Code auf: **Fehlerliste** für das, was der Compiler gefunden hat, und **Aufgabenliste** für Kommentare wie `TODO`. Zum Build selbst siehe [Erstellen](building.md).

Diese Schritte wurden unter macOS in OpenDevelop 5.9.8 mit dem Beispiel TipCalculator aus [Ihr erstes OpenAvalon-Programm](../ui-framework/first-program.md) ausprobiert. Wo im Text 6.0 steht, habe ich es in einer Testversion von 6.0.0 erneut ausprobiert.

## Fehlerliste {#error-list}

![Der Bereich „Fehlerliste“ mit seinen drei Schaltflächen](../../manual/images/error-list-pad.png)

Der Bereich hat oben drei Schaltflächen. Jede zeigt, wie viele Einträge es gibt: **Fehler**, **Warnungen** und **Meldungen**. Die Tabelle darunter hat die Spalten `!` (die Art des Eintrags), **Zeile**, **Beschreibung**, **Datei** und **Pfad**.

Zwei Dropdownlisten grenzen die Liste ein:

| Dropdownliste | Auswahlmöglichkeiten |
|---|---|
| **Bereich** | Gesamte Projektmappe, Geöffnete Dokumente, Aktuelles Projekt, Aktuelles Dokument |
| **Quelle** | Build + Liveanalyse, Nur Build, Nur Liveanalyse |

Buildeinträge stammen vom letzten Build. Einträge der Liveanalyse kommen während des Tippens vom Sprachdienst. Ein Fehler, den beide melden, wird einmal aufgeführt. In 6.0 habe ich den Filter über die Automatisierung der IDE mit einem Buildfehler geprüft, nicht durch Auswählen in den Dropdownlisten.

Ich habe eine falsche Zeile in `Tip.cs` eingefügt:

```csharp
int broken = "text";
```

Der Editor unterstreicht sie beim Tippen rot. Nach einem Build zeigte der Bereich in 6.0 „1 Fehler, 0 Warnungen, 0 Meldungen“ und eine Zeile: „Cannot implicitly convert type 'string' to 'int' (CS0029)“ mit Zeile und Spalte. In 5.9.8 wurde derselbe Fehler zweimal aufgeführt, weil `dotnet build` jede Diagnose in seiner abschließenden Zusammenfassung erneut ausgibt und die IDE beide Zeilen las; 6.0 führt ihn einmal auf. Der erste Versuch nutzte ein Projekt mit Zielplattform Windows unter macOS; dort brach der Build früh mit einer NETSDK1100-Warnung ab, und ich habe dem Projekt `<EnableWindowsTargeting>true</EnableWindowsTargeting>` hinzugefügt, um bis zum Compiler zu kommen.

Öffnen Sie den Bereich mit **Ansicht > Fehlerliste**. Ein Doppelklick auf einen Eintrag führt zum Code, wie in [Erstellen](building.md#errors-and-output). In 6.0 öffnete ein Doppelklick auf den obigen Fehler `Tip.cs` mit der Einfügemarke in Zeile 7, Spalte 18; der erste Klick wählte nur die Zeile aus. In der Aufgabenliste funktionierte es ebenfalls, wie unten gezeigt.

## Aufgabenliste {#task-list}

![Der Bereich „Aufgabenliste“ mit einem TODO und einem HACK](../../manual/images/task-list.png)

Der Bereich **Aufgabenliste** sammelt Kommentare, die mit einem Tag beginnen. Ich habe diese zwei Zeilen in `Tip.cs` eingefügt:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Der Bereich führte beide mit ihrer Zeile (7 und 8), dem Text und der Datei auf. Die Spalten sind `!`, **Zeile**, **Beschreibung**, **Datei** und **Pfad**. Ein Doppelklick auf die `TODO`-Zeile setzte die Einfügemarke im Editor auf Zeile 7, Spalte 5.

### Tags {#tags}

Oben im Bereich gibt es für jedes Tag eine Schaltfläche: `TODO`, `HACK`, `FIXME`, `UNDONE` und `NOTE`. Eine gedrückte Schaltfläche zeigt die Kommentare dieses Tags. Bei ausgeschaltetem `TODO` behielt die Liste nur den `HACK`-Eintrag. **Extras > Optionen** hat eine Seite **Aufgabenliste** für die Tags selbst; siehe [Optionen](options.md). Diese Seite listet die fünf Tags in ihrer **Tokenliste** auf, mit dem Feld **Name** und den Schaltflächen **Hinzufügen**, **Ändern** und **Entfernen**. Um ein eigenes Tag hinzuzufügen, geben Sie es in das Feld ein und klicken auf **Hinzufügen**. In 6.0 habe ich `MYTAG` hinzugefügt, und ein Kommentar `// MYTAG: three` erschien im Bereich. Ich habe es über die Automatisierung der IDE hinzugefügt und die IDE nicht neu gestartet, um zu sehen, ob es erhalten bleibt.

### Welche Kommentare gefunden werden {#which-comments-are-found}

In 6.0 habe ich diese Kommentare in einer C#-Datei, in einer Datei mit der Endung `.vb`, in einer Datei mit der Endung `.txt` und in einer XAML-Datei ausprobiert. Der Bereich war auf die aktuelle Datei eingestellt:

| Kommentar | Aufgeführt |
|---|---|
| `// TODO: text` und `//TODO no space` | Ja |
| `int a; // TODO: text` nach Code | Ja |
| `//   TODO: text` mit mehreren Leerzeichen | Ja |
| `// TODO` ohne Text | Ja, mit dem Text `TODO` |
| `var u = "http://x"; // TODO: y` | Ja |
| `// todo: text` in Kleinbuchstaben | Nein |
| `/* TODO: text */` | Nein |
| `/// <summary>TODO: text</summary>` | Nein |
| `// not a TODO: text`, mit dem Tag in der Mitte | Nein |
| `"TODO: text"` in einer Zeichenfolge | Nein |
| `<!-- TODO: text -->` in XAML | Nein |
| `' TODO: text` und `REM TODO: text` in Visual Basic | Ja |
| `' HACK: text` in Visual Basic | Ja |
| `// TODO: text` in einer `.txt`-Datei | Ja |

Das Tag muss also am Anfang des Kommentars stehen, in Großbuchstaben. In 5.9.8 wurden die Visual Basic-Kommentare nicht gefunden, und eine Zeile mit `//` in einer Zeichenfolge vor dem Kommentar wurde nicht aufgeführt; beides funktioniert in 6.0. Ein Tabulator vor dem Tag wurde nicht erneut ausprobiert.

### Die Liste folgt nicht jeder Änderung {#the-list-does-not-follow-every-edit}

Als ich `// TODO: live` und ein abschließendes Enter in eine Datei tippte, erschien der Eintrag sofort. Als ich dann das Tippen rückgängig machte, blieb der Eintrag in der Liste, und sein Text war falsch: Er zeigte `TODO: liveusing System.ComponentModel;`, was den alten Kommentar mit der folgenden Zeile verbindet. Er verschwand, als die Dateien erneut durchsucht wurden, was ich mit einem Testbefehl tat. In 5.9.8 wurde eine Datei erneut durchsucht, wenn man sie öffnete, darin Enter drückte und in einigen anderen Fällen; welche anderen Fälle in 6.0 noch zählen, habe ich nicht geprüft. Das Speichern der Datei wurde diesmal nicht ausprobiert. Ist ein Eintrag veraltet, öffnen Sie die Datei erneut. In 5.9.8 funktionierte auch das Drücken von Enter in der Datei.

### Bereich der Suche {#scope}

Das Feld links neben den Schaltflächen sagt, wo der Bereich sucht. Es zeigte **Projektmappe**. Der Bereich kennt diese Suchbereiche: Projektmappe, Projekt, alle geöffneten Dateien, die aktuelle Datei, den Namespace und die aktuelle Klasse. Das Umstellen auf die aktuelle Datei behielt beide Einträge, da beide Kommentare in der geöffneten Datei stehen. Ich habe das per Testbefehl eingestellt. Das Öffnen der Liste per Klick und Auswählen eines Eintrags änderte den Suchbereich in meinem Test nicht, daher kann ich nicht sagen, wie er sich mit der Maus verhält.
