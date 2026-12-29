<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# C# in einer einzigen Datei

Ein Programm ohne Projekt schreiben, ausführen und debuggen.

Dies ist die Einführung **C# in einer einzigen Datei** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Datei erstellen {#create}

Wählen Sie „C# File-Based App“ und speichern Sie die Datei als hello.cs in einem leeren Ordner.

Schaltfläche in der IDE: **Neue Datei**

## 2. Programm schreiben {#write}

Ersetzen Sie den Text der Datei durch diese Zeilen und speichern Sie sie:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Ausführen {#run}

Klicken Sie mit der rechten Maustaste in den Editor und wählen Sie „Dateibasierte App ausführen“, oder verwenden Sie diese Schaltfläche. Die Ausgabe erscheint im Bereich „Terminal“.

Schaltfläche in der IDE: **Dateibasierte App ausführen**

## 4. An einem Haltepunkt anhalten {#breakpoint}

Klicken Sie in den Rand links neben der Zeile mit Console.WriteLine, um einen Haltepunkt zu setzen, und starten Sie dann den Debugger mit dieser Schaltfläche. Wenn das Programm anhält, sehen Sie sich i und name im Bereich „Lokale Variablen“ (Ansicht > Debug > Lokale Variablen) an. F10 geht zur nächsten Zeile, F5 setzt fort.

Schaltfläche in der IDE: **Dateibasierte App debuggen**

## 5. Ein Argument übergeben {#arguments}

Wählen Sie Debuggen > Starteinstellungen der dateibasierten App. Legen Sie in der geöffneten Datei die Argumente fest, speichern Sie sie und führen Sie das Programm erneut aus:

```json
"commandLineArgs": "Ada"
```

## 6. Ein NuGet-Paket verwenden {#package}

Setzen Sie diese zwei Zeilen an den Anfang von hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Fügen Sie diese Zeile am Ende hinzu und führen Sie das Programm erneut aus:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. In ein Projekt umwandeln {#convert}

Wenn das Programm aus einer Datei herauswächst, schreibt diese Schaltfläche ein Projekt in einen Ordner daneben. Ihre Datei bleibt, wie sie ist.

Schaltfläche in der IDE: **Dateibasierte App in Projekt konvertieren**

## Mehr dazu {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projekte und Projektmappen](../projects.md#file-based-apps)
