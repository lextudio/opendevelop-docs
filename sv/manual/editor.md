# Redigera kod

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Läs och förbättra kod](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Komplettering {#completion}

I C#- och Visual Basic-filer, och i andra språk med språkstöd, öppnas en lista med förslag medan du skriver. Fortsätt skriva för att begränsa den, använd piltangenterna för att flytta och tryck på Tab eller Retur för att infoga den markerade posten.

![Listan med förslag efter att ha skrivit plants. i en C#-fil](../../manual/images/completion.png)

- Ctrl+Blanksteg öppnar listan själv.
- Ctrl+Skift+Blanksteg visar parametrarna för den metod som du anropar.

**Verktyg > Inställningar > Textredigerare > Kodkomplettering** bestämmer när listan öppnas och vilka tangenter som infogar en post.

Listan säger också mer, som på bilden:

- Bredvid ett namn ser du dess parametrar, och i slutet av raden dess typ eller namnrymd. Bokstäverna som du har skrivit är fetstilta, och en föråldrad medlem är överstruken.
- Knapparna under listan visar bara vissa slags poster, till exempel metoder eller typer. Peka på en knapp för att se dess slag.
- **Inte importerade** visar eller döljer de poster vars namnrymd din fil ännu inte använder. OpenDevelop kommer ihåg det valet.
- En tangent som `.` eller `(` infogar posten bara där språket tillåter det. Där du skriver ett nytt namn, till exempel parametern i en lambda, infogar bara Tab och Retur en.
- I språk med en språkserver kan Tab ersätta hela ordet vid insättningspunkten, om servern stöder det.

Hur mycket du ser beror på språket. Bilden är från Windows. Jag har inte provat knapparna och tangenterna än.

## Tips medan du läser {#hints-while-you-read}

Redigeraren visar mer av det som språket vet. Det fungerar i C# och i alla språk vars språkserver erbjuder det.

![C#-kod med infogade tips, en markerad symbol och vikningsmarkörer i marginalen](../../manual/images/editor-language.png)

- **Infogade tips** är små grå texter i raden. De namnger den parameter som ett värde går till (`scale:`, `label:`) och den typ som `var` står för (`: double`). De syns på bilden ovan.
- **Markerade förekomster**: sätt insättningspunkten på en symbol så får dess andra användningar i filen en bakgrund.
- **Parameterhjälpen** öppnas när du skriver ett komma i ett anrop, och parametern som du är på är fetstilt. Versionsinformationen säger att den även öppnas vid `(` och med Ctrl+Skift+Blanksteg, och att den listar överlagringarna för en metod.

  ![Parameterhjälp för Square.Area, med den andra parametern i fetstil](../../manual/images/parameter-help.png)

- **Vikningen** följer kodens struktur, se [Vikning](#folding).

Infogade tips kan stängas av under **Verktyg > Inställningar > Textredigerare > Markeringar och linjaler**, med **Visa infogade parameter- och typtips**. **Markera symboler** på samma sida stänger av förekomsterna.

## Glödlampan {#light-bulb}

När OpenDevelop kan rätta eller förbättra koden vid insättningspunkten visar det en glödlampa. Klicka på den för att se förslagen. De kommer från Roslyn och från analysatorerna i ditt projekt.

## Förflytta sig {#moving-around}

| Gå till | Kommando | Kortkommando |
|---|---|---|
| En rad, en typ eller en fil | **Sök > Gå till** | Ctrl+G |
| Definitionen av en symbol | **Sök > Gå till definition** | F12, eller Ctrl+klick |
| Implementeringen av en gränssnittsmedlem | **Sök > Gå till implementering** | Ctrl+F12 |
| Typen för en variabel eller medlem | **Sök > Gå till typdefinition** | |
| Alla användningar av en symbol | **Sök > Hitta referenser** | Shift+F12 |
| De ställen som anropar en metod | **Sök > Hitta anropare** | |
| De metoder som en metod anropar | **Sök > Hitta anropade funktioner** | |
| Härledda typer och åsidosättningar | **Sök > Hitta härledda symboler** | F6 |
| Bastyper och basmedlemmar | **Sök > Hitta bassymboler** | Alt+Home |
| Matchande klammerparentes | **Sök > Gå till matchande klammerparentes** | Ctrl+] |
| Nästa flik | **Fönster > Nästa fönster** | Ctrl+Tab |

**Sök > Gå till** (Ctrl+G) listar även lösningens symboler, till exempel typer och metoder, en liten stund efter att du har skrivit. Anroparna och de anropade metoderna visas i panelen **Sökresultat**. Gå till implementering och Gå till typdefinition hoppar till platsen. Vad de gör när det finns flera platser har inte provats.

I en stor lösning kan **Hitta referenser** ta en minut eller mer. Statusraden visar att den körs, och knappen **Avbryt** där avslutar den.

### Hur ofta något används {#openlens}

I C# och Visual Basic anger en rad ovanför varje typ och medlem hur ofta den används, till exempel ”3 references”. Detta är OpenLens. Klicka på den för att få listan med ställena. Ett antal slutar vid ”99+ references”, som i Visual Studio. Listan har fortfarande alla, men i en stor lösning kan den ta en minut eller mer att öppna; statusraden visar att sökningen körs.

Ett bokmärke markerar en rad som du vill komma tillbaka till. Ctrl+K, Ctrl+K sätter eller tar bort ett, och Ctrl+K, Ctrl+N och Ctrl+K, Ctrl+P går till nästa och föregående. Panelen **Bokmärken** listar alla.

## Dra och släpp {#drag-and-drop}

Du kan använda musen mellan OpenDevelop och andra program:

- Släpp en fil på redigeraren för att öppna den.
- Dra markerad text till ett annat program, eller text från ett annat program till redigeraren. Escape avbryter dragningen.

Detta har provats på Windows, liksom att kopiera text till Anteckningar och tillbaka. Jag har inte provat det på macOS och Linux.

## Infoga och skriv över {#insert-and-overwrite}

Statusraden visar **INS** när skrivning infogar text, och **ÖVER** när den skriver över texten efter insättningspunkten. Insert-tangenten växlar mellan de två, som i Visual Studio. Mac-tangentbord har ingen Insert-tangent. Detta har jag inte provat än.

## Sök och ersätt {#find-and-replace}

**Sök > Sök** (Ctrl+Shift+F) och **Sök > Ersätt** (Ctrl+H) söker i markeringen, det aktuella dokumentet, alla öppna dokument, projektet eller lösningen. De godtar vanlig text, jokertecken och reguljära uttryck. **Sök alla** listar alla träffar i panelen **Sökresultat**. F3 går till nästa träff.

## Byt namn {#rename}

Sätt insättningspunkten på en symbol och välj **Sök > Byt namn**, eller tryck på Ctrl+R, Ctrl+R. Detta ändrar symbolen överallt i lösningen, till skillnad från sök och ersätt, som bara jämför text.

Från och med OpenDevelop 6.0.2 skriver du det nya namnet i en ruta ovanpå det gamla i redigeraren. Under rutan finns valen **Byt namn på överlagringar** (visas för medlemmar, till exempel metoder), **Inkludera kommentarer** och **Inkludera strängar**; de är avstängda från början. Tryck på Retur för att byta namn. Tryck på Escape eller klicka någon annanstans för att avbryta. Om ett namn inte kan användas blir rutan röd, visar orsaken och förblir öppen. Tidigare versioner frågar efter det nya namnet i en dialogruta. Ett namn från .NET eller ett paket, till exempel `Console`, kan inte byta namn, och statusfältet meddelar det.

## Formatering {#formatting}

Menyn **Redigera > Format** gör indrag, formaterar om och kommenterar ut kod, ändrar skiftläge, sorterar rader och konverterar mellan tabbar och blanksteg. Redigerarens snabbmeny har också kommandon för att kommentera ut, göra indrag i och formatera om koden.

**Formatera om** (Ctrl+K, Ctrl+D) fungerar även i projektfiler och andra XML-filer. Det formaterar markeringen, eller hela filen om inget är markerat. Det ändrar bara blanktecknen mellan uppmärkningen. En fil som inte är välformad XML förblir som den är, och panelen Fel säger varför. Jag provade fallet med hela filen från snabbmenyn i en `.xml`-fil, på macOS med Apple silicon, men inte en markering, en projektfil eller kortkommandot.

Redigeraren kan göra detta när du sparar. Under **Verktyg > Inställningar > Textredigerare > Beteende**, under **Spara**, väljer du **Formatera dokumentet vid Spara och Spara alla**. Alternativet bredvid tar bort och sorterar `using`-direktiv vid sparning. Båda är avstängda från början. Jag provade formatering med **Arkiv > Spara** på en C#-fil; jag har inte provat alternativet för `using`.

### EditorConfig {#editorconfig}

Om en fils mapp, eller en mapp ovanför, har en `.editorconfig`-fil tar redigeraren dessa inställningar från den:

- indragsstilen, indragsstorleken och tabbredden;
- `insert_final_newline` och `trim_trailing_whitespace`, när du sparar.

En inställning i filen går före samma inställning under **Verktyg > Inställningar**. När du har ändrat en `.editorconfig`-fil väljer du **Redigera > Format > EditorConfig: Läs in igen**. **Redigera > Format > EditorConfig: Visa gällande inställningar** visar vad som gäller för den öppna filen.

## Stora filer {#large-files}

En fil med över 3 000 000 tecken öppnas med ett meddelande om **Stor fil**. Enligt meddelandet fungerar syntaxfärgning, sökning, redigering och komplettering med Ctrl+Blanksteg fortfarande, medan semantisk färgning, direktdiagnostik, OpenLens, infogade tips, vikning och komplettering medan du skriver är avstängda för den filen. Jag kontrollerade bara att meddelandet visas och att filen har syntaxfärgning.

## Stora lösningar {#large-solutions}

När du har öppnat en lösning med många projekt tar det en stund innan fel och referensantal visas, framför allt på en långsam dator. Kompletteringen väntar inte på dem: OpenDevelop slutar räkna medan det skapar listan. Utvecklarna provade detta med OpenDevelops egen lösning på Ubuntu, på en dator med fyra processorer: kompletteringslistan kom efter en till två sekunder medan räkningen pågick, och fel kom och gick inom 20 sekunder.

## Skriva kinesiska, japanska eller koreanska {#typing-chinese-japanese-or-korean}

Text som du sätter samman med en inmatningsmetod på macOS eller Linux är understruken tills du godkänner den. Ett **Ångra** tar då bort hela texten. Detta har jag inte provat.

## Osparade filer {#unsaved-files}

OpenDevelop frågar om varje ändrad fil när du stänger det, även om en som inte tillhör någon öppen lösning. Jag provade det med två textfiler, genom utvecklingsmiljöns automatisering på macOS: att avbryta höll utvecklingsmiljön öppen, och att spara skrev båda filerna.

OpenDevelop kopierar dessutom osparad text med några sekunders mellanrum. Efter en krasch eller ett strömavbrott erbjuder nästa start att återställa den. Från och med OpenDevelop 6.0.2 öppnar **Återställ** också lösningen eller mappen igen och lägger sedan in texten i dess filer.

## Vikning {#folding}

Klicka på markören till vänster om ett block för att fälla ihop det. Ctrl+M, Ctrl+M gör detsamma för blocket vid insättningspunkten, och Ctrl+M, Ctrl+L för alla block. **Redigera > Vikning > Visa endast definitioner** fäller ihop metodkropparna.

## Kodmallar {#code-templates}

En kodmall är ett kort ord som står för ett stycke kod. Skriv ordet och tryck på Tab för att infoga koden. Du kan ändra mallarna och lägga till egna under **Verktyg > Inställningar > Kodning > Kodmallar**.

## Visningsalternativ {#display-options}

**Verktyg > Inställningar > Textredigerare** har sidorna för redigeraren:

- **Allmänt**: radnummer, minikartan, radbrytning, vikning och referensantalen ovanför typer och medlemmar. Minikartan visar hela filen vid högerkanten, mellan texten och den lodräta rullningslisten. Den är avstängd som standard.
- **Markeringar och linjaler**: blanksteg, tabbar, den aktuella raden, en kolumnlinjal, markerade symboler och infogade tips.
- **Beteende**: tabbar, indrag och mushjulet.

För teckensnitt och färger, se [Teckensnitt, färger och teman](appearance.md).

## Vad som har provats {#what-was-tried}

I en testversion av 6.0.0 på macOS med Apple silicon, genom utvecklingsmiljöns automatisering. Kontrollerna finns i `tests/check-features.py`.

I ett konsolprojekt för C#:

- de tre infogade tipsen på bilden ovan, de markerade användningarna av `area` och vikningen av de två klasserna och av `Main`;
- parameterhjälp efter att ha skrivit ett komma (`double Square.Area(int scale, string label)`, med `string label` som aktiv parameter), och efter att ha skrivit `(` i ett anrop av en metod med två överlagringar, som listade båda;
- symbolen `Square` i **Gå till**;
- **Gå till implementering** från `IShape.Area` till `Square.Area`, **Gå till typdefinition** från en variabel till dess klass och **Hitta anropare** (ett ställe hittades);
- **Hitta anropade funktioner** på `Main`: två ställen hittades, `Calc.Add` och konstruktorn för `Calc`; `Console.WriteLine` listades inte;
- minikartan var avstängd vid start och visades efter att jag slagit på den.

I ett konsolprojekt för Visual Basic: komplettering efter `name.` listade 122 poster, däribland `Chars`; informationen vid hovring på `name` sade `(local variable) name As String`; glödlampan erbjöd 7 åtgärder på en rad, till exempel **Extract method**; och byggfelet `'Len' is not a member of 'String'` markerades även i redigeraren. Inga infogade tips eller markerade användningar visades i Visual Basic.

Med HTML-språkservern (`vscode-langservers-extracted`, se [HTML IntelliSense](html-intellisense.md)): länkarna `other.html` och `x.png` hittades, vikningen fungerade, båda taggarna för ett element markerades, informationen vid hovring på `div` beskrev elementet, **Format Document** gjorde indrag med tabbar och kompletteringslistan öppnades efter att jag skrivit `<`. Servern erbjöd inga snabbkorrigeringar: utvecklingsmiljön svarade att den inte hanterar kodåtgärder.

Inte provat: Ctrl+Skift+Blanksteg, att stänga av infogade tips och markeringar, andra språkservrar, Windows och Linux. Automatiseringen har inget sätt att trycka på det kortkommandot eller ändra de inställningarna, och jag klickade inte igenom fönstren för hand. Glödlampan har ingen ram.
