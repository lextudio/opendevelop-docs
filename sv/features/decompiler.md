---
title: 'Kostnadsfri .NET-dekompilator och felsökare för Windows, macOS och Linux'
description: Öppna en DLL eller ett NuGet-paket som ett skrivskyddat C#-projekt, hitta rätt bland dess typer och felsök den dekompilerade koden med brytpunkter. Kostnadsfritt och med öppen källkod.
---

# Dekompilera och felsök ett .NET-bibliotek

Öppna ett kompilerat bibliotek i OpenDevelop så blir det ett skrivskyddat C#-projekt bredvid ditt eget. Du läser det med samma redigerare, söker i det med samma kommandon och stannar i det med samma felsökare. Dekompilatorn är motorn i [ILSpy](https://github.com/icsharpcode/ILSpy).

![Programmet är stoppat vid en brytpunkt i den dekompilerade koden för Newtonsoft.Json, med dess typer till vänster och variablerna nedanför](../../features/images/decompiled-debugging.jpg)

Den här sidan handlar om 6.0.0 och senare.

## Öppna en DLL som ett projekt {#open}

Välj **Arkiv > Öppna > Sammansättning...** och markera en `.dll`, en `.exe` eller ett NuGet-paket. Du behöver ingen lösning, och det finns inget att exportera eller ställa in. Sammansättningen visas i panelen **Projekt**.

Där ser du dess namnrymder, typer och medlemmar, med bastyper och härledda typer för varje typ. Dubbelklicka på en för att öppna dess kod.

[Läs en sammansättning utan dess källkod](../manual/assemblies.md) beskriver stegen.

## Felsök kod som du inte har källkoden till {#debug}

När ditt program stannar öppnar du en ram från ett bibliotek i fönstret **Anropsstack**. OpenDevelop dekompilerar biblioteket och visar den instruktion som körs. Därifrån fungerar det som i din egen kod:

- Ange brytpunkter i den dekompilerade filen. De träffas igen nästa gång du startar programmet.
- Stega genom instruktionerna.
- Titta på de lokala variablerna.

Om felsökaren hittar bibliotekets ursprungliga symboler och källkod visar den dem i stället. [Felsök kod som saknar källkod](../manual/debugging.md#decompiled-code) beskriver hur, och vad du gör när ingen kod öppnas.

## Använd resten av utvecklingsmiljön {#in-the-ide}

- **Gå till definition** på en typ i ett bibliotek öppnar dess kod.
- **Hitta referenser** går från din kod in i en öppen sammansättning, och tillbaka.
- **Analysera** visar var en typ eller medlem används.
- **Visa IL** öppnar IL-koden, även med C#-instruktionerna mellan instruktionerna.
- **Spara som C#-projekt...** skriver koden till en mapp.

Dekompilatorns sökning, metadatatabeller, resurser och jämförelse av två sammansättningar finns där också. Om du kan ILSpy, se [Använd OpenDevelop som ersättning för ILSpy](../manual/ilspy.md).

## Bra att veta {#good-to-know}

- Koden skapas från den kompilerade filen. Den kan se annorlunda ut än den ursprungliga källkoden, och ett sparat projekt kan kanske inte byggas utan ändringar.
- Ett stort bibliotek tar tid när du felsöker det första gången. .NET:s kärnbibliotek tog 20 till 25 sekunder på min dator.
- Program för .NET Framework kan läsas men inte felsökas.

Jag har provat detta på macOS och Linux, mest genom utvecklingsmiljöns automatisering, och utvecklarna har provat felsökningen på Windows. Handbokens sidor anger vad som inte har provats.

Härnäst: [installera OpenDevelop](../manual/installation.md).
