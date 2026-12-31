# iOS-apps: bouwen en in de Simulator uitvoeren

Deze pagina loopt een kleine iOS-app door, van het sjabloon tot de iOS Simulator, eerst met de opdrachtregel en daarna met **Foutopsporing** in OpenDevelop. U hebt een Mac nodig: de iOS-hulpprogramma’s gebruiken Xcode.

![De sjabloon-app die in de iOS Simulator draait](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Uw eerste mobiele app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Wat u eerst nodig hebt {#what-you-need-first}

- Een Mac waarop **Xcode** is geïnstalleerd en één keer is geopend, zodat de licentie is geaccepteerd en de simulators zijn geïnstalleerd.
- De .NET **iOS-workload**: `dotnet workload install ios`. Controleer met `dotnet workload list`.
- OpenDevelop heeft voor de Simulator geen ondertekeningsidentiteit of Apple-account nodig. Een echt apparaat wel: zie [Debuggen op een iPhone of iPad](#debug-on-an-iphone-or-ipad).

## De app maken en bouwen {#create-and-build-the-app}

In een terminal:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

De eerste build duurde ongeveer een minuut. Ze gaf één waarschuwing, dat het Xamarin-instellingenbestand `Settings.plist` verouderd is; de build slaagde toch. De app staat in `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Gebruik op een Intel-Mac `iossimulator-x64`.

Om hem met de hand op een Simulator te zetten:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

De app toonde "Hello, iOS!".

## Uitvoeren vanuit OpenDevelop {#run-it-from-opendevelop}

1. Kies **Bestand > Openen** en selecteer `IosApp.csproj`. OpenDevelop maakt er een `IosApp.sln` naast.
2. Onder **Foutopsporing > iOS Simulator** zijn de keuzes **Automatisch** en elke simulator die `xcrun simctl` vermeldt, elk met de iOS-versie. De opgestarte simulator heeft een stip. Kies er een of laat **Automatisch** staan.
3. Kies **Foutopsporing > Uitvoeren** (F5). De uitvoer **Foutopsporing** toont de build, dan "Installing on iPhone 17 (iOS 27.2)...", en de app start in de Simulator met de debugger gekoppeld.

**Heb de eerste keer geduld.** Met **Automatisch** koos OpenDevelop een iPhone 17 met iOS 27.2 die nooit was opgestart. De installatiestap duurde ongeveer vijf minuten voordat de app verscheen, en de uitvoer **Foutopsporing** toonde in die tijd niets nieuws. Een eerder opgestarte simulator en een tweede uitvoering waren veel sneller: de build alleen duurde zeven seconden. Als het wachten u zorgen baart, start de simulator dan één keer zelf op (`xcrun simctl boot ...` en `xcrun simctl bootstatus ... -b`) vóór de eerste uitvoering.

## Debuggen op een iPhone of iPad {#debug-on-an-iphone-or-ipad}

De app is daar geen proces van uw Mac, dus de debugger kan er niet van buitenaf aan koppelen. OpenDevelop zet een kleine agent (`SharpDbg.IosAgent`) in de app. De agent draait in de app en praat met de IDE via de USB-kabel of via wifi.

**Wat u nodig hebt.**

- Alles hierboven, en het apparaat gekoppeld met de Mac. Verbind het met een USB-kabel of zet het in hetzelfde netwerk als de Mac.
- Een Apple-account waarmee Xcode is aangemeld. Een gratis account is genoeg om uw app uit te proberen: zie [De app ondertekenen](#sign-the-app).

**Stappen.**

1. Onder **Foutopsporing > iOS-apparaat**, of in de vervolgkeuzelijst naast **Uitvoeren** op de werkbalk, staan de gekoppelde apparaten die `devicectl` kent naast de simulators. Een stip markeert een apparaat dat bereikbaar is, via kabel of via wifi. Kies uw apparaat. De keuze wordt bij het project bewaard. Als de app nog geen geldig inrichtingsprofiel voor het apparaat heeft, vraagt OpenDevelop [hoe u hem wilt ondertekenen](#sign-the-app) wanneer u op F5 drukt.
2. Druk op F5. OpenDevelop bouwt de app voor `ios-arm64` met de agent erin, zodat de iOS SDK beide ondertekent. Het start de app met `devicectl` en maakt verbinding met de agent. Als er een kabel is aangesloten, gebruikt het de kabel. De uitvoer van de app verschijnt in het venster **Foutopsporing**.
3. Stel onderbrekingspunten in, stap en bekijk variabelen. **Foutopsporing > Proces stoppen** beëindigt de app op het apparaat.

**Goed om te weten.**

- **iOS beëindigt een app die ongeveer 20 seconden nodig heeft om te starten,** en tijd op een onderbrekingspunt telt mee. Toen ik langer dan dat in `FinishedLaunching` stopte, was de app verdwenen en eindigde de foutopsporingssessie. Na het starten is er geen zo’n limiet: ik hield de app 40 seconden op een onderbrekingspunt in een timer en hij ging verder.
- **Automatisch** betekent altijd een simulator. Een apparaat dat u hebt gekozen en dat niet is verbonden, is een fout. OpenDevelop kiest nooit een ander voor u.
- De app wacht tot 15 seconden tot de IDE verbinding maakt, omdat iOS een app beëindigt die te lang nodig heeft om te starten.
- Via wifi gebruikt de debugger de versleutelde tunnel die macOS tussen de Mac en een gekoppeld apparaat onderhoudt. De debugpoort staat niet open voor anderen in het netwerk.
- Koppelen aan een app die al op het apparaat draait, wordt niet ondersteund.
- Als F5 direct nadat u de oplossing hebt geopend mislukt met `NETSDK1047`, druk er dan nogmaals op. Dat is mij één keer gebeurd.

**Wat werkt, en wat niet.** Ik heb dit uitgeprobeerd op een iPad Pro (10,5 inch) met iOS 17.7 via USB, vanaf een Mac met Apple silicon en Xcode 27.2, op een ontwikkelbuild.

| Werkt | Werkt niet op een apparaat |
|---|---|
| Onderbrekingspunten, ook een dat u toevoegt terwijl de app draait, functieonderbrekingspunten en een logboekbericht op een onderbrekingspunt | Een nieuwe waarde in het venster **Lokale variabelen** |
| Stap over, in en uit, en **Onderbreken** | De volgende instructie instellen |
| Lokale variabelen, de leden van een object, Auto en waarden in de editor | Geheugen, Registers en Disassembly |
| Een expressie evalueren, ook een die een methode aanroept of een waarde toewijst, zoals `count = 5` | |
| Aanroepstack, threads, parallelle stacks en geladen modules | |
| Stoppen op een afgehandelde uitzondering, met het type en bericht op een kaart | |
| De uitvoer van de app, **Uitvoeren zonder foutopsporing** en opnieuw starten terwijl een app al draait | |
| **Opnieuw starten**, dat het project bouwt en de app opnieuw start. Het duurde 100 seconden | |

**Via wifi** zijn deze op één iPad met iOS 17.7 getest: starten, een onderbrekingspunt, lokale variabelen, een logboekbericht op een onderbrekingspunt, **Opnieuw starten** en **Proces stoppen**.

**Niet uitgeprobeerd:** een iPhone, nieuwere versies van iOS, de Release-configuratie, voorwaarden op onderbrekingspunten en een apparaat dat niet is verbonden.

## De app ondertekenen {#sign-the-app}

Apple laat een app alleen op een apparaat draaien als een team deze heeft ondertekend. De teams komen uit de accounts in Xcode, omdat Apple alleen Xcode laat aanmelden bij een Apple-account.

**Extra > Opties > Hulpprogramma's > iOS-ondertekening** toont de teams van Xcode. Als het uwe er niet bij staat, klikt u op de knop **Inloggen met Xcode** naast **Teams**. Het venster leidt u door de aanmelding en is klaar wanneer Xcode een nieuw team heeft. U voert het wachtwoord in Xcode in; OpenDevelop ziet het niet. Meld u af in Xcode om een team te verwijderen.

| Account | Goed om te weten |
|---|---|
| Gratis | Een profiel is 7 dagen geldig, en er kunnen hoogstens 3 zulke apps op een apparaat staan |
| Een team van het Apple Developer Program (betaald) | OpenDevelop maakt ook een ontwikkelcertificaat en registreert het apparaat wanneer die ontbreken |

Wanneer u een app start die geen geldig profiel voor het apparaat heeft, wordt het venster **Ondertekenen voor een iOS-apparaat** geopend:

1. Kies het team.
2. Controleer de **App-ID**, zoals `com.example.app`. Deze mag niet van een ander team zijn.
3. Kies **Aanmaken en doorgaan**.

Dit maakt de app-ID en een ontwikkelprofiel in uw Apple-account. **Een simulator gebruiken** start de app deze keer in plaats daarvan in de simulator.

- Met **Automatisch vernieuwen na het verlopen** maakt OpenDevelop bij de volgende start na het verlopen van het oude een nieuw profiel. Kies **Alleen bestaande gebruiken** onder **Inrichtingsprofielen** in de opties om te voorkomen dat het profielen maakt.
- OpenDevelop bewaart het team en de app-ID in uw eigen instellingen van het project, niet in het projectbestand.
- Een project dat een eigen `CodesignKey` of `CodesignProvision` noemt, blijft zoals het is.
- Een sleutel van App Store Connect is hier niet nodig. Die is alleen voor [Mac-toepassingen](publishing.md#macos).

De aanmelding met Xcode is op een Mac uitgeprobeerd. De ontwikkelaars hebben ook een profiel laten maken voor een app die daarna op een iPad draaide. Dat deden ze met een opdracht, niet met F5 en het venster **Ondertekenen voor een iOS-apparaat**, dat niet is uitgeprobeerd.

## Wat is uitgeprobeerd {#what-was-tried}

Op macOS (Apple silicon) met Xcode 27.2, de iOS-workload 27.2, OpenDevelop 6.0 en het sjabloon hierboven: de build, installatie en start vanaf de opdrachtregel op een iOS 26.5-simulator; en **Foutopsporing > Uitvoeren** in de IDE, dat bouwde, op een iOS 27.2-simulator installeerde en "debugging" bereikte terwijl de app draaide. **Niet uitgeprobeerd:** onderbrekingspunten in een iOS-app in de Simulator, Hot Reload, release-builds en de App Store, een Intel-Mac, MAUI-apps voor iOS (zie [Designers](designers.md) voor de MAUI-designer).
