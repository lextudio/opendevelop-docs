<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# In Code ohne Quelltext hineinsehen

Lesen Sie, wie eine Bibliothek arbeitet, und springen Sie mit dem Debugger hinein.

Dies ist die Einführung **In Code ohne Quelltext hineinsehen** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Ein Programm erstellen {#create}

Erstellen Sie ein Konsolenprogramm und ersetzen Sie den Text von Program.cs (Program.vb) durch diese Zeilen:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Den Code einer Bibliothek öffnen {#open}

Halten Sie Strg gedrückt und klicken Sie auf Join. OpenDevelop wandelt die kompilierte Bibliothek von .NET in C# zurück und öffnet die Methode. Die Registerkarte hat ein Schloss: Sie können diesen Code lesen, aber nicht ändern. Die Bibliothek ist groß, daher dauert es beim ersten Mal eine Weile.

Markieren Sie diesen Schritt dann als erledigt.

## 3. Sich darin umsehen {#browse}

Der Bereich „Projekte“ zeigt die Bibliothek als schreibgeschütztes Projekt mit ihren Namespaces und Typen. „Gehe zu Definition“ und „Finde Referenzen“ funktionieren darin wie in Ihrem eigenen Code. Klicken Sie mit der rechten Maustaste auf eine Methode und wählen Sie „IL anzeigen“, um zu sehen, was der Computer ausführt.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Schritte in Bibliotheken erlauben {#justmycode}

Öffnen Sie Extras > Optionen > Debugger und deaktivieren Sie „"Nur eigenen Code"-Feature aktivieren“. Die Option hält den Debugger in Ihrem eigenen Code; schalten Sie sie danach also wieder ein.

Markieren Sie diesen Schritt dann als erledigt.

## 5. In die Bibliothek springen {#step}

Klicken Sie in den Rand links neben der Zeile mit Join, um einen Haltepunkt zu setzen, und drücken Sie F5. Wenn das Programm anhält, geht F11 in die Bibliothek hinein, und Umschalt+F11 kommt wieder heraus. Der erste Schritt in eine Bibliothek kann eine Minute oder länger dauern.

## 6. Eine beliebige .NET-Datei öffnen {#assembly}

Wählen Sie eine .dll, eine .exe oder ein NuGet-Paket. Eine Projektmappe ist nicht nötig. „Als C#-Projekt speichern“ im Kontextmenü schreibt den gesamten Code in einen Ordner.

Schaltfläche in der IDE: **Assembly öffnen**

## Mehr dazu {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Debuggen](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
