# OpenWharf {#openwharf}

OpenWharf administrerer beholdere. Det er Container Manager-tillegget i OpenDevelop for seg selv, uten IDE-en. Les [Frittstående verktøy](README.md) først for hvilken tilstand det er i: Det ble bygget og prøvd bare på macOS med Apple silicon, og ingenting kan lastes ned ennå.

## Hva du kan gjøre {#what-you-can-do}

- Se og administrere beholdere, avbilder, volumer og nettverk.
- Se hvor mye plass de bruker, og rydde opp i det du ikke lenger trenger.
- Åpne en mappe med Dockerfile- og Compose-filer og redigere dem i kodeeditoren. Redigeringsprogrammet tar de samme filnavnene som [IDE-en](../manual/dockerfile.md#which-files).
- Følge linjene i en Dockerfile eller Compose-fil til avbildene og beholderne de navngir. Dette gjøres med CodeLens over linjene.

## Hva det ikke har {#what-it-does-not-have}

OpenWharf viser bare vinduene disse oppgavene trenger: redigeringsprogrammet, mappevisningen, en terminal, alternativer og temaer. Det finnes ingen prosjekter, ingen bygging og ingen feilsøker.

## Ikke prøvd {#not-tried}

- Windows og Linux.
- Hvordan det oppfører seg med en annen beholdermotor enn den jeg brukte. Denne siden navngir ikke noe krav ennå.

## Se også {#see-also}

- [Utheving og fullføring for Dockerfile](../manual/dockerfile.md): den samme støtten i redigeringsprogrammet inne i IDE-en.
