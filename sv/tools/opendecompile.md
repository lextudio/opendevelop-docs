# OpenDecompile {#opendecompile}

OpenDecompile öppnar .NET-sammansättningar och visar dem som C#. Det är OpenDevelops dekompilatortillägg för sig, utan utvecklingsmiljön. Läs först [Fristående verktyg](README.md) för att se vilket skick det är i: det har byggts och provats endast på macOS med Apple silicon, och inget går att ladda ned ännu. Ikonen kommer från [Project Roma](https://github.com/lextudio/project-roma), som är MIT-licensierat.

## Vad du kan göra {#what-you-can-do}

- Öppna en sammansättning och gå igenom den i panelen **Sammansättningar**.
- Sök i den i panelen **Sök**, och hitta var något används i panelen **Analysera**.
- Läs den dekompilerade koden i redigeraren.
- Använd dekompilatorns menyer **Arkiv**, **Visa** och **Fönster**.
- Välj gränssnittets språk. Det följer systemet, som i utvecklingsmiljön, och har samma språk.

Det fungerar som ILSpy: sammansättningarna är ett träd i en egen panel. I utvecklingsmiljön är de i stället projekt, men funktionerna är desamma. [Använd OpenDevelop som ersättning för ILSpy](../manual/ilspy.md) beskriver dem.

## Vad den saknar {#what-it-does-not-have}

Det finns inga projekt, inga byggen och ingen felsökare. Textredigeraren finns bara för att visa kod.

## Inte provat {#not-tried}

- Windows och Linux.
- Allt som [den sidan](../manual/ilspy.md#not-tried) listar som inte provat.
