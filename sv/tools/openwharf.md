# OpenWharf {#openwharf}

OpenWharf hanterar behållare. Det är OpenDevelops Container Manager-tillägg för sig, utan utvecklingsmiljön. Läs först [Fristående verktyg](README.md) för att se vilket skick det är i: det har byggts och provats endast på macOS med Apple silicon, och inget går att ladda ned ännu.

## Vad du kan göra {#what-you-can-do}

- Se och hantera behållare, avbildningar, volymer och nätverk.
- Se hur mycket utrymme de använder och rensa bort det som du inte längre behöver.
- Öppna en mapp med Dockerfile- och Compose-filer och redigera dem i kodredigeraren. Redigeraren tar samma filnamn som [utvecklingsmiljön](../manual/dockerfile.md#which-files).
- Följ raderna i en Dockerfile- eller Compose-fil till de avbildningar och behållare som de anger. Det görs med CodeLens ovanför raderna.

## Vad det saknar {#what-it-does-not-have}

OpenWharf visar endast de fönster som dessa uppgifter behöver: redigeraren, mappvyn, en terminal, inställningar och teman. Det finns inga projekt, inga byggen och ingen felsökare.

## Inte provat {#not-tried}

- Windows och Linux.
- Hur det beter sig med en annan behållarmotor än den jag använde. Den här sidan anger inget krav ännu.

## Se även {#see-also}

- [Dockerfile-markering och komplettering](../manual/dockerfile.md): samma redigeringsstöd inne i utvecklingsmiljön.
