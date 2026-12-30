<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Prova C# direkt

Kör enstaka rader C# utan projekt och skicka kod från en fil.

Det här är genomgången **Prova C# direkt** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Öppna C# Interactive {#open}

C# Interactive öppnas i panelen "Terminal" och kör varje rad allteftersom du matar in den.

Knapp i IDE:n: **C# Interactive**

## 2. Titta på värden {#values}

Skriv in de här raderna och tryck på Retur efter var och en:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

Den andra raden visar 55. Utan semikolon på slutet visar C# Interactive radens värde.

Markera sedan steget som klart.

## 3. Skriv en funktion {#function}

Skriv in de här raderna. En inmatning som inte är fullständig fortsätter på nästa rad:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

Den sista raden visar "cba". Det du definierar finns kvar för de följande raderna.

Markera sedan steget som klart.

## 4. Skicka kod från en fil {#send}

Öppna en C#-fil, markera några rader och tryck på Alt+Retur. C# Interactive kör dem. Det känner varken till de andra filerna i projektet eller dess paket.

Markera sedan steget som klart.

## 5. Lär dig kommandona {#commands}

\#help listar kommandona, #reset glömmer allt, Tabb kompletterar ett namn, Alt+Uppil hämtar tillbaka en tidigare inmatning och Ctrl+C stoppar kod som körs för länge.

Markera sedan steget som klart.

## Läs mer {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
