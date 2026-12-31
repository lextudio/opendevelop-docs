---
title: 'Eine einzelne C#-Datei ohne Projekt ausführen und debuggen'
description: Öffnen Sie eine .cs-Datei, drücken Sie F5, und sie läuft mit Haltepunkten. Kein Projekt nötig. Mit den Fenstern C# Interactive und F# Interactive, unter Windows, macOS und Linux.
---

# C#-Dateien ohne Projekt

Für ein kleines Werkzeug oder einen schnellen Test brauchen Sie weder Projektmappe noch Projekt. Öffnen Sie eine `.cs`-Datei in OpenDevelop und drücken Sie F5. Das Programm startet und hält an Ihren Haltepunkten.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Diese Seite betrifft 6.0.0 und neuer.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [C# in einer einzigen Datei](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Eine Datei ausführen und debuggen {#run}

Öffnen Sie den Ordner der Datei und dann die Datei.

| Dazu | Drücken Sie |
|---|---|
| Die Datei debuggen, mit Haltepunkten und Variablen | F5 |
| Sie im Bereich **Terminal** ausführen | Strg+F5 (unter macOS Alt+F5) |

Die Datei braucht Anweisungen auf oberster Ebene oder eine statische Methode `Main`, und in ihrem Ordner oder einem übergeordneten darf kein C#-Projekt liegen. Sie läuft so, wie `dotnet run` eine Datei ausführt, daher brauchen Sie das .NET SDK 10 oder neuer.

### Argumente übergeben {#arguments}

Wählen Sie **Debuggen > Starteinstellungen der dateibasierten App**. OpenDevelop schreibt eine Datei neben Ihr Programm, etwa `hello.run.json` für `hello.cs`, und öffnet sie. Tragen Sie die Argumente in `commandLineArgs` ein. Sowohl F5 als auch Strg+F5 verwenden sie, und `dotnet run` ebenso.

### Ohne Ordner {#no-folder}

Ohne geöffneten Ordner oder bei geöffneter Projektmappe klicken Sie mit der rechten Maustaste in den Editor und wählen **Dateibasierte App debuggen** oder **Dateibasierte App ausführen**.

## Ein paar Zeilen ausprobieren {#interactive}

**Ansicht > C# Interactive** und **Ansicht > F# Interactive** öffnen ein Fenster, das Code ausführt, während Sie ihn eingeben. Sie können auch in Ihrer Datei bleiben: Drücken Sie **Alt+Enter**, und die Zeile mit der Einfügemarke wird in dem Fenster ausgeführt. Drücken Sie es erneut für die nächste Zeile.

```text
> var a = 20;
> a + 1
21
```

[C# und F# Interactive](../manual/interactive.md) enthält die Befehle.

## Was Sie wann verwenden {#choose}

| Sie möchten | Verwenden Sie |
|---|---|
| Einen Ausdruck oder ein paar Zeilen ausprobieren | C# oder F# Interactive |
| Ein kleines Programm schreiben und an Haltepunkten anhalten | Eine `.cs`-Datei und F5 |
| Mit mehreren Dateien, Tests oder einer Benutzeroberfläche arbeiten | [Ein Projekt](../manual/first-project.md) |

Wenn eine Datei zu groß für sich selbst wird, wählen Sie **Erstellen > Dateibasierte App in Projekt konvertieren**. OpenDevelop schreibt ein Projekt in einen Ordner neben der Datei und behält die Datei.

## Gut zu wissen {#good-to-know}

- C# Interactive kennt weder Ihr Projekt noch dessen Pakete.
- F# hat das interaktive Fenster, aber eine einzelne F#-Datei startet nicht mit F5.
- Ich habe das Programm oben mit einem Haltepunkt und einem Argument sowie beide interaktiven Fenster unter macOS mit Apple Silicon über die Automatisierung der IDE ausprobiert. Windows und Linux habe ich nicht ausprobiert.

[C#-Dateibasierte Apps](../manual/projects.md#file-based-apps) im Handbuch enthält die Einzelheiten. Weiter: [OpenDevelop installieren](../manual/installation.md).
