<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Visual Basic lernen

Schreiben Sie ein kleines Programm, beobachten Sie es bei der Arbeit und geben Sie dem nächsten ein Fenster.

Dies ist die Einführung **Visual Basic lernen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben.

## 1. Ein Konsolenprogramm anlegen {#create}

Wählen Sie „Konsolen-App“ (Console App), stellen Sie die Sprache auf VB, geben Sie einen Namen ein und erstellen Sie die Projektmappe.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Die ersten Zeilen schreiben {#write}

Öffnen Sie Program.vb im Bereich „Projekte“ und ersetzen Sie den Text durch diese Zeilen:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Das Programm ausführen {#run}

Drücken Sie F5. Das Programm fragt im Bereich „Terminal“ nach Ihrem Namen. Klicken Sie dort hinein, geben Sie Ihren Namen ein und drücken Sie die Eingabetaste.

Schaltfläche in der IDE: **Debuggen starten**

## 4. Etwas wiederholen {#loop}

Fügen Sie über End Sub eine Schleife ein und drücken Sie wieder F5:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Ändern Sie die 3 in eine andere Zahl und sehen Sie, was passiert. Markieren Sie diesen Schritt dann als erledigt.

## 5. Dem Programm bei der Arbeit zusehen {#breakpoint}

Klicken Sie in den Rand links neben der Zeile in der Schleife, um einen Haltepunkt zu setzen, und drücken Sie F5. Das Programm hält dort an. Zeigen Sie auf i oder name, um den Wert zu sehen, und drücken Sie F5, um fortzufahren.

## 6. Ein Programm mit einem Fenster erstellen {#window}

Beenden Sie das Programm mit Umschalt+F5. Erstellen Sie dann eine weitere Projektmappe: Wählen Sie „OpenAvalon Windows Forms App“ und die Sprache VB. Es läuft unter Windows, macOS und Linux.

Schaltfläche in der IDE: **Neue Projektmappe**

## 7. Eine Schaltfläche etwas tun lassen {#button}

Öffnen Sie Form1.vb und ziehen Sie einen Button aus dem Bereich „Toolbox“ auf das Formular. Doppelklicken Sie darauf: Der Editor öffnet die Methode für den Klick. Schreiben Sie diese Zeile über End Sub, drücken Sie F5 und klicken Sie auf Ihre Schaltfläche:

```vb
        MessageBox.Show("Hello!")
```

## 8. Weiterlernen {#more}

Das Handbuch enthält mehr über Visual Basic mit WPF und Windows Forms.

[Handbuch öffnen](../../../manual/vb-fsharp-desktop.md)

## Mehr dazu {#read-more}

- [Ihr erstes Projekt](../first-project.md)
