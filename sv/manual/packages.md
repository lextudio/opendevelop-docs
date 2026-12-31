# NuGet-paket

Ett NuGet-paket är ett bibliotek som du lägger till i ett projekt. OpenDevelop lägger till, uppdaterar och tar bort paket i fönstret **Hantera paket** och skriver resultatet i projektfilen.

Dessa steg provades på macOS med ett Windows Forms-projekt och paketkällan nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Använd ett NuGet-paket](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Lägg till ett paket {#add-a-package}

1. Markera projektet i panelen **Projekt**.
2. Välj **Projekt > Hantera paket...**. Fönstret öppnas med fliken **Tillgängliga** och en lista över populära paket.
3. Skriv ett namn i sökrutan och tryck på Retur, eller välj ett paket i listan. Rutan till höger visar detaljer om det valda paketet, till exempel författare, version, licens och beroenden.
4. Tryck på **Lägg till** på paketets rad.

![Fönstret Hantera paket med fliken Tillgängliga](../../manual/images/manage-packages.png)

OpenDevelop lägger till en rad i projektfilen, till exempel:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

Paketet återställs nästa gång du bygger. **Projekt > Återställ paket** laddar ned de paket som ett projekt refererar till utan att bygga. Fram till dess säger fliken **Installerade** ”Not restored yet” för paketet.

**Återställ paket** använder det SDK som du har valt under **Verktyg > Inställningar > Allmänt > .NET SDK**. Det körs inte i [Begränsat läge](workspace-trust.md). Jag provade båda på macOS.

## Ta bort eller uppdatera ett paket {#remove-or-update-a-package}

Fliken **Installerade** listar projektets paket. Tryck på **Ta bort** på en rad för att ta bort ett paket; dess rad tas bort ur projektfilen. Fliken **Uppdateringar** listar de paket som har en nyare version. Den var tom i testet, så uppdatering har inte provats.

Fönstret har fler flikar: **Senaste**, **Beroenden**, **Konsolidera** och **Centrala paket**. De har inte provats.

## Paket för hela lösningen {#solution-packages}

Från 6.0.1 fungerar **Hantera paket** även på alla projekt samtidigt. Markera lösningen i panelen **Projekt**, högerklicka på den och välj **Hantera paket...**. Det fungerar på projekt i SDK-stil. En lösning med ett enda projekt räknas som det projektet.

- **Installerade** har en rad för varje paket, med den högsta version som något projekt använder. Detaljerna listar projekten och deras versioner.
- **Uppdateringar** listar ett paket så snart ett projekt ligger efter. **Uppdatera alla** uppdaterar alla projekt som ligger efter.
- **Hantera** på en rad listar projekten, vart och ett med en kryssruta. I **Installerade** och **Tillgängliga** betyder en bock att projektet har paketet: markera rutan för att installera paketet, avmarkera den för att ta bort det. Ett projekt som har paketet behåller sin version. Använd **Uppdateringar** eller **Konsolidera** för att ändra versionen. I **Uppdateringar** kan du bara markera projekt som har en äldre version.

Om din lösning har sina versioner i `Directory.Packages.props` ändrar en uppdatering den delade versionen. Den gäller då även för projekt som du inte markerade, och de återställs vid sitt nästa bygge. Ett projekt med `VersionOverride` ändrar bara sin egen version. Dessa versioner visas också i pakethanteraren, i panelen **Projekt** och i panelen **Egenskaper**.

Ett projekt med flera `PackageReference`-poster för ett och samma paket, till exempel en för varje målramverk, uppdateras inte. Meddelandet säger att du ska redigera projektfilen. `packages.config` stöds inte här.

## Medan en åtgärd körs {#package-operations}

Från 6.0.1 visar raden längst ned i fönstret vad som händer, med en förloppsindikator ovanför. Den anger varje ändring och dess nummer, till exempel **Uppdaterar Serilog till 4.4.2 i Lib (2 av 4)**. Först ändras alla projekt och sedan återställs de tillsammans. Under återställningen visar raden tiden och den sista raden i utdata.

Tryck på **Avbryt** bredvid raden, eller på Escape, för att stoppa. Det som är återställt då finns kvar, och resten återgår. Att stänga fönstret avbryter inte.

Om ett projekt inte kan återställas blir dess fil som den var innan, precis som i Visual Studio. De andra projekten förblir ändrade. I `Directory.Packages.props` återgår de versioner som det misslyckade projektet använder, för alla projekt. OpenDevelop skriver inte över en fil som har andra ändringar, och meddelandet säger det.

## Paketkällor {#package-sources}

Listrutan ovanför sökrutan väljer var sökningen letar. Listan är den under **Verktyg > Inställningar > Pakethantering > Paketkällor**. Markera **Inkludera förhandsversioner** för att se förhandsversioner; detta har inte provats.

## Kontrollen av signaturer {#signatures}

NuGet kontrollerar signaturen för ett paket innan det installeras. När kontrollen misslyckas på din dator trots att paketet är bra kan du stänga av den, på macOS och Linux: markera **Kontrollera inte signaturerna för NuGet-paket** under **Verktyg > Inställningar > Pakethantering > Allmänt**. Utan kontrollen märker ingen ett förfalskat eller ändrat paket, så låt den vara på om du inte behöver detta. På Windows kontrollerar NuGet alltid. Jag har inte provat det alternativet.

## Pakethanteringskonsolen {#the-package-manager-console}

**Visa > Pakethanteringskonsol** öppnar en flik i panelen **Terminal** med namnet ”Package Manager Console” och projektets namn. Den öppnades och visade en tom prompt. Vad den tar emot har inte provats.
