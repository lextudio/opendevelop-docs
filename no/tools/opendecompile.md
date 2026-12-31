# OpenDecompile {#opendecompile}

OpenDecompile åpner .NET-assemblyer og viser dem som C#. Det er dekompilatortillegget i OpenDevelop for seg selv, uten IDE-en. Les [Frittstående verktøy](README.md) først for hvilken tilstand det er i: Det ble bygget og prøvd bare på macOS med Apple silicon, og ingenting kan lastes ned ennå. Ikonet kommer fra [Project Roma](https://github.com/lextudio/project-roma), som har MIT-lisens.

## Hva du kan gjøre {#what-you-can-do}

- Åpne en assembly og gå gjennom den i panelet **Samlinger**.
- Søke i den i panelet **Søk** og finne hvor noe brukes i panelet **Analyser**.
- Lese den dekompilerte koden i redigeringsprogrammet.
- Bruke menyene **Fil**, **Vis** og **Vindu** fra dekompilatoren.
- Velge språket i grensesnittet. Det følger systemet, som i IDE-en, og har de samme språkene.

Det virker som ILSpy: Assemblyene er et tre i et eget panel. I IDE-en er de prosjekter i stedet, men funksjonene er de samme. [Bruke OpenDevelop som erstatning for ILSpy](../manual/ilspy.md) beskriver dem.

## Hva det ikke har {#what-it-does-not-have}

Det finnes ingen prosjekter, ingen bygging og ingen feilsøker. Tekstredigeringsprogrammet er der bare for å vise kode.

## Ikke prøvd {#not-tried}

- Windows og Linux.
- Alt [den siden](../manual/ilspy.md#not-tried) lister opp som ikke prøvd.
