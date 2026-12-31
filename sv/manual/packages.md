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
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

Paketet återställs nästa gång du bygger. **Projekt > Återställ paket** laddar ned de paket som ett projekt refererar till utan att bygga. Fram till dess säger fliken **Installerade** ”Not restored yet” för paketet.

**Återställ paket** använder det SDK som du har valt under **Verktyg > Inställningar > Allmänt > .NET SDK**. Det körs inte i [Begränsat läge](workspace-trust.md). Jag provade båda på macOS.

## Ta bort eller uppdatera ett paket {#remove-or-update-a-package}

Fliken **Installerade** listar projektets paket. Tryck på **Ta bort** på en rad för att ta bort ett paket; dess rad tas bort ur projektfilen. Fliken **Uppdateringar** listar de paket som har en nyare version. Den var tom i testet, så uppdatering har inte provats.

Fönstret har fler flikar: **Senaste**, **Beroenden**, **Konsolidera** och **Centrala paket**. De har inte provats.

## Paketkällor {#package-sources}

Listrutan ovanför sökrutan väljer var sökningen letar. Listan är den under **Verktyg > Inställningar > Pakethantering > Paketkällor**. Markera **Inkludera förhandsversioner** för att se förhandsversioner; detta har inte provats.

## Kontrollen av signaturer {#signatures}

NuGet kontrollerar signaturen för ett paket innan det installeras. När kontrollen misslyckas på din dator trots att paketet är bra kan du stänga av den, på macOS och Linux: markera **Kontrollera inte signaturerna för NuGet-paket** under **Verktyg > Inställningar > Pakethantering > Allmänt**. Utan kontrollen märker ingen ett förfalskat eller ändrat paket, så låt den vara på om du inte behöver detta. På Windows kontrollerar NuGet alltid. Jag har inte provat det alternativet.

## Pakethanteringskonsolen {#the-package-manager-console}

**Visa > Pakethanteringskonsol** öppnar en flik i panelen **Terminal** med namnet ”Package Manager Console” och projektets namn. Den öppnades och visade en tom prompt. Vad den tar emot har inte provats.
