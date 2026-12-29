<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Mit mehreren Projekten arbeiten

Legen Sie Code in einer eigenen Bibliothek ab und verwenden Sie ihn in Ihrem Programm.

Dies ist die Einführung **Mit mehreren Projekten arbeiten** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein Programm erstellen {#create}

Wählen Sie „Konsolen-App“ (Console App), geben Sie einen Namen ein und erstellen Sie die Projektmappe.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Eine Klassenbibliothek hinzufügen {#library}

Klicken Sie im Bereich „Projekte“ mit der rechten Maustaste auf die Projektmappe und wählen Sie Hinzufügen > Neues Projekt. Wählen Sie „Klassenbibliothek“ (Class Library) und nennen Sie das Projekt Greetings. Seine .NET-Version darf nicht neuer sein als die des Programms.

Markieren Sie diesen Schritt dann als erledigt.

## 3. Eine Klasse darin schreiben {#class}

Öffnen Sie die Datei Class1.cs (Class1.vb) von Greetings und ersetzen Sie den Text durch diese Zeilen:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public macht die Klasse für andere Projekte sichtbar.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Einen Verweis hinzufügen {#reference}

Klicken Sie mit der rechten Maustaste auf das Projekt Ihres Programms und wählen Sie „Verweis hinzufügen“. Aktivieren Sie auf der Registerkarte „Projekte“ das Kontrollkästchen von Greetings und wählen Sie „Hinzufügen“.

Markieren Sie diesen Schritt dann als erledigt.

## 5. Die Bibliothek verwenden {#use}

Ersetzen Sie den Text von Program.cs (Program.vb) durch diese Zeilen:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Markieren Sie diesen Schritt dann als erledigt.

## 6. Das Programm ausführen {#run}

Drücken Sie F5. OpenDevelop erstellt zuerst Greetings, weil das Programm darauf verweist, und startet dann das Programm. Um ein anderes Projekt zu starten, klicken Sie mit der rechten Maustaste darauf und wählen Sie „Als Startprojekt festlegen“.

Schaltfläche in der IDE: **Debuggen starten**

## Mehr dazu {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projekte und Projektmappen](../projects.md)
