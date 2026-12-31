# Android SDK och emulatorer

Två fönster i OpenDevelop hanterar Android-verktygen: **Android SDK-hanteraren** installerar och tar bort delarna av Android SDK, och **Enhetshanteraren** listar de enheter som designerna kan ha som mål, inklusive Android-emulatorer. Båda startar kommandoradsverktygen i Android SDK (`sdkmanager`, `avdmanager`) och visar vad de rapporterar.

Fönstren har provats på macOS (Apple silicon) med ett Android SDK som redan var installerat i `~/Library/Android/sdk`, och med OpenDevelop 5.9.8 och en testversion av 6.0.0, enligt vad som anges nedan. Windows och Linux har inte provats.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Öppna fönstren {#open-the-windows}

Båda finns på menyn **Verktyg**: **Android SDK-hanteraren...** och **Enhetshanteraren...**.

## Vilket Android SDK som används {#which-android-sdk-is-used}

Byggen och felsökning i utvecklingsmiljön använder samma SDK. Utvecklingsmiljön tar det första av dessa:

1. `AndroidSdkDirectory`, om ditt projekt anger det.
2. En miljövariabel `AndroidSdkDirectory` som utvecklingsmiljön startades med.
3. Den mapp som du har valt i Android SDK-hanteraren.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. Systemets vanliga mapp, till exempel `~/Library/Android/sdk` på macOS.

För mapparna i punkt 3 till 6 hoppas en mapp utan `platform-tools/adb` eller utan `platforms` över, och inget meddelande säger det. Ett bygge på kommandoraden läser inte valet i SDK-hanteraren.

På macOS med Apple silicon byggdes en ny Android-app i utvecklingsmiljön utan någon SDK-inställning, medan `dotnet build` på kommandoraden misslyckades med XA5207 på samma dator. Jag har inte provat ordningen ovan, eller felsökning.

## Android SDK-hanteraren {#android-sdk-manager}

![Fönstret Android SDK-hanteraren](../../manual/images/android-sdk-manager.png)

Fönstret har titeln **Android SDK:er och verktyg**. Uppifrån och ned:

- **Plats för Android SDK** är en ruta med en listruta och en knapp **...** för att bläddra till mappen. Test-SDK:t, i `~/Library/Android/sdk`, hittades utan någon inställning.
- Flikarna **Plattformar** och **Verktyg**. Var och en är ett träd med kolumnerna Namn, Version, Storlek och Status. Tipset ovanför trädet säger ”Markera eller avmarkera objekt som ska installeras eller tas bort.”
- En knapp längst ned till vänster som till exempel säger ”2 uppdateringar tillgängliga”, räknaren ”Install: 0” och knappen **Verkställ ändringar**. **Verkställ ändringar** är nedtonad på skärmbilden, där inget är markerat.

Fliken **Plattformar** har en nod för varje API-nivå, till exempel ”API Level 36” och ”Android 15.0 (API 35)”, och en nod för varje förhandsversion. En fylld fyrkant i kryssrutan betyder att några, men inte alla, av paketen under noden är installerade.

På testdatorn listade verktyget 613 paket, varav 13 installerade: tre plattformar, fyra versioner av Build-Tools, Platform-Tools, två versioner av Command-line Tools, Emulator, en systemavbildning och en NDK. Det tar några sekunder att läsa in listan.

### Installera och ta bort paket {#install-and-remove-packages}

Markera paketet, eller avmarkera ett installerat, och tryck på **Verkställ ändringar**. Kolumnen Status visade ”Ska installeras” medan installationen pågick, och sedan ”Installerad”. Jag såg inte texten under en borttagning.

Jag provade detta med det lilla paketet `sources;android-30` (”Sources for Android 30”). Det visade ”Ska installeras”, sedan ”Installerad” efter ungefär 20 sekunder, och mappen `~/Library/Android/sdk/sources/android-30` fanns. Jag tog bort det igen på samma sätt, och mappen var borta. Detta var i en testversion av 6.0.0. OpenDevelops utvecklare säger att installationen av ett paket i 5.9.8 kunde misslyckas med ”Broken pipe”; det har jag inte provat i 5.9.8. Större paket och systemavbildningar har inte provats.

Inte provat: fliken **Verktyg**, knappen **...**, att välja en annan SDK-plats och knappen ”Updates Available”.

## Enhetshanteraren {#device-manager}

![Fönstret Enhetshanteraren](../../manual/images/android-device-manager.png)

Fönstret har titeln **Hantera enheter**. Det har en lista för varje slags enhet:

- **Den här datorn**,
- **iOS-simulatorer**, med körmiljö och tillstånd,
- **Android-emulatorer**, med API-nivå och tillstånd.

En rad ovanför listan anger om varje källa är redo, till exempel ”iOS-simulatorer: redo   Android-emulatorer: redo”. Listan med Android-emulatorer visas några sekunder efter att fönstret har öppnats. Fönstret läser den genom att köra `avdmanager list avd`. På testdatorn visade det den enda virtuella enhet som fanns, `maui_preview_35`, med körmiljön ”Android API 35” och tillståndet Shutdown. Jag kontrollerade att `avdmanager` listar samma enhet.

Knapparna till höger är **Starta**, **Stoppa**, **Redigera...**, **Ta bort...** och **Dölj i väljare**, sedan **Nya iOS-simulatorer...** och **Ny Android-emulator...**, och **Uppdatera**. De fem första verkar på den markerade raden, och de är nedtonade när inget är markerat. **Uppdatera** läser alla källor igen; den har provats, och listan förblev densamma.

Jag kunde inte markera en rad med musen i testet, så **Starta**, **Stoppa**, **Redigera...**, **Ta bort...** och **Dölj i väljare** har inte provats.

### Ny Android-emulator {#new-android-emulator}

![Fönstret Create Android Virtual Device](../../manual/images/android-new-emulator.png)

**Ny Android-emulator...** öppnar fönstret **Create Android Virtual Device**:

- Till vänster: **Namn**, **Basenhet**, **Processor**, **OS** och kryssrutorna **Google APIs** och **Google Play Store**.
- I mitten: en tabell med egenskaper med ett värde för varje (Battery, kameror, CPU-kärnor, GPS, GPU-emuleringsläge, LCD-täthet, Memory (RAM), SD-kortets storlek med mera), en knapp i slutet av varje rad för att ta bort den, och **Lägg till egenskap** med en knapp **Lägg till** för fler.
- Till höger: **Detaljer**.
- **Avbryt** och **Spara** längst ned.

I testet var rutorna **Basenhet** och **OS** tomma när fönstret öppnades, och **Processor** visade `x86_64` trots att Macen har en arm64-processor och den installerade systemavbildningen är för arm64. Den enda installerade avbildningen var `arm64-v8a`; jag kontrollerade inte om fönstret erbjuder den. Jag fyllde inte i formuläret, tryckte inte på **Spara** och startade ingen emulator.

## Vad som inte har provats {#what-was-not-tried}

- Att skapa, redigera, starta, stoppa och ta bort en virtuell enhet.
- Enhetshanteraren på Windows och Linux, och Android SDK-hanteraren på något annat system än macOS.
- Att köra ett program på en emulator eller en telefon.
