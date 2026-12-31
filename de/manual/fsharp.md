---
description: F# in OpenDevelop. Vervollständigung, die Reihenfolge der Dateien, C#-Verweise, F# Interactive, Skripte, Tests und Debuggen und was nicht funktioniert.
---

# F#-Projekte

OpenDevelop öffnet, bearbeitet, erstellt, führt aus und debuggt F#-Projekte. Die F#-Unterstützung wird mitgeliefert und braucht nur das .NET SDK. Diese Seite sagt, was funktioniert und was nicht.

| Teil | Unterstützung |
|---|---|
| Projekte und [Vorlagen](#create-a-project) | Ja |
| [Reihenfolge der Dateien](#file-order) | Ja, im Bereich **Projekte** angezeigt und geändert |
| [Vervollständigung, Fehler, Navigation, Umbenennen](#edit-code) | Ja |
| [Verweise auf C#-Projekte](#use-a-csharp-project) | Ja. Der Editor sieht Änderungen im C#-Code nach einem Build |
| [Formatierung](#format-code) | Mit Fantomas, das Sie installieren |
| [F# Interactive](#interactive) | Ja |
| [Skripte (`.fsx`)](#scripts) | Teilweise: Sie werden wie andere F#-Dateien bearbeitet und an F# Interactive gesendet. F5 führt sie nicht aus |
| [Unit-Tests](#test) | Ja, mit Microsoft.Testing.Platform |
| [Debuggen](#debug) | Ja. Ausdrücke werden in C# geschrieben, mit [drei Operatoren von F#](#expressions) |
| [WPF-Fenster](vb-fsharp-desktop.md#events-in-an-f-window) | Ja, mit dem Designer |
| Windows Forms-Designer | Nein. Schreiben Sie das Formular im Code |
| [Analyzer](#analyzers) aus anderen Paketen | Nicht im Editor |
| [Typanbieter](#type-providers) | Nicht mit einem echten ausprobiert |
| Hot Reload von F#-Code | Nein |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [F# lernen](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Ein Projekt anlegen {#create-a-project}

Wählen Sie **Datei > Neu > Projektmappe** und setzen Sie das Sprachfeld auf F#. Die Liste kommt vom .NET SDK. SDK 11 hat diese Vorlagen für F#: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** sowie die Testprojekte von xUnit, NUnit und MSTest. OpenAvalon ergänzt eine [WPF- und eine Windows Forms-App](vb-fsharp-desktop.md#templates).

Die Seite **Kompilieren** der Projektoptionen hat die Einstellungen des F#-Compilers, siehe [Erstellen](building.md#project-options).

## Die Reihenfolge der Dateien {#file-order}

F# kompiliert die Dateien eines Projekts in der Reihenfolge der Projektdatei. Eine Datei kann nur verwenden, was in den Dateien darüber steht.

- Der Bereich **Projekte** listet die Dateien in dieser Reihenfolge auf.
- Um sie zu ändern, klicken Sie mit der rechten Maustaste auf eine Datei und wählen Sie **Nach oben** oder **Nach unten**. Eine Datei rückt an ihrem Nachbarn vorbei, und wenn der Nachbar ein ganzer Ordner ist, an diesem vorbei. Eine Datei in einem Ordner bleibt darin.
- Um eine Datei zu erstellen, klicken Sie mit der rechten Maustaste auf das Projekt und wählen Sie **Hinzufügen > Neues Element**, dann **F# Source File (.fs)** oder **F# Script (.fsx)**.
- Eine neue Datei steht über den anderen Dateien ihres Ordners. Verschieben Sie sie nach unten, wenn sie eine davon braucht.

Ist ein Name aus einer anderen Datei „not defined“, prüfen Sie zuerst die Reihenfolge. Der Editor folgt der neuen Reihenfolge ohne Neustart.

## Code bearbeiten {#edit-code}

| Funktioniert | Hinweise |
|---|---|
| Vervollständigung und Parameterhilfe | Auch für Typen aus C#-Projekten und Paketen. In einer Liste, die sich von selbst geöffnet hat, nehmen Leertaste und Enter nichts, bis Sie einen Buchstaben tippen; Tab tut es |
| Fehler und Warnungen beim Tippen | |
| Hover | Typ, Dokumentation und Assembly eines Namens |
| Zur Definition, zum Typ oder zur Implementierung gehen | Auch in FSharp.Core |
| Verweise suchen, hervorheben, umbenennen | In allen Dateien des F#-Projekts |
| Aufrufer einer Funktion | |
| Typen in der Zeile, etwa `: float` hinter einem Namen | [Inlayhinweise](editor.md#hints-while-you-read) |
| Gliederung und ausgeblendeter Code, den `#if` auslässt | |
| Unbenutzte `open`-Zeilen und unbenutzte Namen in Grau | |
| Glühbirne | Fügt die `open`-Zeile für einen unbekannten Namen hinzu, etwa `open System.Text` für `StringBuilder`, oder ersetzt den Namen durch einen ähnlichen. Ergänzt die fehlenden Fälle eines `match`, die fehlenden Felder eines Records und die Member einer Schnittstelle. Entfernt unnötige Klammern |
| Enter | Nach einer Zeile, die auf `=`, `->`, `then`, `do` oder eine öffnende Klammer endet, beginnt die nächste Zeile eine Stufe weiter rechts |

**Basissymbole suchen** und **Abgeleitete Symbole suchen** funktionieren nicht.

Das Wissen des Editors über F# stammt von einem Sprachserver, FsAutoComplete, den OpenDevelop mitbringt. Er startet nicht, solange sich der Ordner im [eingeschränkten Modus](workspace-trust.md) befindet.

## Ein C#-Projekt verwenden {#use-a-csharp-project}

Ein F#-Projekt kann auf ein C#-Projekt verweisen. In einer F#-Datei kennen Vervollständigung, Hover, Parameterhilfe und Fehlermeldungen die C#-Typen. **Gehe zu Definition** auf einem solchen Typ oder Member öffnet die C#-Datei Ihrer Projektmappe, und dasselbe funktioniert bei einem Visual Basic-Projekt. **Einzelschritt** geht ebenfalls von F# in die C#-Datei.

**Erstellen Sie nach Änderungen am C#-Code.** Der Editor liest die erstellte Bibliothek des C#-Projekts. Eine neue C#-Methode ist in der F#-Datei „not defined“, bis Sie erstellen.

## Code formatieren {#format-code}

**Bearbeiten > Format > Neu formatieren** (Strg+Umschalt+I) braucht [Fantomas](https://fsprojects.github.io/fantomas/), den Formatierer von F#. Ohne ihn ändert sich nichts, und eine Meldung bietet an, ihn zu installieren. Sie können ihn auch selbst für eine Projektmappe installieren, im Ordner der Projektmappe:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Um ihn in jeder Projektmappe zu haben, verwenden Sie stattdessen `dotnet tool install --global fantomas`. Ich habe den ersten Weg ausprobiert, aber nicht den zweiten und nicht die Schaltflächen der Meldung.

## F# Interactive {#interactive}

**Ansicht > F# Interactive** öffnet `dotnet fsi` im Bereich **Terminal**. Markieren Sie Code in einer F#-Datei und drücken Sie Alt+Enter, um ihn dort auszuführen. [C# und F# Interactive](interactive.md) enthält die Einzelheiten.

F# Interactive kennt Ihr Projekt nicht. Laden Sie zuerst, was Sie brauchen:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Skripte {#scripts}

Eine `.fsx`-Datei hat Vervollständigung, Hover und Fehlermarkierungen, auch außerhalb eines Projekts, und Alt+Enter sendet ihre Zeilen an F# Interactive. F5 startet sie nicht: Der Bereich **Fehlerliste** sagt, dass einzelne Dateien nicht unterstützt werden. Um das ganze Skript auszuführen, verwenden Sie den Bereich **Terminal**:

```bash
dotnet fsi script.fsx
```

In einem Skript können Sie nicht an einem Haltepunkt anhalten. Legen Sie den Code dafür in ein Konsolenprojekt. C# hat hier mehr: siehe [C#-Dateibasierte Apps](projects.md#file-based-apps).

## Testen {#test}

Der Bereich **Unit-Tests** funktioniert mit F# wie mit C#, wenn das Testprojekt [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform) verwendet. Wählen Sie für ein neues Projekt **xUnit Test Project** und in dessen Optionen xUnit **v3**. Tests sind Funktionen eines Moduls oder Member einer Klasse, und der Bereich zeigt Namen wie diesen so, wie Sie sie geschrieben haben:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Geben Sie dem Modul einen anderen Namen als dem Projekt. Bei xUnit v3 bricht ein Modul `Tests` in einem Projekt `Tests` den Build mit dem Fehler FS0247 ab.

## Debuggen {#debug}

[Debuggen](debugging.md) funktioniert wie in C#: Haltepunkte, Funktionshaltepunkte, Protokollmeldungen, Einzelschritte, die Aufrufliste, das Ändern einer Variablen und Ausnahmen. Lokale Variablen zeigen F#-Werte so, wie F# sie schreibt, zum Beispiel:

| Wert | Angezeigt als |
|---|---|
| Ein Record | `{ Name = "Ada" Age = 36 }`, mit seinen Feldern darunter |
| Ein Fall einer Union | `Circle 1.0` |
| Eine Option | `Some(Circle 1.0)` |
| Eine Liste | `Length = 2` |

Nach dem Verlassen einer Funktion sehen Sie auch den Wert, den sie zurückgegeben hat.

### Ausdrücke in C# schreiben {#expressions}

**Überwachen**, **Schnellüberwachung**, **Konsole** und die Bedingungen von Haltepunkten lesen C#, nicht F#. Drei Operatoren sind die von F#, während das Programm in F#-Code angehalten ist:

| Operator | Bedeutung |
|---|---|
| `n = 2` | Vergleicht, wie in F#. `n == 2` funktioniert auch |
| `n <> 2` | Ungleich. `n != 2` funktioniert auch |
| `n <- 2` | Gibt `n` den Wert 2 |

Schreiben Sie alles andere in C#:

| Anstelle von F# | Schreiben Sie |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` oder <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Weitere Einschränkungen {#debug-limits}

- In einem `async`-Block sehen Sie nur die Werte, die der Rest des Blocks noch verwendet. In einem `task`-Block schauen Sie in **Lokale Variablen** unter `this` nach, oder geben Sie den Namen in **Überwachen** ein.
- Die Werte am Ende jeder Zeile, die C# zeigt, während das Programm angehalten ist, fehlen in F#.

## Analyzer {#analyzers}

Der Editor markiert unnötige Klammern und Code, den `#if` auslässt. F#-Analyzer aus Paketen, etwa mit dem FSharp.Analyzers SDK erstellte, lädt er nicht, und er hat keine Option, um weitere eigene Prüfungen einzuschalten. Sie können das Werkzeug `fsharp-analyzers` weiterhin im Bereich **Terminal** oder in Ihrem Build ausführen; ich habe es nicht ausprobiert.

## Typanbieter {#type-providers}

Sowohl der Compiler als auch der Sprachserver laden einen Typanbieter, auf den ein Projekt verweist. Ich habe keinen echten wie FSharp.Data ausprobiert, kann also nicht sagen, wie gut die Vervollständigung damit funktioniert. Ein Typanbieter führt während des Bearbeitens Code des Pakets aus. Öffnen Sie ein solches Projekt nur, wenn Sie [ihm vertrauen](workspace-trust.md).

## Was ausprobiert wurde {#what-was-tried}

Unter macOS mit Apple Silicon und .NET SDK 11, mit dem Sprachserver und dem Debugger einer Testversion von 6.0.0, aber außerhalb des IDE-Fensters: alle Teile dieser Seite zu Bearbeitung, C#-Projekt, Formatierung, Debuggen und Ausdrücken, mit einer Konsolen-App aus drei Dateien und einer C#-Bibliothek, sowie ein Lauf eines xUnit v3-Testprojekts. Die eigenen Tests des Projekts decken die Reihenfolge der Dateien, die Namen der Tests, den Weg von F# zu C#- und Visual Basic-Dateien, die Tasten, die einen Eintrag der Vervollständigungsliste übernehmen, und das Senden von Code an F# Interactive mit .NET 10 und 11 ab.

Im Fenster der IDE unter Ubuntu, mit Tastatur und Maus: Vervollständigung, Hover, Hinweise und Fehlermarkierungen in einem Projekt und in einem Skript, die `open`-Zeile aus der Glühbirne, **Gehe zu Definition** in F# und in eine C#-Datei, Verweise suchen, Umbenennen, Verschieben einer Datei, die Meldung zu Fantomas, das Senden einer Zeile an F# Interactive, ein Haltepunkt, lokale Variablen, die Vergleiche in **Überwachen**, der Einzelschritt in C# und ein Lauf von xUnit v3-Tests, auch mit dem Debugger. Die anderen Einträge der Glühbirne, die Dateien aus **Hinzufügen > Neues Element**, die grauen Namen, die zusätzliche Stufe nach Enter und `<-` sind neuer als der Lauf unter macOS und wurden nicht im Fenster ausprobiert. Die letzten beiden sind durch Tests abgedeckt.
