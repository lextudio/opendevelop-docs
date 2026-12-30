<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Din første mobilapp

Sett opp verktøyene for Android eller iOS, og bygg, kjør og feilsøk deretter en app.

Dette er gjennomgangen **Din første mobilapp** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Installer .NET-arbeidsbelastningen {#workload}

Åpne panelet "Terminal" og kjør denne linjen for Android:

```bash
dotnet workload install android
```

For iOS trenger du en Mac og denne linjen:

```bash
dotnet workload install ios
```

Hvis kommandoen krever administratorrettigheter, setter du sudo foran den på macOS og Linux, eller kjører den som administrator på Windows.

## 2. Installer verktøyene for plattformen {#tools}

Android: installer en JDK 17. Velg deretter Verktøy > Android SDK Manager, kryss av for den nyeste plattformen, og Platform-Tools, Build-Tools og Emulator på fanen Tools, og trykk på "Bruk endringer".

iOS: installer Xcode fra App Store og åpne det én gang.

## 3. Klargjør en enhet {#device}

Åpne "Enhetsbehandling", opprett en Android-emulator eller en iOS-simulator og start den. Første oppstart tar noen minutter.

Knapp i IDE-en: **Enhetsbehandling**

## 4. Opprett appen {#create}

Velg Fil > Ny > Løsning, og deretter "Android Application" eller "iOS Application". Skriv inn et navn og opprett løsningen.

## 5. Velg hvor den skal kjøre {#target}

Listen ved siden av Kjør-knappen på verktøylinjen inneholder enhetene, emulatorene og simulatorene. "Automatisk" tar en som er klar.

## 6. Kjør appen {#run}

Trykk på F5. OpenDevelop bygger appen, installerer den på enheten og starter den. Første gang tar det noen minutter; panelet "Resultat" viser hvor langt det har kommet.

## 7. Stopp ved et bruddpunkt {#breakpoint}

Sett et bruddpunkt i MainActivity.cs, i metoden OnCreate, eller for iOS i AppDelegate.cs, i metoden FinishedLaunching. Trykk på F5 igjen. Feilsøkeren virker som med et program på denne datamaskinen.

## 8. Endre appen {#change}

Søk i prosjektet etter "Hello, Android!" eller "Hello, iOS!", skriv en egen tekst og trykk på F5.

## 9. Kjør den på din egen telefon {#phone}

Android: slå på USB-feilsøking i utvikleralternativene på telefonen og koble den til.

iOS: parkoble iPhone eller iPad med Mac-en. Prosjektet trenger også en signeringsidentitet og en klargjøringsprofil.

Telefonen vises da i listen ved siden av Kjør-knappen.

[Mer om iOS-enheter](../../../manual/ios-apps.md)

## Les mer {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
