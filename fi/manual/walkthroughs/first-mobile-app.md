<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Ensimmäinen mobiilisovelluksesi

Ota Android- tai iOS-työkalut käyttöön ja sitten koosta sovellus, suorita se ja tutki sitä virheenkorjaimella.

Tämä on IDE:n opastus **Ensimmäinen mobiilisovelluksesi**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Asenna .NET-työkuorma {#workload}

Avaa Terminaali-paneeli ja suorita Androidia varten tämä rivi:

```bash
dotnet workload install android
```

iOS:ää varten tarvitset Macin ja tämän rivin:

```bash
dotnet workload install ios
```

Jos komento pyytää järjestelmänvalvojan oikeuksia, lisää sen eteen sudo macOS:ssä ja Linuxissa tai suorita se järjestelmänvalvojana Windowsissa.

## 2. Asenna alustan työkalut {#tools}

Android: asenna JDK 17. Valitse sitten Työkalut > Android SDK Manager, merkitse uusin alusta sekä Tools-välilehdeltä Platform-Tools, Build-Tools ja Emulator, ja paina "Ota muutokset käyttöön".

iOS: asenna Xcode App Storesta ja avaa se kerran.

## 3. Valmistele laite {#device}

Avaa Laitehallinta, luo Android-emulaattori tai iOS-simulaattori ja käynnistä se. Ensimmäinen käynnistys kestää muutaman minuutin.

Painike IDE:ssä: **Laitehallinta**

## 4. Luo sovellus {#create}

Valitse Tiedosto > Uusi > Ratkaisu ja sitten "Android Application" tai "iOS Application". Anna nimi ja luo ratkaisu.

## 5. Valitse, missä se suoritetaan {#target}

Työkalurivin Suorita-painikkeen vieressä olevassa luettelossa ovat laitteet, emulaattorit ja simulaattorit. "Automaattinen" valitsee jonkin valmiina olevan.

## 6. Suorita sovellus {#run}

Paina F5. OpenDevelop koostaa sovelluksen, asentaa sen laitteeseen ja käynnistää sen. Ensimmäinen kerta kestää muutaman minuutin; Tuloste-paneeli näyttää, missä mennään.

## 7. Pysähdy keskeytyskohtaan {#breakpoint}

Aseta keskeytyskohta tiedoston MainActivity.cs metodiin OnCreate tai iOS:ssä tiedoston AppDelegate.cs metodiin FinishedLaunching. Paina F5 uudelleen. Virheenkorjain toimii kuten tässä tietokoneessa olevan ohjelman kanssa.

## 8. Muuta sovellusta {#change}

Etsi projektista "Hello, Android!" tai "Hello, iOS!", kirjoita oma tekstisi ja paina F5.

## 9. Suorita se omassa puhelimessasi {#phone}

Android: ota puhelimen kehittäjäasetuksissa käyttöön USB-virheenkorjaus ja liitä puhelin.

iOS: muodosta iPhonen tai iPadin ja Macin välille laitepari. Projekti tarvitsee lisäksi allekirjoitusidentiteetin ja valmisteluprofiilin.

Puhelin näkyy sitten Suorita-painikkeen viereisessä luettelossa.

[Lisätietoja iOS-laitteista](../../../manual/ios-apps.md)

## Lue lisää {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
