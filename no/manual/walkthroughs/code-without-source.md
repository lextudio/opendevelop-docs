<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Se inn i kode uten kildekoden

Les hvordan et bibliotek virker, og gå inn i det med feilsøkeren.

Dette er gjennomgangen **Se inn i kode uten kildekoden** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett et program {#create}

Opprett et konsollprogram og erstatt teksten i Program.cs (Program.vb) med disse linjene:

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

## 2. Åpne koden til et bibliotek {#open}

Hold nede Ctrl og klikk på Join. OpenDevelop gjør det kompilerte biblioteket i .NET om til C# igjen og åpner metoden. Fanen har en lås: du kan lese denne koden, men ikke endre den. Biblioteket er stort, så første gang tar det litt tid.

Merk deretter trinnet som fullført.

## 3. Se deg rundt i det {#browse}

Panelet "Prosjekter" viser biblioteket som et skrivebeskyttet prosjekt med navnerom og typer. "Gå til definisjon" og "Finn referanser" virker der som i din egen kode. Høyreklikk på en metode og velg "Vis IL" for å se hva datamaskinen kjører.

Merk deretter trinnet som fullført.

## 4. Tillat steg inn i biblioteker {#justmycode}

Åpne "Verktøy > Alternativer > Feilsøking" og slå av "Bruk 'Kun min kode' for stegvis gjennomgang". Dette valget holder feilsøkeren i din egen kode, så slå det på igjen etterpå.

Merk deretter trinnet som fullført.

## 5. Gå inn i biblioteket {#step}

Klikk i margen til venstre for linjen med Join for å sette et bruddpunkt, og trykk på F5. Når programmet stopper, går F11 inn i biblioteket, og Shift+F11 går ut igjen. Det første steget inn i et bibliotek kan ta et minutt eller mer.

## 6. Åpne en hvilken som helst .NET-fil {#assembly}

Velg en .dll, en .exe eller en NuGet-pakke. Du trenger ingen løsning. "Lagre som C#-prosjekt" i hurtigmenyen skriver all koden til en mappe.

Knapp i IDE-en: **Åpne en assembly**

## Les mer {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Feilsøking](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
