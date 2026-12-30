<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Avansert feilsøking

Betingelser, loggpunkter, unntak, tråder, Hot Reload og mer.

Dette er gjennomgangen **Avansert feilsøking** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Klargjør et program {#prepare}

Opprett et C#-konsollprogram og erstatt teksten i Program.cs med disse linjene:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Stopp bare når det teller {#condition}

Klikk i margen til venstre for linjen med total += Square(i) for å sette et stoppunkt, og høyreklikk deretter på det. Velg "Betinget", skriv inn i == 50 og trykk på F5. Programmet stopper bare i runde 50.

## 3. Undersøk og endre verdier {#inspect}

Sett markøren på total og trykk på Skift+F9. "Hurtigovervåking" viser verdien og beregner også uttrykk som total / i. I panelet "Lokale variabler" (Vis > Feilsøking > Lokale variabler) kan du gi i en annen verdi; programmet fortsetter med den.

## 4. Gå dit du vil {#step}

F11 går inn i Square, Skift+F11 går ut igjen, F10 går over et kall. Høyreklikk på en linje og velg "Kjør til markør" for å komme dit med en gang, eller "Sett som gjeldende setning" for å fortsette derfra uten å kjøre linjene imellom.

## 5. Skriv til utdataene i stedet for å stoppe {#log}

Høyreklikk på stoppunktet, fjern betingelsen, velg "Logg" og skriv inn denne teksten:

```text
{i}: {total}
```

Trykk på F5. Programmet stopper ikke, og panelet "Utdata" viser verdiene for hver runde.

## 6. Stopp ved unntak {#exceptions}

Feilsøkeren stopper ved et unntak som ingen håndterer, og viser et kort med typen og meldingen. Hvis du også vil stoppe ved håndterte unntak, slår du på "Sett på pause ved håndterte unntak" i Verktøy > Alternativer > Feilsøking. "Velg unntak" bestemmer hvilke.

## 7. Se på tråder og oppgaver {#threads}

Mens et program er satt på pause, har Vis > Feilsøking paneler for dette: "Parallelle stakker" tegner kallene i alle tråder i ett bilde, "Oppgaver" viser asynkront arbeid som ikke er ferdig, og "Tråder" lar deg bytte til en tråd eller fryse den.

## 8. Endre kode mens den kjører {#hot-reload}

Stopp programmet og erstatt linjene over Square med disse:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Trykk på F5. Endre så n \* n til n + n og velg Feilsøking > Bruk Hot Reload-endringer. Programmet som kjører, skriver ut det nye resultatet.

## 9. Feilsøk et program som allerede kjører {#attach}

Feilsøking > Koble til prosess kobler til et .NET-program som kjører, og "Koble fra" lar det kjøre videre. Feilsøking > Lagre dump som bevarer tilstanden til et program på pause i en fil, som "Feilsøk minnedump" åpner senere.

## 10. Gå videre {#more}

Håndboken beskriver alle vinduer og kommandoer i feilsøkeren.

[Åpne håndboken](../debugging.md)
