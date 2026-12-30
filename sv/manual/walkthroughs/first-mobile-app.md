<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Din första mobilapp

Installera verktygen för Android eller iOS och bygg, kör och felsök sedan en app.

Det här är genomgången **Din första mobilapp** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Installera .NET-arbetsbelastningen {#workload}

Öppna panelen "Terminal" och kör den här raden för Android:

```bash
dotnet workload install android
```

För iOS behöver du en Mac och den här raden:

```bash
dotnet workload install ios
```

Om kommandot kräver administratörsrättigheter skriver du sudo före det på macOS och Linux, eller kör det som administratör på Windows.

## 2. Installera plattformens verktyg {#tools}

Android: installera en JDK 17. Välj sedan "Verktyg > Android SDK-hanteraren", markera den nyaste plattformen samt Platform-Tools, Build-Tools och Emulator på fliken Tools, och tryck på "Verkställ ändringar".

iOS: installera Xcode från App Store och öppna det en gång.

## 3. Förbered en enhet {#device}

Öppna enhetshanteraren, skapa en Android-emulator eller en iOS-simulator och starta den. Första starten tar några minuter.

Knapp i IDE:n: **Enhetshanteraren**

## 4. Skapa appen {#create}

Välj "Arkiv > Nytt > Samling" och sedan "Android Application" eller "iOS Application". Ange ett namn och skapa lösningen.

## 5. Välj var den ska köras {#target}

Listan bredvid körknappen i verktygsfältet innehåller enheter, emulatorer och simulatorer. "Automatisk" väljer en som är redo.

## 6. Kör appen {#run}

Tryck på F5. OpenDevelop bygger appen, installerar den på enheten och startar den. Första gången tar det några minuter; panelen "Utdata" visar hur långt det har kommit.

## 7. Stanna vid en brytpunkt {#breakpoint}

Sätt en brytpunkt i MainActivity.cs, i metoden OnCreate, eller för iOS i AppDelegate.cs, i metoden FinishedLaunching. Tryck på F5 igen. Felsökaren fungerar som med ett program på den här datorn.

## 8. Ändra appen {#change}

Sök i projektet efter "Hello, Android!" eller "Hello, iOS!", skriv en egen text och tryck på F5.

## 9. Kör den på din egen telefon {#phone}

Android: slå på USB-felsökning i telefonens utvecklaralternativ och anslut den.

iOS: parkoppla iPhone eller iPad med din Mac. Projektet behöver också en signeringsidentitet och en provisioneringsprofil.

Telefonen visas sedan i listan bredvid körknappen.

[Mer om iOS-enheter](../../../manual/ios-apps.md)

## Läs mer {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
