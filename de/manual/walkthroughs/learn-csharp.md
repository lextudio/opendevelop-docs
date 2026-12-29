<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# C# lernen

Schreiben Sie ein kleines Programm, führen Sie es aus und verfolgen Sie es Schritt für Schritt.

Dies ist die Einführung **C# lernen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben.

## 1. Ein Konsolenprogramm anlegen {#create}

Wählen Sie „Konsolen-App“ (Console App), geben Sie einen Namen ein und erstellen Sie die Projektmappe.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Die ersten Zeilen schreiben {#write}

Öffnen Sie Program.cs im Bereich „Projekte“ und ersetzen Sie den Text durch diese Zeilen:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Das Programm ausführen {#run}

Drücken Sie F5. Das Programm fragt im Bereich „Terminal“ nach Ihrem Namen. Klicken Sie dort hinein, geben Sie Ihren Namen ein und drücken Sie die Eingabetaste.

Schaltfläche in der IDE: **Debuggen starten**

## 4. Etwas wiederholen {#loop}

Fügen Sie am Ende eine Schleife hinzu und drücken Sie wieder F5:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Ändern Sie die 3 in eine andere Zahl und sehen Sie, was passiert. Markieren Sie diesen Schritt dann als erledigt.

## 5. Dem Programm bei der Arbeit zusehen {#breakpoint}

Klicken Sie in den Rand links neben der Zeile in der Schleife, um einen Haltepunkt zu setzen, und drücken Sie F5. Das Programm hält dort an. Zeigen Sie auf i oder name, um den Wert zu sehen, und drücken Sie F5, um fortzufahren.

## 6. Weiterlernen {#more}

Die Tour durch C# von Microsoft erklärt die Sprache Schritt für Schritt. Die Beispiele können Sie in diesem Projekt ausprobieren.

[Tour durch C# öffnen](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Mehr dazu {#read-more}

- [Ihr erstes Projekt](../first-project.md)
- [Debuggen](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
