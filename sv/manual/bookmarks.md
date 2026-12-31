# Bokmärken

Ett bokmärke markerar en rad som du vill komma tillbaka till. Panelen **Bokmärken** listar alla, och dess knappar hoppar från det ena till nästa.

Dessa steg provades på macOS i OpenDevelop 5.9.8 med exemplet TipCalculator från [Ditt första OpenAvalon-program](../ui-framework/first-program.md). Där texten säger 6.0 har jag provat det igen i en testversion av 6.0.0.

## Ange ett bokmärke {#set-a-bookmark}

Sätt insättningspunkten på en rad och tryck på Ctrl+K, Ctrl+K, eller välj **Sök > Växla bokmärke**. En bokmärkesikon visas i marginalen till vänster om radnumret. Tryck på de två tangenterna igen på samma rad för att ta bort det.

![Två bokmärken i Tip.cs och panelen Bokmärken](../../manual/images/bookmarks.png)

I testet angavs bokmärken på raderna 10 och 21 i `Tip.cs` med Ctrl+M, tangenten i 6.0.0. Ikonen visades på rad 10 och panelen **Bokmärken** listade `Tip.cs @line 10` och `Tip.cs @line 21`.

## Panelen Bokmärken {#the-bookmarks-pad}

Panelen öppnas från objektet **Verktyg** på menyn Fönster. Dess verktygsfält har fem knappar, från vänster till höger:

| Knapp | Vad den gör |
|---|---|
| Lägg till/ta bort bokmärke på aktuell rad | Samma som Ctrl+K, Ctrl+K. |
| Gå till föregående bokmärke | Flyttar insättningspunkten till föregående bokmärke. |
| Gå till nästa bokmärke | Flyttar insättningspunkten till nästa bokmärke. |
| Ta bort bokmärke | Tar bort det markerade bokmärket. |
| Ta bort alla bokmärken i alla buffertar | Tar bort alla bokmärken, i alla öppna filer. |

Med insättningspunkten på rad 1 flyttade **Gå till nästa bokmärke** den till rad 10 och sedan till rad 21, och **Gå till föregående bokmärke** flyttade den tillbaka till rad 10. Statusraden visade raden. **Ta bort bokmärke** tog bort det markerade bokmärket och behöll det andra. **Ta bort alla bokmärken i alla buffertar** tömde listan. Tangenten på en rad som redan har ett bokmärke tog bort det.

När jag lade till tre rader överst i filen i 6.0 flyttade ikonen i marginalen nedåt med sin rad. Panelen **Bokmärken** följde med: bokmärken som låg på raderna 12 och 21 listades som `@line 15` och `@line 24` efter redigeringen. I 5.9.8 behöll panelen de gamla radnumren. I testet listade panelen den senare raden först, `@line 21` före `@line 12`, och `@line 24` före `@line 15`. Att dubbelklicka på en post i panelen provades inte efter en sådan redigering.

Menyn **Sök** har samma kommandon: **Växla bokmärke**, **Föregående bokmärke**, **Nästa bokmärke** och **Ta bort alla bokmärken**. Med standardtangentschemat i 6.0.1 är föregående bokmärke Ctrl+K, Ctrl+P och nästa Ctrl+K, Ctrl+N. Jag har inte provat de här två tangenterna.
