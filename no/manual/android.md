# Android SDK og emulatorer

To vinduer i OpenDevelop har med Android-verktøy å gjøre: **Android SDK Manager** installerer og fjerner delene av Android SDK, og **Enhetsbehandling** lister opp enhetene som designerne kan rette seg mot, inkludert Android-emulatorer. Begge starter kommandolinjeverktøyene i Android SDK (`sdkmanager`, `avdmanager`) og viser det de melder.

Disse vinduene ble prøvd på macOS (Apple silicon) med en Android SDK som allerede var installert i `~/Library/Android/sdk`, og med OpenDevelop 5.9.8 og en testversjon av 6.0.0, som nevnt nedenfor. Windows og Linux ble ikke prøvd.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Åpne vinduene {#open-the-windows}

Begge oppføringene ligger på **Verktøy**-menyen: **Android SDK Manager** og **Enhetsbehandling**.

## Hvilken Android SDK som brukes {#which-android-sdk-is-used}

Bygging og feilsøking i IDE-en bruker den samme SDK-en. IDE-en tar den første av disse:

1. `AndroidSdkDirectory`, hvis prosjektet ditt angir den.
2. En miljøvariabel `AndroidSdkDirectory` som IDE-en ble startet med.
3. Mappen du valgte i Android SDK Manager.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. Den vanlige mappen for systemet ditt, for eksempel `~/Library/Android/sdk` på macOS.

For mappene i punkt 3 til 6 hoppes en mappe uten `platform-tools/adb` eller uten `platforms` over, uten at noen melding sier det. Et bygg på kommandolinjen leser ikke valget i SDK Manager.

På macOS med Apple silicon ble en ny Android-app bygget i IDE-en uten noen SDK-innstilling, mens `dotnet build` på kommandolinjen mislyktes med XA5207 på samme maskin. Jeg prøvde ikke rekkefølgen ovenfor eller feilsøking.

## Android SDK Manager {#android-sdk-manager}

![Vinduet Android SDK Manager](../../manual/images/android-sdk-manager.png)

Vinduet har tittelen **Android-SDK-er og verktøy**. Ovenfra og ned:

- **Plassering for Android SDK** er en boks med en rullegardinliste og en **...**-knapp for å bla til mappen. Test-SDK-en, i `~/Library/Android/sdk`, ble funnet uten noen innstilling.
- Fanene **Plattformer** og **Verktøy**. Hver av dem er et tre med kolonnene Navn, Versjon, Størrelse og Status. Hintet over treet sier «Merk av eller fjern merket for elementer for å installere eller fjerne dem.»
- En knapp nederst til venstre som for eksempel sier «2 Updates Available», telleren «Install: 0» og knappen **Bruk endringer**. **Bruk endringer** er nedtonet på skjermbildet, der ingenting er merket av.

Fanen **Plattformer** har én node for hvert API-nivå, for eksempel «API Level 36» og «Android 15.0 (API 35)», og en node for hver forhåndsversjon. En fylt firkant i avmerkingsboksen betyr at noen, men ikke alle, pakkene under noden er installert.

På testmaskinen listet verktøyet opp 613 pakker, 13 av dem installert: tre plattformer, fire versjoner av Build-Tools, Platform-Tools, to versjoner av Command-line Tools, Emulator, ett systemavbilde og én NDK. Det tar noen sekunder å lese listen.

### Installere og fjerne pakker {#install-and-remove-packages}

Merk av for pakken, eller fjern merket for en installert pakke, og trykk på **Bruk endringer**. Kolonnen Status viste «Skal installeres» mens installasjonen pågikk, og deretter «Installert». Jeg så ikke teksten under en fjerning.

Jeg prøvde dette med den lille pakken `sources;android-30` («Sources for Android 30»). Den viste «Skal installeres», deretter «Installert» etter omtrent 20 sekunder, og mappen `~/Library/Android/sdk/sources/android-30` fantes. Jeg fjernet den igjen på samme måte, og mappen var borte. Dette var i en testversjon av 6.0.0. Utviklerne av OpenDevelop sier at installasjon av en pakke i 5.9.8 kunne mislykkes med «Broken pipe»; jeg prøvde ikke dette i 5.9.8. Større pakker og systemavbilder ble ikke prøvd.

Ikke prøvd: fanen **Verktøy**, **...**-knappen, valg av en annen SDK-plassering og knappen «Updates Available».

## Enhetsbehandling {#device-manager}

![Vinduet Enhetsbehandling](../../manual/images/android-device-manager.png)

Vinduet har tittelen **Administrer enheter**. Det har én liste for alle typer enheter:

- **Denne datamaskinen**,
- **iOS-simulatorer**, med kjøretid og tilstand,
- **Android-emulatorer**, med API-nivå og tilstand.

En linje over listen sier om hver kilde er klar, for eksempel «iOS simulators: ready   Android emulators: ready». Listen over Android-emulatorer vises noen sekunder etter at vinduet er åpnet. Vinduet leser den ved å kjøre `avdmanager list avd`. På testmaskinen viste den den ene virtuelle enheten som fantes, `maui_preview_35`, med kjøretiden «Android API 35» og tilstanden Shutdown. Jeg kontrollerte at `avdmanager` lister opp den samme enheten.

Knappene til høyre er **Start**, **Stopp**, **Rediger**, **Slett** og **Skjul fra velgere**, deretter **Nye iOS-simulatorer** og **Ny Android-emulator**, og **Oppdater**. De fem første virker på den merkede linjen, og de er nedtonet så lenge ingenting er merket. **Oppdater** leser alle kildene på nytt; den ble prøvd, og listen forble den samme.

Jeg klarte ikke å merke en linje med musen i testen, så **Start**, **Stopp**, **Rediger**, **Slett** og **Skjul fra velgere** ble ikke prøvd.

### Ny Android-emulator {#new-android-emulator}

![Vinduet Opprett virtuell Android-enhet](../../manual/images/android-new-emulator.png)

**Ny Android-emulator** åpner vinduet **Opprett virtuell Android-enhet**:

- Til venstre: **Navn**, **Grunnenhet**, **Prosessor**, **OS** og avmerkingsboksene **Google APIs** og **Google Play Store**.
- I midten: en tabell med egenskaper med en verdi for hver (Battery, kameraer, CPU cores, GPS, GPU emulation mode, LCD density, Memory (RAM), SD card size med mer), en knapp i enden av hver rad for å fjerne den, og **Legg til egenskap** med en **Legg til**-knapp for flere.
- Til høyre: **Detaljer**.
- **Avbryt** og **Lagre** nederst.

I testen var boksene **Grunnenhet** og **OS** tomme da vinduet ble åpnet, og **Prosessor** viste `x86_64` selv om Mac-en har en arm64-prosessor og det installerte systemavbildet er for arm64. Det eneste installerte avbildet var `arm64-v8a`; jeg kontrollerte ikke om vinduet tilbyr det. Jeg fylte ikke ut skjemaet, trykket ikke på **Lagre** og startet ingen emulator.

## Hva som ikke ble prøvd {#what-was-not-tried}

- Oppretting, redigering, start, stopp og sletting av en virtuell enhet.
- Enhetsbehandling på Windows og Linux, og Android SDK Manager på andre systemer enn macOS.
- Kjøring av et program på en emulator eller en telefon.
