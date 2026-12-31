# Publisere et program

Når programmet ditt er klart for andre, kan OpenDevelop lage det de installerer: et diskavbilde for macOS, en pakke for Windows eller Linux, en Android-app eller en mappe for en webserver.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Publiser en OpenAvalon-app](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Hva du kan lage {#formats}

| Resultat | For | Lages på |
|---|---|---|
| Diskavbilde (`.dmg`) eller program (`.app`, også som `.zip`) | macOS | macOS |
| Pakke (`.msix`) | Windows og Microsoft Store | Windows |
| Pakke (`.deb`) | Debian og Ubuntu | Linux eller macOS |
| Bunt (`.aab`) eller fil for direkte installasjon (`.apk`) | Android og Google Play | Et hvilket som helst system |
| Mappe for en webserver | Nettlesere | Et hvilket som helst system |

Kommandoen finnes for programmer som bruker OpenAvalon, for Uno Platform-programmer for skrivebord og for Android- og nettleserprosjekter. Pakkene for Windows og Linux krever `OpenAvalon.Sdk` 12.0.0-preview.236 eller nyere.

Andre programmer med vinduer får bare formatene for macOS, og bare hvis de er rettet mot et vanlig rammeverk som `net10.0`. Et prosjekt for Microsofts WPF eller Windows Forms, med et mål som `net10.0-windows`, har ikke kommandoen: Bruk `dotnet publish` i [terminalen](terminal.md). Et ASP.NET Core-prosjekt har [**Publiser til mappe**](web-projects.md#publish).

## Publisere {#publish}

1. Høyreklikk på prosjektet i panelet **Prosjekter** og velg **Publiser**.
2. **Hva som skal lages:** velg resultatet. Det som ikke kan lages på datamaskinen din, er grått, med begrunnelsen.
3. **Om programmet:** skriv inn navnet, program-ID-en, for eksempel `com.example.notes`, og versjonen. For en `.deb` skriver du også inn **Vedlikeholder**, som `Name <name@example.com>`. Alle som får pakken, kan lese det. Disse verdiene lagres i prosjektfilen.
4. **Alternativer:** velg prosessoren og [signaturen](#signing). Disse valgene er dine og endrer ikke prosjektet.
5. Velg **Mappe for resultatet**, og start. Et eldre resultat i den mappen beholdes.
6. Den siste siden lister opp trinnene, med et hakemerke og tiden for hvert. Når det er ferdig, åpner **Vis i mappe** mappen.

Hvis det mislykkes, viser panelet **Utdata** hvorfor.

Den siste siden viser også kommandoen: Det er én `dotnet publish` med egenskaper. Kopier den for å gjøre det samme i et skript eller i CI. Passord er ikke med.

På macOS lager **Tilpass** filer i prosjektet, for eksempel `Platforms/macOS/Info.plist`, der du kan legge til mer informasjon. De brukes fra da av.

## Trenger du en signatur? {#signing}

En signatur forteller systemet hvem som har laget programmet. Til en første test kan du klare deg uten din egen:

| For | Uten din egen signatur | Med den |
|---|---|---|
| macOS | macOS blokkerer nedlastingen først. Brukere tillater den i **Systeminnstillinger > Personvern og sikkerhet** | Den åpnes normalt, etter at Apple har kontrollert den |
| Windows | Microsoft Store tar imot pakken og signerer den selv. Utenfor butikken installerer ikke Windows den | Windows installerer den der sertifikatet er klarert |
| Linux | En `.deb` signeres ikke | |
| Android | En nøkkel for tester, bare til prøving | Google Play tar imot den |

Nøkler og sertifikater hører til deg og ikke til prosjektet. De ligger i **Verktøy > Alternativer > Verktøy**, på en side for hver type. Passord oppbevares i lageret for hemmeligheter i systemet ditt. En Linux-maskin uten et slikt lager spør om passordet hver gang.

### macOS {#macos}

Du trenger et betalt medlemskap i Apple Developer Program og en nøkkel fra App Store Connect. Velg **Legg til team** ved siden av **Signatur**, og følg trinnene. Nøkkelen trenger tilgangen **Admin**, og Apple tilbyr filen bare én gang, så oppbevar den på et trygt sted. OpenDevelop lagrer den i nøkkelringen på Macen. Dette er ikke påloggingen med Xcode som [iOS-apper](ios-apps.md#sign-the-app) bruker.

Hvis Macen din ikke har noe sertifikat **Developer ID Application** ennå, leder OpenDevelop deg gjennom forespørselen. Deretter signerer det programmet, sender det til Apple for kontrollen og fester svaret til resultatet.

Trinnene på den siste siden er signering, oppretting av diskavbildet, sending til Apple, venting på Apples kontroll og festing av svaret. Mens det signerer, teller det filene, for eksempel «60 / 87». Apples kontroll tar vanligvis noen minutter, av og til lenger.

- Hvis macOS spør om passordet til nøkkelringen din, velger du **Tillat alltid**. Ellers spør det igjen for hver fil.
- macOS kan ikke signere et program som har en mappe med punktum i navnet ved siden av programmet, i `Contents/MacOS`. OpenDevelop sier det i starten. Slike mapper hører hjemme i `Contents/Resources`.

For et program du allerede har bygget, bruker du **Verktøy > Signer Mac-program**. Det arbeider på en kopi og endrer ikke selve programmet.

### Windows {#windows}

**Windows-signering** lister opp sertifikatene dine for kodesignering. Hvis nøkkelen ligger på en signeringsbrikke, kan et vindu fra brikken be om PIN-koden.

**Opprett testsertifikat** lager et sertifikat som er gyldig i ett år. OpenDevelop lagrer det i en fil, ikke i sertifikatlageret til Windows. Windows installerer en pakke signert med det bare på datamaskiner der sertifikatet er klarert: Velg **Lagre sertifikat**, ta med filen dit og klarer den selv. OpenDevelop gjør ikke det.

For Microsoft Store velger du **Ikke signert, for Microsoft Store**, og skriver inn **Utgiver** slik Partner Center viser det.

### Android {#android}

**Android-signering** har nøklene dine. **Legg til Android-nøkkel** lager en ny eller tar en fra en fil.

::: warning Behold en kopi av nøkkelen
Hver oppdatering av en app trenger den samme nøkkelen som før. Hvis du mister nøkkelen eller passordet til den, kan du kanskje ikke oppdatere appen. Bruk **Lagre en kopi**.
:::

Å fjerne en nøkkel fra listen sletter ikke filen.

## Hva som ble prøvd {#what-was-tried}

Utviklerne prøvde disse før utgivelsen av 6.0.0:

| Resultat | Hva som ble prøvd |
|---|---|
| `.msix` | Laget med veiviseren på Windows x64, ikke signert. Programmet i den starter; pakken ble ikke installert |
| `.deb` | Laget med veiviseren på Ubuntu 26.04 på ARM64, og innholdet kontrollert. Programmet starter. Installasjon med `apt` ble ikke prøvd |
| `.app` og `.zip` | Laget på macOS med samme kommando, uten et sertifikat. Programmet ble ikke startet |
| `.apk` | Signert med en nøkkel OpenDevelop laget, og kontrollert med Googles `apksigner`. Ikke installert |
| `.dmg`, `.aab`, mappe for en webserver | Ikke prøvd |
| Sidene for Android- og Windows-nøkler | Legge til, lagre og fjerne en Android-nøkkel, på Windows og Ubuntu |

Signering med et virkelig sertifikat fra Apple ble prøvd én gang i **Signer Mac-program**. Sertifikatet virket, men macOS avviste programmet fordi det hadde en mappe med punktum i navnet ved siden av programmet. Apples kontroll ble ikke prøvd fra dette vinduet eller fra **Publiser**.
