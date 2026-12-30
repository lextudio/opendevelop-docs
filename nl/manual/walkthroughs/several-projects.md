<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Werken met meerdere projecten

Zet code in een eigen bibliotheek en gebruik die vanuit uw programma.

Dit is de rondleiding **Werken met meerdere projecten** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een programma maken {#create}

Kies "Console App", voer een naam in en maak de oplossing.

Knop in de IDE: **Nieuwe oplossing**

## 2. Een klassenbibliotheek toevoegen {#library}

Klik in het venster "Projecten" met de rechtermuisknop op de oplossing en kies "Toevoegen > Nieuw project". Kies "Class Library" en noem de bibliotheek Greetings. De .NET-versie ervan mag niet nieuwer zijn dan die van het programma.

Markeer deze stap daarna als voltooid.

## 3. Er een klasse in schrijven {#class}

Open het bestand Class1.cs (Class1.vb) van Greetings en vervang de tekst door deze regels:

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

public maakt de klasse zichtbaar voor andere projecten.

Markeer deze stap daarna als voltooid.

## 4. Een verwijzing toevoegen {#reference}

Klik met de rechtermuisknop op het project van uw programma en kies "Verwijzing toevoegen". Schakel op het tabblad "Projecten" het selectievakje van Greetings in en kies "Toevoegen".

Markeer deze stap daarna als voltooid.

## 5. De bibliotheek gebruiken {#use}

Vervang de tekst van Program.cs (Program.vb) door deze regels:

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

Markeer deze stap daarna als voltooid.

## 6. Het programma uitvoeren {#run}

Druk op F5. OpenDevelop bouwt eerst Greetings, omdat het programma ernaar verwijst, en start daarna het programma. Wilt u een ander project starten, klik er dan met de rechtermuisknop op en kies "Als startproject instellen".

Knop in de IDE: **Foutopsporing starten**

## Meer lezen {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projecten en oplossingen](../projects.md)
