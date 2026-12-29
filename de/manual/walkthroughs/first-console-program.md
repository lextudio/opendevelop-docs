<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ihr erstes Konsolenprogramm

Schreiben Sie ein Spiel, in dem Sie eine Zahl raten, spielen Sie es und schauen Sie hinein.

Dies ist die Einführung **Ihr erstes Konsolenprogramm** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben.

## 1. Ein Konsolenprogramm anlegen {#create}

Wählen Sie „Konsolen-App“ (Console App), geben Sie einen Namen ein und erstellen Sie die Projektmappe.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Das Spiel schreiben {#write}

Öffnen Sie Program.cs im Bereich „Projekte“ und ersetzen Sie den Text durch diese Zeilen:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Eine Zahl von 1 bis 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Zu klein" : guess > secret ? "Zu groß" : "Richtig!");
}
```

## 3. Das Programm ausführen {#run}

Drücken Sie F5. Das Programm fragt im Bereich „Terminal“ nach einer Zahl. Klicken Sie dort hinein, geben Sie eine Zahl ein und drücken Sie die Eingabetaste, bis es die richtige ist.

Schaltfläche in der IDE: **Debuggen starten**

## 4. An einem Haltepunkt anhalten {#breakpoint}

Klicken Sie in den Rand links neben der Zeile mit int.TryParse, um einen Haltepunkt zu setzen, und drücken Sie F5. Das Programm hält in dieser Zeile an. Zeigen Sie auf secret, und Sie kennen die Zahl, bevor Sie raten. F5 setzt fort, F10 geht zur nächsten Zeile.

## Mehr dazu {#read-more}

- [Ihr erstes Projekt](../first-project.md)
- [Debuggen](../debugging.md)
