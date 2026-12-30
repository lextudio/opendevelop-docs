<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Arbeid med flere prosjekter

Legg kode i et eget bibliotek og bruk den fra programmet ditt.

Dette er gjennomgangen **Arbeid med flere prosjekter** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett et program {#create}

Velg "Console App", skriv inn et navn og opprett løsningen.

Knapp i IDE-en: **Ny løsning**

## 2. Legg til et klassebibliotek {#library}

Høyreklikk på løsningen i panelet "Prosjekter" og velg "Legg til > Nytt prosjekt". Velg "Class Library" og kall det Greetings. Det kan ikke ha en nyere .NET-versjon enn programmet.

Merk deretter trinnet som fullført.

## 3. Skriv en klasse i det {#class}

Åpne filen Class1.cs (Class1.vb) i Greetings og erstatt teksten med disse linjene:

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

public gjør klassen synlig for andre prosjekter.

Merk deretter trinnet som fullført.

## 4. Legg til en referanse {#reference}

Høyreklikk på prosjektet til programmet ditt og velg "Legg til referanse". Merk av for Greetings på fanen "Prosjekter" og velg "Legg til".

Merk deretter trinnet som fullført.

## 5. Bruk biblioteket {#use}

Erstatt teksten i Program.cs (Program.vb) med disse linjene:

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

Merk deretter trinnet som fullført.

## 6. Kjør programmet {#run}

Trykk på F5. OpenDevelop bygger Greetings først, fordi programmet refererer til det, og starter deretter programmet. Hvis du vil starte et annet prosjekt, høyreklikker du på det og velger "Sett som oppstartsprosjekt".

Knapp i IDE-en: **Start feilsøking**

## Les mer {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Prosjekter og løsninger](../projects.md)
