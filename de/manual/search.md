# Suchen

**Suchen > Suchen** (Strg+Umschalt+F) öffnet das Fenster **In Dateien suchen**. Es sucht Text in den Dateien Ihrer Projektmappe und zeigt die Treffer im Bereich **Suchergebnisse**. Zum Umbenennen eines Symbols siehe [Code bearbeiten](editor.md).

Diese Schritte wurden unter macOS mit dem Beispiel TipCalculator aus [Ihr erstes OpenAvalon-Programm](../ui-framework/first-program.md) ausprobiert. Das Fenster und die Optionen wurden, wie unten angegeben, in einer Testversion von 6.0.0 erneut ausprobiert; frühere Tests erfolgten in 5.9.8.

## Das Fenster „In Dateien suchen“ {#the-find-in-files-window}

![Das Fenster „In Dateien suchen“](../../manual/images/find-in-files.png)

| Feld | Was es tut |
|---|---|
| **Suchen nach** | Der zu suchende Text. Die Liste merkt sich frühere Suchen. |
| **Suchen in** | Wo gesucht wird: **Aktuelles Dokument**, **markierter Text**, **alle offenen Dokumente**, **ganzes Projekt** oder **ganze Projektmappe**. |
| **Dateitypen** | Ein Dateinamensmuster, zu Beginn `*.*`. |
| **Groß-/Kleinschreibung beachten** | Unterscheidet `Percent` von `percent`. Ohne die Option passen beide. |
| **Nur ganzes Wort** | Findet den Text nur als ganzes Wort. |
| **Reguläre Ausdrücke verwenden** | Liest den Text als regulären Ausdruck. |

**Alle suchen** führt die Suche aus und listet jeden Treffer auf. **Weitersuchen** ist erst verfügbar, wenn Sie Text eingegeben haben. In 6.0 habe ich `Percent` eingegeben und dreimal auf **Weitersuchen** geklickt. Jedes Mal markierte der Editor ohne Groß-/Kleinschreibung den nächsten Treffer: `percent` in Zeile 8, `Percent` in Zeile 18 und `percent` in Zeile 20 von `Tip.cs`. Das Fenster blieb währenddessen offen. Nach dem Schließen des Fensters habe ich F3 einmal aus einem Testwerkzeug gesendet; die Markierung bewegte sich nicht, aber das Werkzeug sendet die Taste möglicherweise anders als eine Tastatur, daher sind F3 und **Suchen > Weitersuchen** nicht bestätigt.

Die Namen in **Suchen in** stammen aus dem Quellcode von OpenDevelop; das Fenster zeigte fünf Einträge, und die Suche in der ganzen Projektmappe wurde ausprobiert. Die Optionen wurden mit einem Testbefehl ausprobiert, der dieselbe Suche in den geöffneten Dateien ausführt, mit einer Kopie des Beispiels, die eine Datei `Words.cs` enthielt, deren erste Zeile `// Percent percent PERCENT PercentX xPercent` ist:

- Ohne **Groß-/Kleinschreibung beachten** fand die Suche nach `Percent` alle Schreibweisen, einschließlich `PercentX` und `xPercent`. Mit der Option nur die exakte Schreibweise.
- **Nur ganzes Wort** ließ `PercentX` und `xPercent` aus. Mit zusätzlich eingeschalteter **Groß-/Kleinschreibung beachten** wurde nur das exakte ganze Wort gefunden.
- Mit **Reguläre Ausdrücke verwenden** fand `a.b` sowohl `a.b`, `a1b` als auch `a+b`. Ohne die Option nur `a.b`. Ein Muster mit fehlender Klammer, `(`, ergab den Fehler „Invalid pattern '(' at offset 1. Not enough )'s.“ und keine Ergebnisse.
- **Dateitypen**: In 5.9.8 hatte dieses Feld im Test keine Wirkung. In 6.0 fand derselbe Testbefehl, für die ganze Projektmappe und für die geöffneten Dateien ausgeführt, Treffer in `.cs`- und `.xaml`-Dateien mit `*.*` und mit `*.cs;*.xaml`, nur in `.cs`-Dateien mit `*.cs`, nur in `.xaml`-Dateien mit `*.xaml` und nichts mit `*.txt`. Dann habe ich dieselben Muster in das Feld **Dateitypen** des Fensters selbst eingegeben und auf **Alle suchen** geklickt. Der Bereich „Suchergebnisse“ zeigte 6 Treffer für `*.cs`, 2 für `*.xaml`, 8 für `*.cs;*.xaml` und keinen für `*.txt`.


## Der Bereich „Suchergebnisse“ {#the-search-results-pad}

Klicken Sie auf **Alle suchen**, und der Bereich **Suchergebnisse** öffnet sich am unteren Rand des Fensters.

![Der Bereich „Suchergebnisse“ mit den Treffern für Percent](../../manual/images/search-results.png)

Die oberste Zeile sagt, was gesucht wurde und wie viele Treffer es in wie vielen Dateien gibt, zum Beispiel „Occurrences of 'Percent' (8 occurrences in 2 files)“. Jeder Treffer ist eine Zeile mit Zeilen- und Spaltennummer in Klammern, dem Text der Zeile mit dem Treffer in Fettdruck und der Datei. Ohne **Groß-/Kleinschreibung beachten** fand die Suche nach `Percent` auch `percent`.

Der Eintrag **Tools** im Menü Fenster führt den Bereich „Suchergebnisse“ auf (in dieser Version nicht ausprobiert). Die beiden Schaltflächen mit einem Pfeil am Ende der Symbolleiste des Bereichs klappen alle Gruppen auf und zu. Die beiden Schaltflächen mit einem Suchsymbol am Anfang wurden nicht ausprobiert.

## Ersetzen {#replace}

**Suchen > Ersetzen** (Strg+H) ist dasselbe Fenster zum Ändern von Text. Ich habe das Ersetzen mit einem Testbefehl ausprobiert, der dieselbe Arbeit am Text im geöffneten Editor verrichtet und die Datei nicht speichert:

- Ein regulärer Ausdruck mit einer Gruppe, `foo\((\d+)\)` ersetzt durch `bar[$1]`, änderte `foo(1)` in `bar[1]` und `foo(22)` in `bar[22]`.
- Mit **Groß-/Kleinschreibung beachten** und **Nur ganzes Wort** änderte das Ersetzen von `Percent` durch `Q` nur das eine alleinstehende `Percent`, nicht `percent`, `PERCENT`, `PercentX` oder `xPercent`.

Das Fenster selbst mit seinen Schaltflächen **Ersetzen** und **Alle ersetzen** wurde für diese Seite nicht geöffnet.
