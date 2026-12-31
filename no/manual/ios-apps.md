# iOS-apper: bygge og kjøre i simulatoren

Denne siden går gjennom en liten iOS-app, fra malen til iOS-simulatoren, først på kommandolinjen og deretter med **Feilsøking** i OpenDevelop. Det krever en Mac: iOS-verktøyene bruker Xcode.

![Appen fra malen kjører i iOS-simulatoren](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Hva du trenger først {#what-you-need-first}

- En Mac med **Xcode** installert og åpnet én gang, slik at det har godtatt lisensen og installert simulatorene.
- .NET-arbeidsbelastningen **iOS**: `dotnet workload install ios`. Kontroller med `dotnet workload list`.
- OpenDevelop trenger verken en signeringsidentitet eller en Apple-konto for simulatoren. En fysisk enhet gjør det: se [Feilsøke på en iPhone eller iPad](#debug-on-an-iphone-or-ipad).

## Opprette og bygge appen {#create-and-build-the-app}

I en terminal:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

Den første byggingen tok omtrent ett minutt. Den skrev ut én advarsel, om at Xamarin-innstillingsfilen `Settings.plist` er avviklet; byggingen lyktes likevel. Appen ligger i `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. På en Intel-Mac bruker du `iossimulator-x64`.

Slik legger du den på en simulator for hånd:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

Appen viste «Hello, iOS!».

## Kjøre den fra OpenDevelop {#run-it-from-opendevelop}

1. Velg **Fil > Åpne** og velg `IosApp.csproj`. OpenDevelop lager en `IosApp.sln` ved siden av den.
2. Under **Feilsøking > iOS-simulator** er valgene **Automatisk** og hver simulator som `xcrun simctl` lister opp, hver med iOS-versjonen. Den som er startet, har en prikk. Velg en, eller la **Automatisk** stå.
3. Velg **Feilsøking > Kjør** (F5). Utdataene for **Feilsøking** viser byggingen, deretter «Installing on iPhone 17 (iOS 27.2)...», og appen starter i simulatoren med feilsøkeren tilkoblet.

**Vær tålmodig første gang.** Med **Automatisk** valgte OpenDevelop en iPhone 17 med iOS 27.2 som aldri hadde vært startet. Installasjonstrinnet tok omtrent fem minutter før appen dukket opp, og utdataene for **Feilsøking** viste ikke noe nytt i mellomtiden. En simulator som hadde vært startet før, og en andre kjøring var mye raskere: Byggingen alene tok sju sekunder. Hvis ventingen bekymrer deg, starter du simulatoren selv én gang (`xcrun simctl boot ...` og `xcrun simctl bootstatus ... -b`) før den første kjøringen.

## Feilsøke på en iPhone eller iPad {#debug-on-an-iphone-or-ipad}

Der er appen ikke en prosess på Macen din, så feilsøkeren kan ikke koble seg til den utenfra. OpenDevelop legger en liten agent (`SharpDbg.IosAgent`) inn i appen. Agenten kjører inne i appen og snakker med IDE-en over USB-kabelen eller over Wi-Fi.

**Hva du trenger.**

- Alt ovenfor, og enheten paret med Macen. Koble den til med en USB-kabel, eller ha den i samme nettverk som Macen.
- En Apple-konto som Xcode er logget på med. En gratis er nok til å prøve appen din: se [Signere appen](#sign-the-app).

**Trinn.**

1. Under **Feilsøking > iOS-enhet**, eller i rullegardinlisten ved siden av **Kjør** på verktøylinjen, vises de parede enhetene som `devicectl` kjenner, ved siden av simulatorene. En prikk merker en som kan nås, med kabel eller over Wi-Fi. Velg enheten din. Valget lagres sammen med prosjektet. Hvis appen ikke har en gyldig klargjøringsprofil for enheten ennå, spør OpenDevelop [hvordan den skal signeres](#sign-the-app) når du trykker på F5.
2. Trykk på F5. OpenDevelop bygger appen for `ios-arm64` med agenten inni, slik at iOS SDK signerer begge. Det starter appen med `devicectl` og kobler til agenten. Med en kabel koblet til bruker det kabelen. Utdataene fra appen vises i panelet **Feilsøking**.
3. Sett stoppunkter, gå trinnvis og se på variabler. **Feilsøking > Stopp prosessen** avslutter appen på enheten.

**Greit å vite.**

- **iOS avslutter en app som bruker omtrent 20 sekunder på å starte,** og tid ved et stoppunkt teller. Da jeg stoppet i `FinishedLaunching` lenger enn det, var appen borte, og feilsøkingsøkten sluttet. Etter starten er det ingen slik grense: Jeg holdt appen ved et stoppunkt i en tidtaker i 40 sekunder, og den gikk videre.
- **Automatisk** betyr alltid en simulator. En enhet du har valgt som ikke er tilkoblet, er en feil. OpenDevelop velger aldri en annen for deg.
- Appen venter i opptil 15 sekunder på at IDE-en skal koble seg til, fordi iOS avslutter en app som bruker for lang tid på å starte.
- Over Wi-Fi bruker feilsøkeren den krypterte tunnelen som macOS holder mellom Macen og en paret enhet. Feilsøkingsporten er ikke åpen for andre i nettverket.
- Å koble til en app som allerede kjører på enheten, støttes ikke.
- Hvis F5 rett etter at du har åpnet løsningen mislykkes med `NETSDK1047`, trykker du på nytt. Det skjedde meg én gang.

**Hva som virker, og hva som ikke gjør det.** Jeg prøvde dette på en iPad Pro (10,5 tommer) med iOS 17.7 over USB, fra en Mac med Apple silicon og Xcode 27.2, på et utviklingsbygg.

| Virker | Virker ikke på en enhet |
|---|---|
| Stoppunkter, også et du legger til mens appen kjører, funksjonsstoppunkter og en loggmelding på et stoppunkt | En ny verdi i vinduet **Lokale variabler** |
| Gå over, inn og ut, og **Pause** | Å angi neste setning |
| Lokale variabler, medlemmene i et objekt, Auto og verdier i redigeringsprogrammet | Minne, Registre og Disassemblering |
| Evaluering av et uttrykk, også et som kaller en metode eller tilordner en verdi, for eksempel `count = 5` | |
| Kallstakk, tråder, parallelle stakker og innlastede moduler | |
| Stopp ved et håndtert unntak, med typen og meldingen på et kort | |
| Utdataene fra appen, **Kjør uten feilsøker** og start på nytt over en app som allerede kjører | |
| **Start på nytt**, som bygger prosjektet og starter appen igjen. Det tok 100 sekunder | |

**Over Wi-Fi** ble disse testet på én iPad med iOS 17.7: start, et stoppunkt, lokale variabler, en loggmelding på et stoppunkt, **Start på nytt** og **Stopp prosessen**.

**Ikke prøvd:** en iPhone, nyere versjoner av iOS, Release-konfigurasjonen, betingelser på stoppunkter og en enhet som ikke er tilkoblet.

## Signere appen {#sign-the-app}

Apple lar en app kjøre på en enhet bare når et team har signert den. Teamene kommer fra kontoene i Xcode, fordi Apple bare lar Xcode logge på en Apple-konto.

**Verktøy > Alternativer > Verktøy > iOS-signering** lister opp teamene i Xcode. Hvis ditt ikke er der, klikker du på knappen **Logg på med Xcode** ved siden av **Team**. Vinduet leder deg gjennom påloggingen og avsluttes når Xcode har et nytt team. Du skriver passordet i Xcode; OpenDevelop ser det ikke. For å fjerne et team logger du av i Xcode.

| Konto | Greit å vite |
|---|---|
| Gratis | En profil er gyldig i 7 dager, og det kan høyst være 3 slike apper på en enhet |
| Et team i Apple Developer Program (betalt) | OpenDevelop oppretter også et utviklingssertifikat og registrerer enheten når de mangler |

Når du starter en app som ikke har en gyldig profil for enheten, åpnes vinduet **Signer for en iOS-enhet**:

1. Velg teamet.
2. Kontroller **Program-ID**, for eksempel `com.example.app`. Den kan ikke høre til et annet team.
3. Velg **Opprett og fortsett**.

Dette oppretter program-ID-en og en utviklingsprofil i Apple-kontoen din. **Bruk en simulator** starter appen der denne gangen i stedet.

- Med **Forny automatisk når den utløper** lager OpenDevelop en ny profil ved neste start etter at den gamle har utløpt. For å stoppe det fra å lage profiler velger du **Bruk bare eksisterende** under **Klargjøringsprofiler** i alternativene.
- OpenDevelop lagrer teamet og program-ID-en i dine egne innstillinger for prosjektet, ikke i prosjektfilen.
- Et prosjekt som navngir sin egen `CodesignKey` eller `CodesignProvision`, blir stående som det er.
- En nøkkel fra App Store Connect trengs ikke her. Den er bare for [Mac-programmer](publishing.md#macos).

Påloggingen med Xcode ble prøvd på en Mac. Utviklerne fikk også laget en profil for en app som deretter kjørte på en iPad. De gjorde det med en kommando, ikke med F5 og vinduet **Signer for en iOS-enhet**, som ikke ble prøvd.

## Hva som ble prøvd {#what-was-tried}

På macOS (Apple silicon) med Xcode 27.2, iOS-arbeidsbelastningen 27.2, OpenDevelop 6.0 og malen ovenfor: bygging, installasjon og start på kommandolinjen på en simulator med iOS 26.5; og **Feilsøking > Kjør** i IDE-en, som bygget, installerte på en simulator med iOS 27.2 og nådde «debugging» med appen kjørende. **Ikke prøvd:** stoppunkter i en iOS-app i simulatoren, Hot Reload, utgivelsesbygg og App Store, en Intel-Mac, MAUI-apper for iOS (se [Designere](designers.md) om MAUI-designeren).
