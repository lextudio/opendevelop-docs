<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Titta in i kod utan källkoden

Läs hur ett bibliotek fungerar och stega in i det med felsökaren.

Det här är genomgången **Titta in i kod utan källkoden** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa ett program {#create}

Skapa ett konsolprogram och ersätt texten i Program.cs (Program.vb) med de här raderna:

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

## 2. Öppna koden i ett bibliotek {#open}

Håll ned Ctrl och klicka på Join. OpenDevelop gör om det kompilerade .NET-biblioteket till C# igen och öppnar metoden. Fliken har ett lås: du kan läsa koden men inte ändra den. Biblioteket är stort, så första gången tar det en stund.

Markera sedan steget som klart.

## 3. Se dig omkring i det {#browse}

Panelen "Projekt" visar biblioteket som ett skrivskyddat projekt med dess namnrymder och typer. "Gå till definition" och "Hitta referenser" fungerar i det precis som i din egen kod. Högerklicka på en metod och välj "Visa IL" för att se vad datorn kör.

Markera sedan steget som klart.

## 4. Tillåt stegning in i bibliotek {#justmycode}

Öppna "Verktyg > Inställningar > Felsökning" och stäng av alternativet Använd funktionen "Just My Code" vid stegning. Det håller felsökaren kvar i din egen kod, så slå på det igen efteråt.

Markera sedan steget som klart.

## 5. Stega in i biblioteket {#step}

Klicka i marginalen till vänster om raden med Join för att sätta en brytpunkt och tryck på F5. När programmet stannar går F11 in i biblioteket och Skift+F11 går ut igen. Det första steget in i ett bibliotek kan ta en minut eller mer.

## 6. Öppna valfri .NET-fil {#assembly}

Välj en .dll, en .exe eller ett NuGet-paket. Ingen lösning behövs. "Spara som C#-projekt" på snabbmenyn skriver all kod till en mapp.

Knapp i IDE:n: **Öppna en sammansättning**

## Läs mer {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Felsökning](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
