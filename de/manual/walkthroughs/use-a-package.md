<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ein NuGet-Paket verwenden

Finden Sie eine Bibliothek, die andere geschrieben haben, fügen Sie sie Ihrem Programm hinzu und verwenden Sie sie.

Dies ist die Einführung **Ein NuGet-Paket verwenden** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben.

## 1. Ein Programm erstellen {#create}

Wählen Sie Datei > Neu > Projektmappe. Wählen Sie im Fenster „Konsolen-App“ (Console App), geben Sie einen Namen ein und erstellen Sie die Projektmappe.

## 2. Ein Paket hinzufügen {#add}

Suchen Sie auf der Registerkarte „Verfügbar“ nach Humanizer.Core und wählen Sie die Zeile „Humanizer Locale (en)“ aus. Rechts sehen Sie die ID Humanizer.Core, wer das Paket geschrieben hat und welche Lizenz es hat. Wählen Sie in der Zeile „Hinzufügen“.

Schaltfläche in der IDE: **Pakete verwalten**

## 3. Sehen, was sich geändert hat {#look}

Klicken Sie mit der rechten Maustaste auf das Projekt und wählen Sie „Projektdatei bearbeiten“. Eine Zeile mit PackageReference nennt das Paket und seine Version. Jeder, der das Projekt erstellt, erhält dasselbe Paket.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Das Paket verwenden {#use}

Ersetzen Sie den Text von Program.cs (Program.vb) durch diese Zeilen:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Markieren Sie diesen Schritt dann als erledigt.

## 5. Das Programm ausführen {#run}

Drücken Sie F5. Das Programm gibt "3 hours ago" und "5 cases" aus.

## 6. Das Paket aktuell halten {#update}

„Pakete verwalten“ führt die Pakete des Projekts auf der Registerkarte „Installiert“ auf; dort können Sie eines entfernen. Die Registerkarte „Updates“ zeigt neuere Versionen.

Markieren Sie diesen Schritt dann als erledigt.

## Mehr dazu {#read-more}

- [NuGet packages](../../../manual/packages.md)
