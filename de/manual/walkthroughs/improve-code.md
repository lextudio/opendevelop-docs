<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Code lesen und verbessern

Finden Sie sich im Code zurecht, benennen Sie eine Methode überall um und lassen Sie den Editor Code für Sie ändern.

Dies ist die Einführung **Code lesen und verbessern** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben.

## 1. Ein Programm erstellen {#create}

Erstellen Sie ein Konsolenprogramm in C# und ersetzen Sie den Text von Program.cs durch diese Zeilen:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Zur Definition gehen {#definition}

Halten Sie Strg gedrückt und klicken Sie in der Zeile, die mit Console beginnt, auf Sum. Die Einfügemarke springt zur Methode. Strg+Eingabetaste tut dasselbe.

Markieren Sie diesen Schritt dann als erledigt.

## 3. Finden, wo etwas verwendet wird {#references}

Setzen Sie die Einfügemarke auf items und drücken Sie F12. Der Bereich „Suchergebnisse“ listet jede Verwendung in der Projektmappe auf. Ein Doppelklick führt dorthin.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Eine Methode umbenennen {#rename}

Setzen Sie die Einfügemarke auf Sum, drücken Sie Strg+R und geben Sie Total ein. Der Aufruf ändert sich ebenfalls, in jeder Datei der Projektmappe.

Markieren Sie diesen Schritt dann als erledigt.

## 5. Die Glühbirne verwenden {#bulb}

Setzen Sie die Einfügemarke auf foreach. Eine Glühbirne erscheint; klicken Sie darauf, um zu sehen, was der Editor für Sie ändern kann, zum Beispiel die Schleife in eine for-Schleife umwandeln. Strg+Z macht die Änderung rückgängig.

Markieren Sie diesen Schritt dann als erledigt.

## 6. Aufräumen {#format}

Entfernen Sie einige Leerzeichen am Anfang von Zeilen und drücken Sie Strg+Umschalt+I. Der Editor setzt sie wieder ein. Unter Extras > Optionen > Text-Editor > Verhalten können Sie festlegen, dass dies bei jedem Speichern geschieht.

Markieren Sie diesen Schritt dann als erledigt.

## Mehr dazu {#read-more}

- [Editing code](../../../manual/editor.md)
