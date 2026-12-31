# Fel och uppgifter

Två paneler listar problemen och det ogjorda arbetet i din kod: **Fellista** för det som kompilatorn hittade, och **Uppgiftslista** för kommentarer som `TODO`. För själva bygget, se [Bygga](building.md).

Dessa steg provades på macOS i OpenDevelop 5.9.8 med exemplet TipCalculator från [Ditt första OpenAvalon-program](../ui-framework/first-program.md). Där texten säger 6.0 har jag provat det igen i en testversion av 6.0.0.

## Fellista {#error-list}

![Panelen Fellista med dess tre knappar](../../manual/images/error-list-pad.png)

Panelen har tre knappar överst. Var och en visar hur många poster det finns: **Fel**, **Varningar** och **Meddelanden**. Tabellen nedanför har kolumnerna `!` (slaget av post), **Rad**, **Beskrivning**, **Fil** och **Sökväg**.

Två listrutor begränsar listan:

| Listruta | Val |
|---|---|
| **Omfång** | Hela lösningen, Öppna dokument, Aktuellt projekt, Aktuellt dokument |
| **Källa** | Bygge + liveanalys, Endast bygge, Endast liveanalys |

Byggposter kommer från det senaste bygget. Poster från liveanalys kommer från språktjänsten medan du skriver. Ett fel som båda rapporterar listas en gång. I 6.0 kontrollerade jag filtret genom utvecklingsmiljöns automatisering med ett byggfel, inte genom att välja i listrutorna.

Jag skrev in en felaktig rad i `Tip.cs`:

```csharp
int broken = "text";
```

Redigeraren stryker under den med rött medan du skriver. Efter ett bygge visade panelen i 6.0 ”1 Errors, 0 Warnings, 0 Messages” och en rad: ”Cannot implicitly convert type 'string' to 'int' (CS0029)” med rad och kolumn. I 5.9.8 listades samma misstag två gånger, eftersom `dotnet build` skriver ut varje diagnostik en gång till i sin avslutande sammanfattning och utvecklingsmiljön läste båda raderna; 6.0 listar det en gång. Det första försöket använde ett projekt som har Windows som mål på macOS; där stannade bygget tidigt med varningen NETSDK1100, och jag lade till `<EnableWindowsTargeting>true</EnableWindowsTargeting>` i projektet för att nå kompilatorn.

Öppna panelen med **Visa > Fellista**. Ett dubbelklick på en post går till koden, som i [Bygga](building.md#errors-and-output). I 6.0 öppnade ett dubbelklick på felet ovan `Tip.cs` med insättningspunkten på rad 7, kolumn 18; det första klicket markerade bara raden. I Uppgiftslistan fungerade det också, som visas nedan.

## Uppgiftslista {#task-list}

![Panelen Uppgiftslista med en TODO och en HACK](../../manual/images/task-list.png)

Panelen **Uppgiftslista** samlar kommentarer som börjar med en tagg. Jag skrev in dessa två rader i `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Panelen listade båda med deras rad (7 och 8), texten och filen. Kolumnerna är `!`, **Rad**, **Beskrivning**, **Fil** och **Sökväg**. Ett dubbelklick på `TODO`-raden satte insättningspunkten på rad 7, kolumn 5, i redigeraren.

### Taggar {#tags}

Det finns en knapp för varje tagg överst i panelen: `TODO`, `HACK`, `FIXME`, `UNDONE` och `NOTE`. En intryckt knapp visar kommentarerna med den taggen. Med `TODO` avstängd behöll listan bara `HACK`-posten. **Verktyg > Inställningar** har sidan **Uppgiftslista** för själva taggarna; se [Inställningar](options.md). Den sidan listar de fem taggarna i **Lista över token**, med rutan **Namn** och knapparna **Lägg till**, **Ändra** och **Ta bort**. För att lägga till en egen tagg skriver du den i rutan och trycker på **Lägg till**. I 6.0 lade jag till `MYTAG`, och kommentaren `// MYTAG: three` dök upp i panelen. Jag lade till den genom utvecklingsmiljöns automatisering och startade inte om utvecklingsmiljön för att se att den finns kvar.

### Vilka kommentarer som hittas {#which-comments-are-found}

I 6.0 provade jag dessa kommentarer i en C#-fil, i en fil med ändelsen `.vb`, i en fil med ändelsen `.txt` och i en XAML-fil. Panelen var inställd på den aktuella filen:

| Kommentar | Listad |
|---|---|
| `// TODO: text` och `//TODO no space` | Ja |
| `int a; // TODO: text` efter kod | Ja |
| `//   TODO: text` med flera blanksteg | Ja |
| `// TODO` utan text | Ja, med texten `TODO` |
| `var u = "http://x"; // TODO: y` | Ja |
| `// todo: text` med små bokstäver | Nej |
| `/* TODO: text */` | Nej |
| `/// <summary>TODO: text</summary>` | Nej |
| `// not a TODO: text`, med taggen i mitten | Nej |
| `"TODO: text"` i en sträng | Nej |
| `<!-- TODO: text -->` i XAML | Nej |
| `' TODO: text` och `REM TODO: text` i Visual Basic | Ja |
| `' HACK: text` i Visual Basic | Ja |
| `// TODO: text` i en `.txt`-fil | Ja |

Taggen måste alltså inleda kommentaren, med versaler. I 5.9.8 hittades inte Visual Basic-kommentarerna, och en rad med `//` i en sträng före kommentaren listades inte; båda fungerar i 6.0. En tabb före taggen provades inte igen.

### Listan följer inte varje redigering {#the-list-does-not-follow-every-edit}

När jag skrev `// TODO: live` och ett avslutande Retur i en fil dök posten upp direkt. När jag sedan ångrade skrivningen stannade posten kvar i listan, och texten var fel: den visade `TODO: liveusing System.ComponentModel;`, som slår ihop den gamla kommentaren med raden som följde. Den försvann när filerna söktes igenom igen, vilket jag gjorde med ett testkommando. I 5.9.8 söktes en fil igenom igen när du öppnade den, tryckte på Retur i den och i några andra fall; jag har inte kontrollerat vilka andra fall som fortfarande gäller i 6.0. Att spara filen provades inte den här gången. Om en post är inaktuell öppnar du filen igen. I 5.9.8 fungerade det även att trycka på Retur i filen.

### Omfång {#scope}

Rutan till vänster om knapparna anger var panelen letar. Den visade **Lösning**. Panelen känner till dessa omfång: lösning, projekt, alla öppnade filer, den aktuella filen, namnrymden och den aktuella klassen. Att ställa in omfånget på den aktuella filen behöll båda posterna, eftersom båda kommentarerna finns i filen som var öppen. Jag ställde in det med ett testkommando. Att öppna listan med ett klick och välja en post ändrade inte omfånget i mitt test, så jag kan inte säga hur den beter sig med musen.
