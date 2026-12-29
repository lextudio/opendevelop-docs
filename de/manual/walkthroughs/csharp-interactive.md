<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# C# sofort ausprobieren

Führen Sie einzelne Zeilen C# ohne Projekt aus und senden Sie Code aus einer Datei.

Dies ist die Einführung **C# sofort ausprobieren** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. C# Interactive öffnen {#open}

C# Interactive wird im Bereich „Terminal“ geöffnet und führt jede Zeile gleich bei der Eingabe aus.

Schaltfläche in der IDE: **C# Interactive**

## 2. Werte ansehen {#values}

Geben Sie diese Zeilen ein und drücken Sie nach jeder die Eingabetaste:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

Die zweite Zeile zeigt 55. Ohne Semikolon am Ende zeigt C# Interactive den Wert der Zeile an.

Markieren Sie diesen Schritt dann als erledigt.

## 3. Eine Funktion schreiben {#function}

Geben Sie diese Zeilen ein. Eine unvollständige Eingabe geht in der nächsten Zeile weiter:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

Die letzte Zeile zeigt "cba". Was Sie definieren, bleibt für die nächsten Zeilen erhalten.

Markieren Sie diesen Schritt dann als erledigt.

## 4. Code aus einer Datei senden {#send}

Öffnen Sie eine C#-Datei, markieren Sie einige Zeilen und drücken Sie Alt+Eingabetaste. C# Interactive führt sie aus. Es kennt weder die anderen Dateien des Projekts noch dessen Pakete.

Markieren Sie diesen Schritt dann als erledigt.

## 5. Die Befehle kennenlernen {#commands}

\#help listet die Befehle auf, #reset vergisst alles, Tab vervollständigt einen Namen, Alt+Nach-oben holt eine frühere Eingabe zurück, und Strg+C stoppt Code, der zu lange läuft.

Markieren Sie diesen Schritt dann als erledigt.

## Mehr dazu {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
