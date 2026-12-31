# Använd OpenDevelop som ersättning för ILSpy

[ILSpy](https://github.com/icsharpcode/ILSpy) är .NET-dekompilatorn med öppen källkod. OpenDevelop har dess motor och de flesta av dess funktioner inne i utvecklingsmiljön, så du kan studera ett kompilerat bibliotek utan ett annat program.

Börja med [Läs en sammansättning utan dess källkod](assemblies.md): den beskriver hur du öppnar en sammansättning, läser dess kod och sparar den. Den här sidan handlar om de funktioner som du känner igen från ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Titta in i kod utan källkoden](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Vad som har flyttats i 6.0 {#moved}

Före 6.0 hade dekompilatorn i OpenDevelop en egen panel **Sammansättningar**. Nu:

| I ILSpy och före 6.0 | Från 6.0.0 |
|---|---|
| Trädet med sammansättningar | Panelen **Projekt**. Varje sammansättning är ett skrivskyddat projekt |
| Namnrymder, typer och medlemmar i trädet | [Under sammansättningen](assemblies.md#find-a-type) i panelen **Projekt** |
| Bastyper och härledda typer i trädet | Under varje typ. Även **Hitta bassymboler** och **Hitta härledda symboler** på redigerarens meny |
| **Metadata**, **Referenser** och **Resurser** | Under sammansättningen i panelen **Projekt** |
| Menyn för en sammansättning | Menyn för sammansättningen i panelen **Projekt** |
| Panelerna **Sök** och **Analysera** | Samma paneler |

Dekompilatorns verktygsfält har sökningen, sammansättningslistorna, språket, C#-versionen och **Alternativ...**. **Fönster > Tillämpa fönsterlayout > Dekompilatorlayout** lägger panelen **Sök** ovanför koden och panelen **Analysera** nedanför.

## Sök {#search}

Välj sökknappen i dekompilatorns verktygsfält och skriv ett namn. Ett prefix begränsar sökningen:

| Prefix | Hittar |
|---|---|
| `t:` | typer, till exempel `t:JsonConvert` |
| `m:` | medlemmar |
| `n:` | namnrymder |
| `a:` | sammansättningar |
| `c:` | konstanter |
| `/.../` | namn som matchar ett reguljärt uttryck |
| `inassembly:` och `innamespace:` | endast i den sammansättningen eller namnrymden |

Den sista raden behöver du inte skriva: högerklicka i koden och välj **Begränsa sökningen till den här sammansättningen** eller **Begränsa sökningen till den här namnrymden**. Ett dubbelklick på ett resultat öppnar projektets fil på rätt ställe.

Sökningen omfattar de sammansättningar som är öppna. För att ta med de bibliotek som en sammansättning använder högerklickar du på sammansättningen och väljer **Läs in beroenden**.

## Läs IL {#read-il}

Högerklicka på en typ eller metod i koden och välj **Visa IL**. För en metod lägger **Visa IL med C#** även in C#-instruktionerna mellan instruktionerna.

Språklistan i dekompilatorns verktygsfält har också **C#**, **IL** och **IL with C#**. Den gäller för det som dekompilatorn visar själv; filerna i ett projekt förblir C#.

## Hitta var något används {#find-where-something-is-used}

Högerklicka på en typ eller medlem i koden och välj **Analysera**. Panelen **Analysera** visar grupper som **Used By**, **Uses**, **Implements** och **Implemented By**; vilka det blir beror på vad du valde. Öppna en grupp för att köra dess sökning. Gruppen visar sedan antalet resultat och tiden, till exempel **Used By (3 in 57ms)**. En grupp som inte hittar något förblir tom och visar inget antal.

Ett dubbelklick på ett resultat öppnar koden. För att ta bort en symbol från panelen högerklickar du på den och väljer **Ta bort**.

## Metadata och resurser {#metadata}

Öppna sammansättningen i panelen **Projekt**. **Metadata** har filens rubriker och tabeller, och var och en öppnas som ett rutnät. **Referenser** anger vilken fil varje bibliotek lästes in från. **Resurser** har de inbäddade filerna.

En kompilerad XAML-resurs (`.baml`) öppnas som XAML, även på macOS och Linux. Där tillhandahåller .NET SDK Microsofts referenssammansättningar för WPF, och det kan behöva ladda ned dem från NuGet första gången. Du behöver .NET SDK, men inget nätverk: utan referenssammansättningarna öppnas XAML-koden ändå, bara med fler ord än originalet.

För att spara det som ett objekt visar högerklickar du på det och väljer **Save Code...**. För flera markerade referenser visar **Decompile to new tab** dem i ett dokument.

**Save Code...** på menyn för en `.baml`-resurs sparar den kompilerade filen, inte XAML-koden. Spara sammansättningen som ett projekt för att få `.xaml`-filer.

## Mer på menyn för en sammansättning {#assembly-menu}

| Menyobjekt | Vad det gör |
|---|---|
| **Jämför med...** | Jämför sammansättningen med en annan fil. För två öppna sammansättningar markerar du båda och väljer **Jämför** |
| **Skapa diagram...** | Skriver ett diagram över typerna som en webbsida |
| **Generera portabel PDB** | Skriver symboler för en sammansättning som saknar dem |
| **Välj PDB...** | Använder den PDB som du väljer, och de lokala variablerna får dess namn |
| **Ange målramverk...** och **Återställ målramverk** | Anger för vilket ramverk sammansättningens referenser slås upp |
| **Extrahera alla paketposter** | Skriver filerna inuti ett enfilsprogram till en mapp. **Extract package entry** skriver en |
| **Öppna den innehållande mappen i Utforskaren** och **Öppna i terminal** | Går till filens mapp |
| **Läs in igen** | Läser filen igen, till exempel efter ett bygge |

## Sammansättningslistor och inställningar {#toolbar}

En sammansättningslista är en namngiven uppsättning öppna sammansättningar. Välj en i dekompilatorns verktygsfält, så stänger OpenDevelop de sammansättningar som inte finns i den. **Hantera sammansättningslistor** lägger till och tar bort listor.

**Alternativ...** öppnar **Verktyg > Inställningar** på sidan **Dekompilator**.

## Dekompilatorns inställningar {#options}

**Verktyg > Inställningar > Dekompilator** har C#-versionen och alla växlar i dekompilatorn, i grupper efter den C#-version som införde funktionen, följda av fler grupper. Skriv i rutan **Filter** för att hitta en växel. **Återställ standardvärden** för in dekompilatorns standardvärden på sidan, och **OK** lagrar dem. Efter **OK** dekompileras de öppna sammansättningarna på nytt.

**Verktyg > Inställningar > Dekompilator > Visning** har:

- **Indrag**: tabbar eller blanksteg, tabbstorleken och indragsstorleken;
- **Alternativ för dekompileringsvyn**: information från felsökningssymboler, de råa förskjutningarna och byten före varje instruktion, och avkodade blobbar för anpassade attribut;
- **Alternativ för trädvy**: metadatatoken, tomma metadatatabeller och kapslade namnrymder;
- **Övriga alternativ**: sortering av sökresultat efter lämplighet.

Radnummer, radbrytning och liknande inställningar i ILSpy finns inte där. Dekompilerad kod öppnas i utvecklingsmiljöns redigerare, som har egna inställningar.

## Välj gränssnittsspråk {#language}

OpenDevelop tar sitt språk från ditt system; du kan också välja det under **Verktyg > Inställningar**. Dekompilatorns funktioner följer det. Översättningarna är maskingjorda, och ingen modersmålstalare har granskat dem.

## Inte provat {#not-tried}

Jag provade funktionerna på macOS och Linux, mest genom utvecklingsmiljöns automatisering. Inte provat: knapparna för sammansättningslistor, och metadatatabellerna på Windows.

## Se även {#see-also}

- [Läs en sammansättning utan dess källkod](assemblies.md)
- [Felsök kod som saknar källkod](debugging.md#decompiled-code)
