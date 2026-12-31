# Fönster, paneler och layouter

Utvecklingsmiljöns fönster består av **paneler** runt redigeraren. Panelen Projekt, panelen Egenskaper och panelen Utdata är paneler. En **layout** är ett arrangemang av dem.

Delar av den här sidan kommer från läsning av OpenDevelops källkod och har inte provats i utvecklingsmiljön. De delarna säger det.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Lär känna OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Visa och dölj en panel {#show-and-hide-a-pad}

Menyn **Visa** listar panelerna: Verktyg, Disposition, Fel, Uppgiftslista, Utdata, Egenskaper (F4), Projekt, Pakethanteringskonsol och Miniatyrvy för WPF-designern. Objektet **Verktyg** under den har fler: Sökresultat, Bokmärken, Definitionsvy, Enhetstester och XPath-fråga. Objektet **Felsök** har panelerna för felsökning: Brytpunkter, Anropsstack, Konsol, Inlästa moduler, Lokala variabler, Trådar och Bevakning. **Terminal**, [C# Interactive och F# Interactive](interactive.md) finns också på menyn Visa.

En panel som inte är öppen visas inte i fönstret. Välj dess objekt på menyn Visa för att visa den. Stängningsknappen i panelens namnlist döljer den igen. En panel som du har dolt öppnas på sin egen sida igen, till exempel Terminal längst ned. I ett nytt fönster är panelen Disposition dold på vänster sida, och panelerna Sökresultat, Bokmärken och Definitionsvy är dolda längst ned.

Enligt källkoden har en panels namnlist tre knappar:

- Pilen öppnar en meny med kommandona Flytande, Koppla loss till fönster, Docka, Dölj automatiskt och Dölj. Kontrollera de exakta namnen på skärmen.
- Nålen slår på och av dölj automatiskt. En panel som döljs automatiskt fälls ihop mot fönstrets kant.
- Krysset stänger panelen.

Dra en panel till en annan sida av fönstret eller låt den flyta. Dockningsbiblioteket stöder detta och ingenting i OpenDevelop stänger av det; det har inte provats. Det finns inget kommando som återställer en enstaka panel.

På macOS och Linux kan du också dra ut en panel eller ett dokument till ett flytande fönster, flytta det fönstret i dess enda flik och docka det igen, även i ett annat flytande fönster. Med Wayland på Linux kan ett program inte välja var dess fönster ska ligga. En flytande panel öppnas därför igen på en plats som systemet väljer; dess storlek, dockning och automatiska döljning behålls.

När du stänger den sista fliken i en grupp eller ett fönster blir det dokument som du använde innan aktivt, så att kommandona på menyn **Fönster** fortsätter att vara tillgängliga.

## Layouter {#layouts}

En layout är arrangemanget av panelerna, sparat under ett namn. Layouterna finns på menyn **Fönster** i OpenDevelop 6.0:

| Menyobjekt | Vad det gör |
|---|---|
| **Spara fönsterlayout...** | Sparar det nuvarande arrangemanget under ett namn som du skriver. |
| **Tillämpa fönsterlayout** | En undermeny. Den listar **Standardlayout**, **Dekompilatorlayout** och **Endast dokument**, och sedan de layouter som du har sparat. |
| **Hantera fönsterlayouter...** | Öppnar ett fönster för dina sparade layouter. |
| **Återställ fönsterlayout** | Går tillbaka till standardarrangemanget. |

Från 6.0.1 får du tillbaka din egen uppställning efter **Endast dokument** eller en sparad layout genom att välja den förbockade layouten igen. Ändringar som du har gjort i panelerna under tiden går förlorade.

Den äldre listan i verktygsfältet som sade **Standardlayout**, och posten **&lt;Redigera&gt;** med dess fönster **Redigera layouter**, finns inte i den här versionen.

Dessa steg provades med en testversion av 6.0.0 på macOS genom utvecklingsmiljöns automatisering, som gör det som menyobjekten gör utan deras fönster. Jag öppnade inte **Spara fönsterlayout...**, **Hantera fönsterlayouter...** eller undermenyn **Tillämpa fönsterlayout** med musen; namnen i undermenyn kommer från automatiseringens menylista:

- Med panelerna Projekt, Egenskaper och Uppgiftslista öppna sparade jag layouten som `Mine`. Sedan dolde jag varje panel. Fönstret visade bara verktygsfälten och redigeringsytan. Att tillämpa `Mine` tog tillbaka de tre panelerna där de var.
- **Endast dokument** dolde varje panel på samma sätt.
- Att byta namn på en layout och att ta bort den fungerade, och den sparade listan följde med. Att tillämpa ett namn som inte finns rapporterade ett misslyckande och ändrade ingenting.
- **Återställ fönsterlayout** satte tillbaka flikarna Projekt, Enhetstester och Verktyg till vänster, panelen Egenskaper till höger och behöll Uppgiftslista längst ned, som i Standardlayout. Den öppna panelen Uppgiftslista förblev öppen.

Mer från samma version:

- En layout som jag sparade listades fortfarande efter att jag stängt utvecklingsmiljön och startat den igen med samma inställningsmapp, och att tillämpa den rapporterade att det lyckades.
- Att byta till **Dekompilatorlayout** placerade flikarna Projekt, Verktygslåda och Enhetstester till vänster, panelen Sök ovanför redigeraren, flikarna Egenskaper och Chatt till höger och panelerna Analysera, Fellista, Utdata och Uppgiftslista längst ned.
- Jag felsökte ett litet konsolprogram till en brytpunkt. Under sessionen hette den aktiva layouten Debug, och när jag hade stoppat sessionen var den Default igen.

Vad jag inte har provat: att öppna **Spara fönsterlayout...** och **Hantera fönsterlayouter...** med musen. När jag körde de kommandona från utvecklingsmiljöns automatisering visades inget fönster, så jag kunde inte se hur de ser ut. Själva menyerna är popupfönster som mitt testverktyg inte kan klicka på.

## Helskärm {#full-screen}

**Visa > Fullskärm** gör att fönstret täcker hela den primära skärmen utan ram. Välj det igen för att lämna. Det har inget kortkommando. Detta kommer från källkoden; hur det ser ut på macOS har inte kontrollerats.

## Var layouter lagras {#where-layouts-are-stored}

De sparade layouterna är filer i mappen `layouts/saved` i inställningsmappen. En fil, `Index.xml`, listar dem, och varje layout är en fil med ett genererat namn, till exempel `27bb7569974c484eadfeae97ace0019a.xml`. Det inbyggda arrangemanget är `layouts/Default.xml`.

| System | Inställningsmapp |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Jag har bara tittat på filerna i inställningsmappen för en testkörning på macOS; mapparna för Windows och Linux kommer från källkoden. Startalternativet `-configdir:<folder>` flyttar hela inställningsmappen.
