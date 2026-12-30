<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Arbeta med flera projekt

Lägg kod i ett eget bibliotek och använd den från ditt program.

Det här är genomgången **Arbeta med flera projekt** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa ett program {#create}

Välj "Console App", ange ett namn och skapa lösningen.

Knapp i IDE:n: **Ny lösning**

## 2. Lägg till ett klassbibliotek {#library}

Högerklicka på lösningen i panelen "Projekt" och välj "Lägg till > Nytt projekt". Välj "Class Library" och ge det namnet Greetings. Dess .NET-version får inte vara nyare än programmets.

Markera sedan steget som klart.

## 3. Skriv en klass i det {#class}

Öppna filen Class1.cs (Class1.vb) i Greetings och ersätt texten med de här raderna:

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

public gör klassen synlig för andra projekt.

Markera sedan steget som klart.

## 4. Lägg till en referens {#reference}

Högerklicka på programmets projekt och välj "Lägg till referens". Markera kryssrutan för Greetings på fliken "Projekt" och välj "Lägg till".

Markera sedan steget som klart.

## 5. Använd biblioteket {#use}

Ersätt texten i Program.cs (Program.vb) med de här raderna:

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

Markera sedan steget som klart.

## 6. Kör programmet {#run}

Tryck på F5. OpenDevelop bygger Greetings först, eftersom programmet refererar till det, och startar sedan programmet. Om du vill starta ett annat projekt högerklickar du på det och väljer "Ange som uppstartsprojekt".

Knapp i IDE:n: **Starta felsökning**

## Läs mer {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projekt och lösningar](../projects.md)
