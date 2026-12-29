<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# F# lernen

Probieren Sie sofort eine Zeile aus und schreiben Sie dann ein kleines Programm mit einer Union, zwei Dateien und einem Haltepunkt.

Dies ist die Einführung **F# lernen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. F# Interactive öffnen {#interactive}

F# Interactive führt Code gleich bei der Eingabe aus, ohne Projekt. Es wird im Bereich „Terminal“ geöffnet.

Schaltfläche in der IDE: **F# Interactive**

## 2. Einige Zeilen ausprobieren {#try}

Geben Sie diese Zeilen in F# Interactive ein und drücken Sie nach jeder die Eingabetaste:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Die Antworten sind 3 und 55. Zwei Semikolons beenden Ihre Eingabe, und \|> gibt einen Wert an die nächste Funktion weiter. Markieren Sie diesen Schritt dann als erledigt.

## 3. Ein F#-Programm erstellen {#create}

Wählen Sie Datei > Neu > Projektmappe. Wählen Sie im Fenster „Konsolen-App“ (Console App), stellen Sie die Sprache auf F#, geben Sie einen Namen ein und erstellen Sie die Projektmappe.

## 4. Programm schreiben {#write}

Öffnen Sie Program.fs im Bereich „Projekte“ und ersetzen Sie den Text durch diese Zeilen:

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape ist eine Union: Ein Wert davon ist entweder ein Kreis oder ein Rechteck. match hat für jeden Fall eine Zeile.

## 5. Das Programm ausführen {#run}

Drücken Sie F5. Der Bereich „Terminal“ zeigt die beiden Formen und ihre Flächen, 3.1 und 6.0.

## 6. Den Compiler finden lassen, was fehlt {#case}

Fügen Sie diese Zeile unter der mit Circle of radius ein:

```fsharp
    | Square of side: float
```

OpenDevelop warnt jetzt bei match: Der Fall Square fehlt. Fügen Sie diese Zeile unter der mit \| Circle radius ein, und die Warnung verschwindet:

```fsharp
    | Square side -> side * side
```

Markieren Sie diesen Schritt dann als erledigt.

## 7. Zwei Dateien verwenden {#files}

Klicken Sie mit der rechten Maustaste auf das Projekt, wählen Sie Hinzufügen > Neues Element und erstellen Sie eine leere Datei namens Shapes.fs. Verschieben Sie alles, was über der Zeile mit for steht, dorthin und setzen Sie dies an den Anfang:

```fsharp
module Shapes
```

Die erste Zeile von Program.fs wird zu:

```fsharp
open Shapes
```

F# kompiliert die Dateien in der Reihenfolge des Bereichs „Projekte“, daher muss Shapes.fs über Program.fs stehen. „Nach oben“ und „Nach unten“ im Kontextmenü einer Datei ändern die Reihenfolge. Markieren Sie diesen Schritt dann als erledigt.

## 8. An einem Haltepunkt anhalten {#breakpoint}

Klicken Sie in den Rand links neben der Zeile mit \| Circle radius, um einen Haltepunkt zu setzen, und drücken Sie F5. Wenn das Programm anhält, zeigen Sie auf radius oder sehen Sie im Bereich „Lokale Variablen“ nach (Ansicht > Debuggen > Lokale Variablen). F10 geht zur nächsten Zeile, F5 setzt fort.

## 9. Weiterlernen {#more}

Das Handbuch beschreibt, was in F#-Projekten funktioniert und wie Sie den Code testen und formatieren.

[Handbuch öffnen](../../../manual/fsharp.md)

## Mehr dazu {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
