<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Az első mobilalkalmazása

Állítsa be az Android vagy iOS eszközeit, majd állítson össze, futtasson és hibakeressen egy alkalmazást.

Ez az IDE **Az első mobilalkalmazása** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Telepítse a .NET-számítási feladatot {#workload}

Nyissa meg a „Terminál” panelt, és Androidhoz futtassa ezt a sort:

```bash
dotnet workload install android
```

iOS-hez Mac és ez a sor szükséges:

```bash
dotnet workload install ios
```

Ha a parancs rendszergazdai jogot kér, macOS és Linux alatt írja elé a sudo szót, Windows alatt pedig futtassa rendszergazdaként.

## 2. Telepítse a platform eszközeit {#tools}

Android: telepítsen egy JDK 17-et. Ezután válassza az Eszközök > Android SDK-kezelő parancsot, jelölje be a legújabb platformot, valamint a Tools lapon a Platform-Tools, Build-Tools és Emulator elemet, és nyomja meg a „Módosítások alkalmazása” gombot.

iOS: telepítse az Xcode-ot az App Store-ból, és nyissa meg egyszer.

## 3. Készítsen elő egy eszközt {#device}

Nyissa meg az Eszközkezelőt, hozzon létre egy Android-emulátort vagy iOS-szimulátort, és indítsa el. Az első indítás néhány percig tart.

Gomb az IDE-ben: **Eszközkezelő**

## 4. Hozza létre az alkalmazást {#create}

Válassza a Fájl > Új > Megoldás parancsot, majd az „Android Application” vagy az „iOS Application” sablont. Adjon meg egy nevet, és hozza létre a megoldást.

## 5. Válassza ki, hol fusson {#target}

Az eszköztár Futtatás gombja melletti lista tartalmazza az eszközöket, emulátorokat és szimulátorokat. Az „Automatikus” egy készen álló eszközt választ.

## 6. Futtassa az alkalmazást {#run}

Nyomja le az F5 billentyűt. Az OpenDevelop összeállítja az alkalmazást, telepíti az eszközre, és elindítja. Az első alkalom néhány percig tart; a „Kimenet” panel mutatja, hol tart.

## 7. Álljon meg egy töréspontnál {#breakpoint}

Állítson be töréspontot a MainActivity.cs fájl OnCreate metódusában, iOS esetén pedig az AppDelegate.cs fájl FinishedLaunching metódusában. Nyomja le újra az F5 billentyűt. A hibakereső úgy működik, mint egy ezen a számítógépen futó programnál.

## 8. Módosítsa az alkalmazást {#change}

Keresse meg a projektben a "Hello, Android!" vagy a "Hello, iOS!" szöveget, írjon sajátot, és nyomja le az F5 billentyűt.

## 9. Futtassa a saját telefonján {#phone}

Android: kapcsolja be az USB-hibakeresést a telefon fejlesztői beállításaiban, és csatlakoztassa.

iOS: párosítsa az iPhone-t vagy iPadet a Mackel. A projektnek aláírási identitásra és kiépítési profilra is szüksége van.

A telefon ezután megjelenik a Futtatás gomb melletti listában.

[További tudnivalók az iOS-eszközökről](../../../manual/ios-apps.md)

## További információ {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
