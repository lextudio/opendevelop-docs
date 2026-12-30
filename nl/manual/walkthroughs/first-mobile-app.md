<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Uw eerste mobiele app

Stel de hulpmiddelen voor Android of iOS in en bouw, start en debug dan een app.

Dit is de rondleiding **Uw eerste mobiele app** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Installeer de .NET-workload {#workload}

Open het venster "Terminal" en voer deze regel uit voor Android:

```bash
dotnet workload install android
```

Voor iOS hebt u een Mac en deze regel nodig:

```bash
dotnet workload install ios
```

Vraagt de opdracht om beheerdersrechten, zet er dan sudo voor op macOS en Linux, of voer hem op Windows als administrator uit.

## 2. Installeer de hulpmiddelen van het platform {#tools}

Android: installeer een JDK 17. Kies daarna Extra > Android SDK Manager, vink het nieuwste platform aan en op het tabblad Tools Platform-Tools, Build-Tools en Emulator, en druk op "Wijzigingen toepassen".

iOS: installeer Xcode uit de App Store en open het één keer.

## 3. Bereid een apparaat voor {#device}

Open "Apparaatbeheer", maak een Android-emulator of een iOS-simulator en start die. De eerste keer starten duurt een paar minuten.

Knop in de IDE: **Apparaatbeheer**

## 4. Maak de app {#create}

Kies Bestand > Nieuw > Oplossing en dan "Android Application" of "iOS Application". Voer een naam in en maak de oplossing.

## 5. Kies waar de app draait {#target}

De lijst naast de knop Uitvoeren op de werkbalk bevat de apparaten, emulators en simulators. "Automatisch" neemt er een die klaar is.

## 6. Voer de app uit {#run}

Druk op F5. OpenDevelop bouwt de app, installeert die op het apparaat en start hem. De eerste keer duurt dat een paar minuten; het venster "Uitvoer" toont hoe ver het is.

## 7. Stoppen bij een onderbrekingspunt {#breakpoint}

Stel een onderbrekingspunt in in MainActivity.cs, in de methode OnCreate, of voor iOS in AppDelegate.cs, in de methode FinishedLaunching. Druk weer op F5. De debugger werkt net als bij een programma op deze computer.

## 8. Wijzig de app {#change}

Zoek in het project naar "Hello, Android!" of "Hello, iOS!", schrijf een eigen tekst en druk op F5.

## 9. Voer de app uit op uw eigen telefoon {#phone}

Android: zet USB-foutopsporing aan in de ontwikkelaarsopties van de telefoon en sluit hem aan.

iOS: koppel de iPhone of iPad aan de Mac. Het project heeft ook een ondertekeningsidentiteit en een provisioningprofiel nodig.

De telefoon verschijnt dan in de lijst naast de knop Uitvoeren.

[Meer over iOS-apparaten](../../../manual/ios-apps.md)

## Meer lezen {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
