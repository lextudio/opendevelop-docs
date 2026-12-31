# C# und F# Interactive

Ein interaktives Fenster führt Code aus, während Sie ihn eingeben, ohne Projekt. Verwenden Sie es, um einen Ausdruck oder ein paar Zeilen einer Datei auszuprobieren. OpenDevelop hat **C# Interactive** und **F# Interactive**, beide im Bereich [**Terminal**](terminal.md).

Beide sind ab 6.0.0 Teil von OpenDevelop. Ältere Versionen haben kein C# Interactive, und ihr F# Interactive braucht `fsi.exe` des .NET Framework, funktioniert also nicht unter macOS und Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [C# sofort ausprobieren](walkthroughs/csharp-interactive.md), [F# lernen](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Eines öffnen {#open}

Wählen Sie **Ansicht > C# Interactive** oder **Ansicht > F# Interactive**. Es läuft mit dem unter **Extras > Optionen > .NET SDK** ausgewählten .NET SDK, siehe [.NET SDKs](dotnet-sdks.md). Es arbeitet im Ordner der geöffneten Projektmappe oder im geöffneten Ordner.

Dabei wird Code ausgeführt, daher startet es nicht, solange sich der Ordner im eingeschränkten Modus befindet. Siehe [Arbeitsbereichsvertrauen](workspace-trust.md).

## Code eingeben {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- Lassen Sie in C# das letzte Semikolon weg, um den Wert eines Ausdrucks zu sehen. Eine Zeile mit Semikolon zeigt nichts.
- Was Sie definieren, bleibt für die nächsten Eingaben verfügbar.
- Eine unvollständige Eingabe geht in der nächsten Zeile weiter, die mit einem Punkt beginnt. Sie wird ausgeführt, wenn sie vollständig ist.
- C# Interactive kennt die Namespaces eines neuen Konsolenprojekts, daher brauchen `List<int>` oder `File` kein `using`.
- In F# beenden Sie eine Eingabe mit `;;`.

## Code aus dem Editor senden {#send-code}

Markieren Sie Code in einer C#- oder F#-Datei und drücken Sie **Alt+Enter**, oder wählen Sie **An C# Interactive senden** oder **An F# Interactive senden** im Kontextmenü des Editors oder im Menü **Bearbeiten**. Auf einem Mac ist Alt die Optionstaste.

Ohne Auswahl sendet OpenDevelop die Zeile mit der Einfügemarke und bewegt die Einfügemarke zur nächsten Zeile, sodass Sie die Taste wiederholt drücken können, um eine Datei durchzugehen. Das Fenster öffnet sich, falls es noch nicht offen ist, und die Tastatur bleibt im Editor. Bei F# ergänzt OpenDevelop das `;;`.

C# Interactive kennt Ihr Projekt nicht: Es hat keine Verweise auf die eigenen Typen des Projekts oder dessen Pakete.

## Befehle von C# Interactive {#commands}

| Befehl oder Taste | Was er tut |
|---|---|
| `#help` | Listet die Befehle auf und zeigt den Ordner und die .NET-Version |
| `#reset` | Vergisst alles und beginnt neu |
| `#clear` | Leert den Bildschirm |
| `#r "path.dll"` | Fügt einen Verweis hinzu |
| `#load "file.csx"` | Führt eine Datei im Fenster aus |
| `#exit` | Beendet es |
| Tab | Vervollständigt einen Namen |
| Alt+Pfeil nach oben, Alt+Pfeil nach unten | Frühere und spätere Eingaben |
| Strg+C | Beendet den laufenden Code |

Wenn Code nach Strg+C nicht innerhalb von zwei Sekunden anhält, startet C# Interactive neu, und seine Variablen gehen verloren. Eine Endlosschleife tut das.

F# Interactive ist `dotnet fsi` des SDK. `#help;;` listet seine Befehle auf, und `#quit;;` beendet es. Senden Sie erneut Code, um ein neues zu starten.

Um an Haltepunkten anzuhalten, debuggen Sie stattdessen die Datei: siehe [C#-Dateibasierte Apps](projects.md#file-based-apps).

## Was ich ausprobiert habe {#what-i-tried}

Unter macOS mit Apple Silicon und .NET SDK 11, mit einer Testversion von 6.0.0: beide Fenster, Alt+Enter zeilenweise in beiden Sprachen, ein C#-Fehler und eine Ausnahme, `#help`, Strg+C in einer Endlosschleife und das erneute Starten von F# Interactive nach `#quit;;`. `#r`, `#load`, `#reset`, die Vervollständigung sowie Windows und Linux habe ich nicht ausprobiert.
