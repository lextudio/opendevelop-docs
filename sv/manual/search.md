# Sök

**Sök > Sök...** (Ctrl+Shift+F) öppnar fönstret **Sök i filer**. Det söker efter text i lösningens filer och visar träffarna i panelen **Sökresultat**. För att byta namn på en symbol, se [Redigera kod](editor.md).

Dessa steg provades på macOS med exemplet TipCalculator från [Ditt första OpenAvalon-program](../ui-framework/first-program.md). Fönstret och alternativen provades igen i en testversion av 6.0.0, enligt vad som anges nedan; tidigare tester gjordes i 5.9.8.

## Fönstret Sök i filer {#the-find-in-files-window}

![Fönstret Sök i filer](../../manual/images/find-in-files.png)

| Fält | Vad det gör |
|---|---|
| **Sök efter** | Texten att leta efter. Listan kommer ihåg tidigare sökningar. |
| **Sök i** | Var sökningen ska ske: **Aktuellt dokument**, **Aktuell markering**, **Alla öppna dokument**, **Hela projektet** eller **Hela lösningen**. |
| **Filtyper** | Ett filnamnsmönster, `*.*` från början. |
| **Matcha skiftläge** | Skiljer `Percent` från `percent`. Utan det matchar båda. |
| **Matcha hela ord** | Hittar texten endast som ett helt ord. |
| **Använd reguljära uttryck** | Läser texten som ett reguljärt uttryck. |

**Sök alla** kör sökningen och listar alla träffar. **Sök nästa** är inte tillgänglig förrän du har skrivit text. I 6.0 skrev jag `Percent` och tryckte på **Sök nästa** tre gånger. Varje gång markerade redigeraren nästa träff, utan Matcha skiftläge: `percent` på rad 8, `Percent` på rad 18 och `percent` på rad 20 i `Tip.cs`. Fönstret förblev öppet under tiden. Jag skickade F3 en gång från ett testverktyg efter att ha stängt fönstret; markeringen flyttades inte, men verktyget kanske inte skickar tangenten på det sätt som ett tangentbord gör, så F3 och **Sök > Sök nästa** är inte bekräftade.

Namnen under **Sök i** kommer från OpenDevelops källkod; fönstret visade fem poster och sökningen i hela lösningen provades. Alternativen provades med ett testkommando som kör samma sökning i de öppna filerna, med en kopia av exemplet som hade en fil `Words.cs` vars första rad är `// Percent percent PERCENT PercentX xPercent`:

- Utan **Matcha skiftläge** hittade en sökning efter `Percent` alla stavningar, inklusive `PercentX` och `xPercent`. Med det hittades bara den exakta stavningen.
- **Matcha hela ord** utelämnade `PercentX` och `xPercent`. Med även **Matcha skiftläge** påslaget hittades bara det exakta hela ordet.
- Med **Använd reguljära uttryck** hittade `a.b` `a.b`, `a1b` och `a+b`. Utan det bara `a.b`. Ett mönster med en saknad parentes, `(`, gav felet ”Invalid pattern '(' at offset 1. Not enough )'s.” och inga resultat.
- **Filtyper**: i 5.9.8 hade det här fältet ingen verkan i testet. I 6.0 hittade samma testkommando, kört för hela lösningen och för de öppna filerna, träffar i `.cs`- och `.xaml`-filer med `*.*` och med `*.cs;*.xaml`, endast i `.cs`-filer med `*.cs`, endast i `.xaml`-filer med `*.xaml`, och ingenting med `*.txt`. Jag skrev sedan in samma mönster i själva fönstrets fält **Filtyper** och tryckte på **Sök alla**. Panelen Sökresultat visade 6 träffar för `*.cs`, 2 för `*.xaml`, 8 för `*.cs;*.xaml` och inga för `*.txt`.


## Panelen Sökresultat {#the-search-results-pad}

Tryck på **Sök alla** så öppnas panelen **Sökresultat** längst ned i fönstret.

![Panelen Sökresultat med träffarna för Percent](../../manual/images/search-results.png)

Översta raden anger vad som söktes och hur många träffar det finns i hur många filer, till exempel ”Occurrences of 'Percent' (8 occurrences in 2 files)”. Varje träff är en rad med rad och kolumn inom hakparentes, radens text med träffen i fetstil, och filen. Utan **Matcha skiftläge** hittade sökningen efter `Percent` även `percent`.

Objektet **Verktyg** på menyn Fönster listar panelen Sökresultat (inte provat i den här versionen). De två knapparna med en pil i slutet av panelens verktygsfält expanderar och döljer alla grupper. De två knapparna med en sökikon i början har inte provats.

## Ersätt {#replace}

**Sök > Ersätt...** (Ctrl+H) är samma fönster för att ändra text. Jag provade ersättningen med ett testkommando, som gör samma arbete på den öppna redigeringstexten och inte sparar filen:

- Ett reguljärt uttryck med en grupp, `foo\((\d+)\)` ersatt med `bar[$1]`, ändrade `foo(1)` till `bar[1]` och `foo(22)` till `bar[22]`.
- Med **Matcha skiftläge** och **Matcha hela ord** ändrade ersättningen av `Percent` med `Q` endast det enda fristående `Percent`, inte `percent`, `PERCENT`, `PercentX` eller `xPercent`.

Själva fönstret, med knapparna **Ersätt** och **Ersätt alla**, öppnades inte för den här sidan.
