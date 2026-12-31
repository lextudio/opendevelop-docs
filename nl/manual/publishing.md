# Een programma publiceren

Wanneer uw programma klaar is voor anderen, kan OpenDevelop maken wat zij installeren: een schijfkopie voor macOS, een pakket voor Windows of Linux, een Android-app of een map voor een webserver.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een OpenAvalon-app publiceren](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Wat u kunt maken {#formats}

| Resultaat | Voor | Gemaakt op |
|---|---|---|
| Schijfkopie (`.dmg`) of toepassing (`.app`, ook als `.zip`) | macOS | macOS |
| Pakket (`.msix`) | Windows, en de Microsoft Store | Windows |
| Pakket (`.deb`) | Debian en Ubuntu | Linux of macOS |
| Bundel (`.aab`) of bestand voor directe installatie (`.apk`) | Android, en Google Play | Elk systeem |
| Map voor een webserver | Browsers | Elk systeem |

De opdracht is er voor programma’s die OpenAvalon gebruiken, voor Uno Platform-programma’s voor desktops en voor Android- en browserprojecten. De pakketten voor Windows en Linux hebben `OpenAvalon.Sdk` 12.0.0-preview.236 of nieuwer nodig.

Andere programma’s met vensters krijgen alleen de indelingen voor macOS, en alleen als ze op een gewoon framework zoals `net10.0` zijn gericht. Een project voor Microsoft WPF of Windows Forms, met een doel zoals `net10.0-windows`, heeft de opdracht niet: gebruik `dotnet publish` in de [Terminal](terminal.md). Een ASP.NET Core-project heeft [**Publiceren naar map...**](web-projects.md#publish).

## Publiceren {#publish}

1. Klik in het venster **Projecten** met de rechtermuisknop op het project en kies **Publiceren…**.
2. **Wat er wordt gemaakt:** kies het resultaat. Wat niet op uw computer kan worden gemaakt, is grijs, met de reden.
3. **Over de toepassing:** voer de naam, de app-ID, zoals `com.example.notes`, en de versie in. Voer voor een `.deb` ook de **Beheerder** in, als `Name <name@example.com>`. Iedereen die het pakket krijgt, kan het lezen. Deze waarden worden in het projectbestand opgeslagen.
4. **Opties:** kies de processor en [de handtekening](#signing). Deze keuzes zijn van u en wijzigen het project niet.
5. Kies de **Map voor het resultaat** en start. Een ouder resultaat in die map blijft behouden.
6. De laatste pagina toont de stappen, met een vinkje en de tijd van elk. Wanneer het klaar is, opent **In map tonen** de map.

Als het mislukt, toont het venster **Uitvoer** waarom.

De laatste pagina toont ook de opdracht: het is één `dotnet publish` met eigenschappen. Kopieer die om hetzelfde in een script of in CI te doen. Wachtwoorden staan er niet in.

Op macOS maakt **Aanpassen…** bestanden in het project, zoals `Platforms/macOS/Info.plist`, waarin u meer informatie kunt toevoegen. Ze worden vanaf dan gebruikt.

## Hebt u een handtekening nodig? {#signing}

Een handtekening vertelt het systeem wie het programma heeft gemaakt. Voor een eerste test kunt u zonder eigen handtekening:

| Voor | Zonder eigen handtekening | Met handtekening |
|---|---|---|
| macOS | macOS blokkeert de download eerst. Gebruikers staan die toe in **System Settings > Privacy & Security** | Het wordt normaal geopend, nadat Apple het heeft gecontroleerd |
| Windows | De Microsoft Store neemt het pakket en ondertekent het zelf. Buiten de Store installeert Windows het niet | Windows installeert het waar het certificaat wordt vertrouwd |
| Linux | Een `.deb` wordt niet ondertekend | |
| Android | Een sleutel voor tests, alleen voor proeven | Google Play neemt het |

Sleutels en certificaten zijn van u en niet van het project. Ze staan in **Extra > Opties > Hulpprogramma's**, op een pagina voor elk soort. Wachtwoorden worden bewaard in de opslag voor geheimen van uw systeem. Een Linux-computer zonder zo’n opslag vraagt elke keer om het wachtwoord.

### macOS {#macos}

U hebt een betaald lidmaatschap van het Apple Developer Program en een sleutel van App Store Connect nodig. Kies **Team toevoegen** naast **Handtekening** en volg de stappen. De sleutel heeft de toegang **Admin** nodig, en Apple biedt het bestand ervan maar één keer aan, dus bewaar het op een veilige plek. OpenDevelop bewaart het in de sleutelhanger van de Mac. Dit is niet de aanmelding met Xcode die [iOS-apps](ios-apps.md#sign-the-app) gebruiken.

Als uw Mac nog geen certificaat **Developer ID Application** heeft, leidt OpenDevelop u door de aanvraag. Daarna ondertekent het het programma, stuurt het ter controle naar Apple en hecht het antwoord aan het resultaat.

De stappen op de laatste pagina zijn ondertekenen, de schijfkopie maken, deze naar Apple sturen, wachten op de controle van Apple en het antwoord hechten. Tijdens het ondertekenen telt het de bestanden, zoals "60 / 87". De controle van Apple duurt meestal een paar minuten, soms langer.

- Als macOS om het wachtwoord van uw sleutelhanger vraagt, selecteert u **Always Allow**. Anders vraagt het opnieuw voor elk bestand.
- macOS kan geen toepassing ondertekenen die naast het programma, in `Contents/MacOS`, een map met een punt in de naam heeft. OpenDevelop zegt dat bij het begin. Zulke mappen horen in `Contents/Resources`.

Gebruik voor een toepassing die u al hebt gebouwd **Extra > Mac-toepassing ondertekenen…**. Het werkt op een kopie en wijzigt de toepassing zelf niet.

### Windows {#windows}

**Windows-ondertekening** toont uw certificaten voor het ondertekenen van code. Als de sleutel op een ondertekeningstoken staat, kan een venster van het token om de pincode vragen.

**Testcertificaat maken…** maakt een certificaat dat één jaar geldig is. OpenDevelop bewaart het in een bestand, niet in het certificaatarchief van Windows. Windows installeert een daarmee ondertekend pakket alleen op computers waar het certificaat wordt vertrouwd: kies **Certificaat opslaan…**, neem het bestand daarheen mee en vertrouw het zelf. OpenDevelop doet dat niet.

Kies voor de Microsoft Store **Niet ondertekend, voor de Microsoft Store** en voer de **Uitgever** in die Partner Center toont.

### Android {#android}

**Android-ondertekening** bevat uw sleutels. **Android-sleutel toevoegen…** maakt een nieuwe of neemt er een uit een bestand.

::: warning Bewaar een kopie van de sleutel
Elke update van een app heeft dezelfde sleutel nodig als voorheen. Als u de sleutel of het wachtwoord kwijtraakt, kunt u de app mogelijk niet bijwerken. Gebruik **Kopie opslaan…**.
:::

Een sleutel uit de lijst verwijderen verwijdert het bestand niet.

## Wat is uitgeprobeerd {#what-was-tried}

De ontwikkelaars hebben deze vóór de release van 6.0.0 uitgeprobeerd:

| Resultaat | Wat is uitgeprobeerd |
|---|---|
| `.msix` | Met de wizard gemaakt op Windows x64, niet ondertekend. Het programma erin start; het pakket is niet geïnstalleerd |
| `.deb` | Met de wizard gemaakt op Ubuntu 26.04 op ARM64 en de inhoud gecontroleerd. Het programma start. Installeren met `apt` is niet uitgeprobeerd |
| `.app` en `.zip` | Gemaakt op macOS met dezelfde opdracht, zonder certificaat. Het programma is niet gestart |
| `.apk` | Ondertekend met een sleutel die OpenDevelop heeft gemaakt en gecontroleerd met `apksigner` van Google. Niet geïnstalleerd |
| `.dmg`, `.aab`, map voor een webserver | Niet uitgeprobeerd |
| Pagina’s voor Android- en Windows-sleutels | Een Android-sleutel toevoegen, opslaan en verwijderen, op Windows en Ubuntu |

Ondertekenen met een echt certificaat van Apple is één keer uitgeprobeerd in **Mac-toepassing ondertekenen**. Het certificaat werkte, maar macOS weigerde de toepassing, omdat ze naast het programma een map met een punt in de naam had. De controle van Apple is niet vanuit dit venster of vanuit **Publiceren…** uitgeprobeerd.
