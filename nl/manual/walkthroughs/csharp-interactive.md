<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# C# meteen proberen

Voer losse regels C# uit zonder project en verzend code uit een bestand.

Dit is de rondleiding **C# meteen proberen** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. C# Interactive openen {#open}

C# Interactive wordt geopend in het venster "Terminal" en voert elke regel uit zodra u die invoert.

Knop in de IDE: **C# Interactive**

## 2. Waarden bekijken {#values}

Voer deze regels in en druk na elke regel op Enter:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

De tweede regel toont 55. Zonder puntkomma aan het eind toont C# Interactive de waarde van de regel.

Markeer deze stap daarna als voltooid.

## 3. Een functie schrijven {#function}

Voer deze regels in. Invoer die nog niet compleet is, gaat door op de volgende regel:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

De laatste regel toont "cba". Wat u definieert, blijft beschikbaar voor de volgende regels.

Markeer deze stap daarna als voltooid.

## 4. Code uit een bestand verzenden {#send}

Open een C#-bestand, selecteer enkele regels en druk op Alt+Enter. C# Interactive voert ze uit. Het kent de andere bestanden en de pakketten van het project niet.

Markeer deze stap daarna als voltooid.

## 5. De opdrachten kennen {#commands}

\#help toont de opdrachten, #reset vergeet alles, Tab vult een naam aan, Alt+Up haalt eerdere invoer terug en Ctrl+C stopt code die te lang duurt.

Markeer deze stap daarna als voltooid.

## Meer lezen {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
