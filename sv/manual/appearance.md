# Teckensnitt, färger och teman

## Utvecklingsmiljöns tema {#theme-of-the-ide}

Välj tema för fönstren och menyerna under **Verktyg > Inställningar > Allmänt > IDE-tema**: Visual Studio Ljust, Mörkt eller Blått.

Namnlisterna på fönstret och dialogrutorna följer temat i Windows. I Windows 10 är de bara ljusa eller mörka. På Linux följer de det där skrivbordsmiljön låter programmet välja. Detta har jag inte provat.

Namnlisten på en dialogruta i macOS är också ljus eller mörk efter temat.

På macOS avgör **Verktyg > Inställningar > Allmänt > macOS-fönster** om menyn ligger i menyraden i macOS och om fönstret är genomskinligt.

## Frågor och varningar {#message-boxes}

Rutorna med frågor och varningar följer temat. Tryck på Y eller N för att svara på en ja-eller-nej-fråga, och Ctrl+C för att kopiera texten, till exempel till en felrapport. Escape avbryter, men en fråga som bara har **Ja** och **Nej** förblir öppen. Detta har jag inte provat än.

## Redigerarens teckensnitt {#editor-font}

Välj teckensnitt och storlek under **Verktyg > Inställningar > Textredigerare > Allmänt**. På samma sida slår du på ligaturer. Redigerarens teckensnitt ändrar inte menyer och paneler.

Standard är OpenMono, som följer med OpenDevelop, så det behöver inte installeras. Terminalen har ett eget teckensnitt, under **Verktyg > Inställningar > Allmänt > Terminal**.

För att använda ett annat teckensnitt installerar du det först i operativsystemet:

- Windows: välj **Installera** på teckensnittsfilens snabbmeny.
- macOS: öppna filen i Typsnittsboken.
- Linux: kopiera filen till `~/.local/share/fonts` och kör `fc-cache`.

Starta om OpenDevelop om teckensnittet inte finns i listan. Välj ett teckensnitt med fast breddsteg, annars hamnar kodens kolumner inte i linje. Tecken som teckensnittet saknar, till exempel kinesiska eller emoji, visas i ett annat teckensnitt.

Observera att

- På Windows använder OpenDevelop ClearType.
- På macOS använder OpenDevelop Core Text för liten text i redigeraren, menyer och paneler.
- På Linux använder OpenDevelop FreeType. Om systemets FreeType-bibliotek saknas använder OpenDevelop den inbyggda renderaren.

## Kodens färger {#colors-of-the-code}

**Verktyg > Inställningar > Textredigerare > Syntaxtema** väljer kodens färger i alla filer som har färger, C# inräknat. Du väljer ett tema för de ljusa IDE-temana och ett för de mörka. Redigeraren växlar mellan dem tillsammans med utvecklingsmiljön, och ett nytt val börjar gälla direkt.

| För | Teman |
|---|---|
| Ljusa IDE-teman | AtomOneLight, HighContrastLight, Light, LightPlus (standard), QuietLight, SolarizedLight, VisualStudioLight |
| Mörkt IDE-tema | Abbys, AtomOneDark, Dark, DarkPlus (standard), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Temat färgar också de namn som språktjänsten känner till, såsom klasser, metoder, parametrar och fält.

### Dina egna syntaxteman {#your-own-syntax-themes}

Anpassade syntaxteman är nytt i 6.0.0. De finns på sidan **Verktyg > Inställningar > Textredigerare > Anpassade syntaxteman**. Varje tema har ett namn och sparas tills du tar bort det. Det visas under **Syntaxtema** som ”*name* (custom)”, på den ljusa eller den mörka sidan.

För att ändra några färger i ett tema som du gillar:

1. Välj temat under **Syntaxtema**.
2. På **Anpassade syntaxteman** väljer du **Kopiera aktuellt...** och ger kopian ett namn.
3. Välj **Redigera färger...**. Varje objekt, såsom Comment, Keyword eller class name, har en färg (`#RRGGBB`), en ruta **Fet** och **Återställ**. En tom färg behåller temats färg.
4. Välj kopian under **Syntaxtema**.

För att hämta in ett tema från en annan redigerare väljer du **Importera...** på **Anpassade syntaxteman** och ger temat ett namn. Varje import skapar ett nytt tema. Importen tar:

| Fil | Anmärkningar |
|---|---|
| Visual Studios `.vssettings` | Kodens färger. Bakgrunden för Plain Text avgör om temat är ljust eller mörkt. Färger inställda på automatiskt kommer från temat Visual Studio Light eller Dark. |
| Visual Studios `.vstheme` | Endast färgerna för Text Editor. Formatet har inget fet stil, så ingenting är fetstilt. |
| Färgtema för VS Code `.json` | Dess `type` avgör om det är ljust eller mörkt. Ett slags kod som temat lämnar utan färg får färgen från Light+ eller Dark+, inte färgen för vanlig text. |

Ett VS Code-tillägg (`.vsix`) läses inte. Packa upp det och importera `.json`-filen från dess `themes`-mapp. En `.tmTheme`-fil läses inte heller.

**Byt namn** och **Ta bort** finns på samma sida; Ta bort frågar först. Om du tar bort temat som används går redigeraren tillbaka till LightPlus eller DarkPlus.

Dessa steg har kontrollerats i en testversion av 6.0.0 på macOS genom utvecklingsmiljöns automatisering, inte för hand. Själva fönstret **Redigera färger** öppnades inte.

**Verktyg > Inställningar > Textredigerare > Syntaxmarkering** ändrar färgerna runt koden: bakgrund och vanlig text, markeringen, radnummer, markörer och kolumnlinjalen. Importknappen där tar dessa färger från en Visual Studio `.vssettings`-fil och bortser från kodens färger. Importen har inte provats.

Dessa inställningar ändrar bara färger. Komplettering, fel och navigering beror inte på dem.

## Om en fil saknar färger {#if-a-file-has-no-colors}

En fils språk känns igen på filnamnstillägget, så kontrollera det först. En lösning i Begränsat läge har bara enkel färgning; se [Ditt första projekt](first-project.md#open-a-project-you-already-have).
