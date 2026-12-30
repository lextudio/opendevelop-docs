<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Lær C#

Skriv et lite program, kjør det og følg det trinn for trinn.

Dette er gjennomgangen **Lær C#** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort.

## 1. Opprett et konsollprogram {#create}

Velg "Console App", skriv inn et navn og opprett løsningen.

Knapp i IDE-en: **Ny løsning**

## 2. Skriv de første linjene {#write}

Åpne Program.cs fra panelet "Prosjekter" og erstatt teksten med disse linjene:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Kjør programmet {#run}

Trykk på F5. Programmet spør etter navnet ditt i panelet "Terminal". Klikk der, skriv navnet ditt og trykk på Enter.

Knapp i IDE-en: **Start feilsøking**

## 4. Gjenta noe {#loop}

Legg til en løkke på slutten og trykk på F5 igjen:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Endre 3 til et annet tall og se hva som skjer. Merk deretter trinnet som fullført.

## 5. Se programmet i arbeid {#breakpoint}

Klikk i margen til venstre for linjen i løkken for å sette et bruddpunkt, og trykk på F5. Programmet stopper der. Pek på i eller name for å se verdien, og trykk på F5 for å fortsette.

## 6. Lær mer {#more}

Microsofts omvisning i C# forklarer språket trinn for trinn. Du kan prøve eksemplene i dette prosjektet.

[Åpne omvisningen i C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Les mer {#read-more}

- [Ditt første prosjekt](../first-project.md)
- [Feilsøking](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
