# iOS-appar: bygg och kör i simulatorn

Den här sidan går igenom en liten iOS-app, från mallen till iOS-simulatorn, först med kommandoraden och sedan med **Felsök** i OpenDevelop. Det krävs en Mac: iOS-verktygen använder Xcode.

![Mallappen som körs i iOS-simulatorn](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Vad du behöver först {#what-you-need-first}

- En Mac med **Xcode** installerat och öppnat en gång, så att det har godkänt sin licens och installerat simulatorerna.
- .NET-**arbetsbelastningen för iOS**: `dotnet workload install ios`. Kontrollera med `dotnet workload list`.
- OpenDevelop behöver ingen signeringsidentitet eller något Apple-konto för simulatorn. Det gör en fysisk enhet: se [Felsök på en iPhone eller iPad](#debug-on-an-iphone-or-ipad).

## Skapa och bygg appen {#create-and-build-the-app}

I en terminal:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

Det första bygget tog ungefär en minut. Det skrev ut en varning, att Xamarin-inställningsfilen `Settings.plist` är föråldrad; bygget lyckades ändå. Appen finns i `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. På en Intel-Mac använder du `iossimulator-x64`.

För att lägga den i en simulator för hand:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

Appen visade ”Hello, iOS!”.

## Kör den från OpenDevelop {#run-it-from-opendevelop}

1. Välj **Arkiv > Öppna** och markera `IosApp.csproj`. OpenDevelop skapar en `IosApp.sln` bredvid.
2. Under **Felsök > iOS Simulator** är valen **Automatisk** och alla simulatorer som `xcrun simctl` listar, var och en med sin iOS-version. Den som är startad har en punkt. Välj en, eller lämna **Automatisk**.
3. Välj **Felsök > Kör** (F5). Utdata för **Felsök** visar bygget, sedan ”Installing on iPhone 17 (iOS 27.2)...”, och appen startar i simulatorn med felsökaren ansluten.

**Ha tålamod första gången.** Med **Automatisk** valde OpenDevelop en iPhone 17 med iOS 27.2 som aldrig hade startats. Installationssteget tog ungefär fem minuter innan appen visades, och utdatan för **Felsök** visade inget nytt under tiden. En simulator som hade startats förut, och en andra körning, gick mycket snabbare: enbart bygget tog sju sekunder. Om väntan oroar dig kan du starta simulatorn en gång själv (`xcrun simctl boot ...` och `xcrun simctl bootstatus ... -b`) före den första körningen.

## Felsök på en iPhone eller iPad {#debug-on-an-iphone-or-ipad}

Där är appen ingen process på din Mac, så felsökaren kan inte ansluta till den utifrån. OpenDevelop lägger in en liten agent (`SharpDbg.IosAgent`) i appen. Agenten körs inuti appen och talar med utvecklingsmiljön via USB-kabeln eller via wifi.

**Vad du behöver.**

- Allt ovan, och enheten parkopplad med Macen. Anslut den med en USB-kabel, eller ha den i samma nätverk som Macen.
- Ett Apple-konto som Xcode är inloggat med. Ett kostnadsfritt räcker för att prova din app: se [Signera appen](#sign-the-app).

**Steg.**

1. Under **Felsök > iOS-enhet**, eller i listrutan bredvid **Kör** i verktygsfältet, listas de parkopplade enheter som `devicectl` känner till bredvid simulatorerna. En punkt markerar en som går att nå, via kabel eller wifi. Välj din enhet. Valet sparas med projektet. Om appen ännu inte har någon giltig provisioneringsprofil för enheten frågar OpenDevelop [hur den ska signeras](#sign-the-app) när du trycker på F5.
2. Tryck på F5. OpenDevelop bygger appen för `ios-arm64` med agenten inuti, så att iOS SDK signerar båda. Det startar appen med `devicectl` och ansluter till agenten. Med en kabel inkopplad använder det kabeln. Appens utdata visas i panelen **Felsök**.
3. Ange brytpunkter, stega och titta på variabler. **Felsök > Stoppa process** avslutar appen på enheten.

**Bra att veta.**

- **iOS avslutar en app som tar ungefär 20 sekunder att starta,** och tiden vid en brytpunkt räknas. När jag stannade i `FinishedLaunching` längre än så var appen borta och felsökningssessionen slut. Efter starten finns ingen sådan gräns: jag höll appen vid en brytpunkt i en timer i 40 sekunder och den fortsatte.
- **Automatisk** betyder alltid en simulator. En enhet som du har valt och som inte är ansluten är ett fel. OpenDevelop väljer aldrig en annan åt dig.
- Appen väntar upp till 15 sekunder på att utvecklingsmiljön ska ansluta, eftersom iOS avslutar en app som tar för lång tid att starta.
- Via wifi använder felsökaren den krypterade tunnel som macOS håller mellan Macen och en parkopplad enhet. Felsökningsporten är inte öppen för andra i nätverket.
- Att ansluta till en app som redan körs på enheten stöds inte.
- Om F5 direkt efter att du öppnat lösningen misslyckas med `NETSDK1047` trycker du en gång till. Det hände mig en gång.

**Vad som fungerar och inte.** Jag provade detta på en iPad Pro (10,5 tum) med iOS 17.7 via USB, från en Mac med Apple silicon och Xcode 27.2, med ett utvecklingsbygge.

| Fungerar | Fungerar inte på en enhet |
|---|---|
| Brytpunkter, även en som du lägger till medan appen körs, funktionsbrytpunkter och ett loggmeddelande på en brytpunkt | Ett nytt värde i fönstret **Lokala variabler** |
| Stega över, in och ut, samt **Bryt** | Att ange nästa instruktion |
| Lokala variabler, medlemmarna i ett objekt, Automatiska och värden i redigeraren | Minne, Register och Disassemblering |
| Utvärdera ett uttryck, även ett som anropar en metod eller tilldelar ett värde, till exempel `count = 5` | |
| Anropsstack, trådar, parallella stackar och inlästa moduler | |
| Att stanna vid ett hanterat undantag, med dess typ och meddelande på ett kort | |
| Appens utdata, **Kör utan felsökare** och att starta om en app som redan körs | |
| **Starta om**, som bygger projektet och startar appen igen. Det tog 100 sekunder | |

**Via wifi** testades följande på en iPad med iOS 17.7: start, en brytpunkt, lokala variabler, ett loggmeddelande på en brytpunkt, **Starta om** och **Stoppa process**.

**Inte provat:** en iPhone, nyare versioner av iOS, Release-konfigurationen, villkor på brytpunkter och en enhet som inte är ansluten.

## Signera appen {#sign-the-app}

Apple låter en app köras på en enhet bara när ett team har signerat den. Teamen kommer från kontona i Xcode, eftersom Apple bara låter Xcode logga in på ett Apple-konto.

**Verktyg > Inställningar > Verktyg > iOS-signering** listar Xcodes team. Om ditt inte finns där klickar du på knappen **Logga in med Xcode** bredvid **Team**. Fönstret leder dig genom inloggningen och blir klart när Xcode har ett nytt team. Du anger lösenordet i Xcode; OpenDevelop ser det inte. För att ta bort ett team loggar du ut i Xcode.

| Konto | Bra att veta |
|---|---|
| Kostnadsfritt | En profil gäller i 7 dagar, och högst 3 sådana appar kan finnas på en enhet |
| Ett team i Apple Developer Program (betalt) | OpenDevelop skapar även ett utvecklingscertifikat och registrerar enheten, när de saknas |

När du startar en app som inte har någon giltig profil för enheten öppnas fönstret **Signera för en iOS-enhet**:

1. Välj teamet.
2. Kontrollera **Program-ID**, till exempel `com.example.app`. Det får inte tillhöra ett annat team.
3. Välj **Skapa och fortsätt**.

Detta skapar program-ID:t och en utvecklingsprofil i ditt Apple-konto. **Använd en simulator** startar i stället appen där den här gången.

- Med **Förnya automatiskt när den går ut** skapar OpenDevelop en ny profil vid nästa start efter att den gamla har gått ut. Vill du inte att det skapar profiler väljer du **Använd bara befintliga** under **Provisioneringsprofiler** i inställningarna.
- OpenDevelop sparar teamet och program-ID:t i dina egna inställningar för projektet, inte i projektfilen.
- Ett projekt som anger egen `CodesignKey` eller `CodesignProvision` lämnas som det är.
- En nyckel för App Store Connect behövs inte här. Den används bara för [Mac-program](publishing.md#macos).

Inloggningen med Xcode provades på en Mac. Utvecklarna lät även skapa en profil för en app som sedan kördes på en iPad. De gjorde det med ett kommando, inte med F5 och fönstret **Signera för en iOS-enhet**, som inte har provats.

## Vad som har provats {#what-was-tried}

På macOS (Apple silicon) med Xcode 27.2, iOS-arbetsbelastningen 27.2, OpenDevelop 6.0 och mallen ovan: bygge, installation och start från kommandoraden på en iOS 26.5-simulator; och **Felsök > Kör** i utvecklingsmiljön, som byggde, installerade på en iOS 27.2-simulator och nådde ”debugging” med appen igång. **Inte provat:** brytpunkter i en iOS-app i simulatorn, Hot Reload, utgivningsbyggen och App Store, en Intel-Mac, MAUI-appar för iOS (se [Designers](designers.md) för MAUI-designern).
