<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Ditt første konsollprogram

Skriv et spill der du gjetter et tall, spill det og se inn i det.

Dette er gjennomgangen **Ditt første konsollprogram** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort.

## 1. Opprett et konsollprogram {#create}

Velg "Console App", skriv inn et navn og opprett løsningen.

Knapp i IDE-en: **Ny løsning**

## 2. Skriv spillet {#write}

Åpne Program.cs fra panelet "Prosjekter" og erstatt teksten med disse linjene:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Et tall fra 1 til 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "For lite" : guess > secret ? "For stort" : "Riktig!");
}
```

## 3. Kjør programmet {#run}

Trykk på F5. Programmet spør etter et tall i panelet "Terminal". Klikk der, skriv et tall og trykk på Enter til det er riktig.

Knapp i IDE-en: **Start feilsøking**

## 4. Stopp ved et bruddpunkt {#breakpoint}

Klikk i margen til venstre for linjen med int.TryParse for å sette et bruddpunkt, og trykk på F5. Programmet stopper på denne linjen. Pek på secret, så vet du tallet før du gjetter. F5 fortsetter, F10 går til neste linje.

## Les mer {#read-more}

- [Ditt første prosjekt](../first-project.md)
- [Feilsøking](../debugging.md)
