# Android SDK és emulátorok

Az OpenDevelop két ablaka foglalkozik Android-eszközökkel: az **Android SDK-kezelő** telepíti és eltávolítja az Android SDK részeit, az **Eszközkezelő** pedig felsorolja a tervezők által megcélozható eszközöket, köztük az Android-emulátorokat. Mindkettő az Android SDK parancssori eszközeit indítja el (`sdkmanager`, `avdmanager`), és megmutatja, amit azok jelentenek.

Ezeket az ablakokat macOS-en (Apple-chip), egy a `~/Library/Android/sdk` mappába már telepített Android SDK-val, az OpenDevelop 5.9.8-cal és a 6.0.0 egyik tesztverziójával próbáltuk ki, az alább jelzettek szerint. A Windowst és a Linuxot nem próbáltuk ki.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Az első mobilalkalmazása](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Az ablakok megnyitása {#open-the-windows}

Mindkét bejegyzés az **Eszközök** menüben található: **Android SDK-kezelő** és **Eszközkezelő**.

## Melyik Android SDK-t használja {#which-android-sdk-is-used}

Az IDE-beli összeállítás és hibakeresés ugyanazt az SDK-t használja. Az IDE az alábbiak közül az elsőt veszi:

1. `AndroidSdkDirectory`, ha a projektje beállítja.
2. Az az `AndroidSdkDirectory` környezeti változó, amellyel az IDE-t elindították.
3. Az Android SDK-kezelőben kiválasztott mappa.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. A rendszer szokásos mappája, például macOS-en a `~/Library/Android/sdk`.

A 3–6. pontban szereplő mappák közül kihagyja azt, amelyben nincs `platform-tools/adb` vagy `platforms`, és erről nem jelenik meg üzenet. A parancssori összeállítás nem olvassa az SDK-kezelőben tett választást.

Apple-chipes macOS-en egy új Android-alkalmazás SDK-beállítás nélkül összeállt az IDE-ben, miközben a parancssori `dotnet build` ugyanazon a gépen XA5207 hibával meghiúsult. A fenti sorrendet és a hibakeresést nem próbáltam ki.

## Android SDK-kezelő {#android-sdk-manager}

![Az Android SDK-kezelő ablak](../../manual/images/android-sdk-manager.png)

Az ablak címe **Android SDK-k és eszközök**. Felülről lefelé:

- Az **Az Android SDK helye** egy legördülő listás mező, mellette egy **...** gomb a mappa tallózásához. A `~/Library/Android/sdk` mappában lévő teszt-SDK-t beállítás nélkül megtalálta.
- A **Platformok** és az **Eszközök** lap. Mindkettő egy fa a Név, Verzió, Méret és Állapot oszlopokkal. A fa fölötti útmutatás: „Jelölje be vagy törölje a jelölést a telepítendő vagy eltávolítandó elemeknél.”
- Bal alul egy gomb, például „2 frissítés érhető el” felirattal, a „Telepítés: 0” számláló és a **Módosítások alkalmazása** gomb. A képernyőképen, ahol semmi sincs bejelölve, a **Módosítások alkalmazása** halványan jelenik meg.

A **Platformok** lapon API-szintenként egy csomópont van, például „API Level 36” és „Android 15.0 (API 35)”, valamint minden előzetes verzióhoz egy. A jelölőnégyzetben lévő kitöltött négyzet azt jelenti, hogy a csomópont alatti csomagok közül néhány, de nem mind van telepítve.

A tesztgépen az eszköz 613 csomagot sorolt fel, ebből 13 volt telepítve: három platform, a Build-Tools négy verziója, a Platform-Tools, a Command-line Tools két verziója, az emulátor, egy rendszerkép és egy NDK. A lista beolvasása néhány másodpercig tart.

### Csomagok telepítése és eltávolítása {#install-and-remove-packages}

Jelölje be a csomagot, vagy törölje egy telepített jelölését, és nyomja meg a **Módosítások alkalmazása** gombot. Az Állapot oszlop a telepítés közben „Telepítésre vár”, majd „Telepítve” állapotot mutatott. Eltávolításkor nem láttam a szöveget.

Ezt a kis `sources;android-30` csomaggal („Sources for Android 30”) próbáltam ki. „Telepítésre vár”, majd körülbelül 20 másodperc múlva „Telepítve” állapotot mutatott, és a `~/Library/Android/sdk/sources/android-30` mappa létezett. Ugyanígy eltávolítottam, és a mappa eltűnt. Ez a 6.0.0 egyik tesztverziójában volt. Az OpenDevelop fejlesztői szerint a csomagtelepítés az 5.9.8-ban „Broken pipe” hibával meghiúsulhatott; ezt az 5.9.8-ban nem próbáltam ki. Nagyobb csomagokat és rendszerképeket nem próbáltunk ki.

Nem próbáltuk ki: az **Eszközök** lapot, a **...** gombot, másik SDK-hely választását és az „Elérhető frissítések” gombot.

## Eszközkezelő {#device-manager}

![Az Eszközkezelő ablak](../../manual/images/android-device-manager.png)

Az ablak címe **Eszközök kezelése**. Egyetlen listában szerepel benne mindenfajta eszköz:

- **Ez a számítógép**,
- **iOS-szimulátorok** a futtatókörnyezetükkel és állapotukkal,
- **Android-emulátorok** az API-szintjükkel és állapotukkal.

A lista fölötti sor jelzi, hogy az egyes források készen állnak-e, például „iOS simulators: ready   Android emulators: ready”. Az Android-emulátorok listája néhány másodperccel az ablak megnyílása után jelenik meg. Az ablak az `avdmanager list avd` futtatásával olvassa be. A tesztgépen az egyetlen létező virtuális eszközt, a `maui_preview_35` nevűt mutatta „Android API 35” futtatókörnyezettel és Shutdown állapottal. Ellenőriztem, hogy az `avdmanager` ugyanezt az eszközt sorolja fel.

A jobb oldali gombok: **Indítás**, **Leállítás**, **Szerkesztés**, **Törlés** és **Elrejtés a választókból**, majd az új iOS-szimulátorok (**New iOS simulators...**) és az **Új Android-emulátor** gomb, valamint a **Frissítés**. Az első öt a kijelölt sorra hat, és halványan jelenik meg, amíg semmi sincs kijelölve. A **Frissítés** minden forrást újra beolvas; kipróbáltuk, és a lista változatlan maradt.

A tesztben nem tudtam egérrel kijelölni egy sort sem, ezért az **Indítás**, a **Leállítás**, a **Szerkesztés**, a **Törlés** és az **Elrejtés a választókból** gombot nem próbáltuk ki.

### Új Android-emulátor {#new-android-emulator}

![Az Android virtuális eszköz létrehozása ablak](../../manual/images/android-new-emulator.png)

Az **Új Android-emulátor** gomb megnyitja az Android virtuális eszköz létrehozására szolgáló **Create Android Virtual Device** ablakot:

- Bal oldalt: **Név**, **Alapeszköz**, **Processzor**, **Operációs rendszer**, valamint a **Google API-k** és a **Google Play Áruház** jelölőnégyzet.
- Középen: tulajdonságok táblázata, mindegyikhez egy értékkel (akkumulátor, kamerák, CPU-magok, GPS, GPU-emulációs mód, LCD-pixelsűrűség, memória (RAM), SD-kártya mérete és továbbiak), minden sor végén az eltávolítására szolgáló gombbal, továbbiakhoz pedig a **Tulajdonság hozzáadása** lehetőség egy **Hozzáadás** gombbal.
- Jobb oldalt: **Részletek**.
- Alul: **Mégse** és **Mentés**.

A tesztben az **Alapeszköz** és az **Operációs rendszer** mező üres volt az ablak megnyílásakor, a **Processzor** pedig `x86_64` értéket mutatott, pedig a Mac arm64-es processzorú, és a telepített rendszerkép arm64-hez készült. Az egyetlen telepített kép `arm64-v8a` volt; nem ellenőriztem, hogy az ablak felkínálja-e. Nem töltöttem ki az űrlapot, nem nyomtam meg a **Mentés** gombot, és nem indítottam emulátort.

## Mit nem próbáltunk ki {#what-was-not-tried}

- Virtuális eszköz létrehozását, szerkesztését, indítását, leállítását és törlését.
- Az Eszközkezelőt Windowson és Linuxon, valamint az Android SDK-kezelőt macOS-en kívül bármely rendszeren.
- Program futtatását emulátoron vagy telefonon.
