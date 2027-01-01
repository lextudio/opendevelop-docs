# A Beállítások ablak

Az **Eszközök > Beállítások** megnyitja az OpenDevelop beállításait tartalmazó ablakot. A bal oldali fa kategóriákba csoportosítva sorolja fel a lapokat, a kiválasztott lap jobbra jelenik meg. Ebben a kézikönyvben az **Eszközök > Beállítások > Szövegszerkesztő > Általános** azt jelenti: nyissa meg az ablakot, válassza a **Szövegszerkesztő**, majd az **Általános** elemet.

Hogy mely lapokat látja, az a rendszerétől és a meglévő [kiegészítőktől](addins.md) függ. A **macOS Window** például csak macOS-en van meg.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Ismerkedés az OpenDeveloppal](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Általános {#general}

| Lap | Mit állít be |
|---|---|
| **Felhasználói felület nyelve** | A menük és ablakok nyelvét. A 6.0.1-es verziótól a listában minden nyelv a saját nevén szerepel. A 6.0.2-es verziótól egy [gomb a menüsorban](installation.md#language-of-the-ide) ugyanezt a választást kínálja. |
| **Megjelenés** | A vizuális stílust, az állapotsort és az eszköztárakat, valamint a dokumentumfülek helyét. |
| **IDE-téma** | Az ablakok világos, sötét vagy kék témáját. Lásd: [Betűtípusok, színek és témák](appearance.md). |
| **Billentyűzet** | A billentyűparancsokat, a 6.0.1-es verziótól pedig a billentyűsémát is. Lásd: [Billentyűparancsok](shortcuts.md). |
| **Projektek és megoldások** | A projektek összeállításának módját. Lásd: [Összeállítás](building.md#build-options). |
| **.NET SDK** | A projekteket összeállító, hibakereső és tesztelő SDK-t. Lásd: [Az OpenDevelop telepítése](installation.md#choose-the-net-sdk). |
| **Betöltés/mentés** | A felhasználói adatok betöltését, az IDE-n kívül végzett módosítások észlelését, az alapértelmezett fájlkódolást és azt, hogy a törölt fájlok a [lomtárba](projects.md#delete) kerüljenek-e. |
| **Kimeneti ablak** | A **Kimenet** panel formátumát, sortörését és betűtípusát. |
| **Feladatlista** | A **Feladatlista** panel által gyűjtött megjegyzéscímkéket. |
| **Frissítések** | Az újabb verziók keresését. Lásd: [Az OpenDevelop telepítése](installation.md#updates). |

Az új **Felhasználói felület nyelve** újraindítás nélkül érvénybe lép a menüsorban, a panelcímekben, az állapotsorban, a szerelvényböngészőben és a **Csevegés** panelen. macOS-en váltottam az angol, az egyszerűsített kínai és a japán között. Néhány szöveg újraindításig a régi nyelven marad, például az állapotsorban már megjelenített Korlátozott mód üzenet és az **Egységtesztek** panel összesítése.

A **macOS Window** és a **Terminál** lapot a [Betűtípusok, színek és témák](appearance.md) című lap írja le. A kategória tartalmazza az **Előzetes funkciók** lapot is.

## Kódolás {#coding}

**Kódgenerálás**, **Szabványos fejlécek szerkesztése** és **Kódsablonok**. A sablonokat a [Kód szerkesztése](editor.md#code-templates) írja le.

## Szövegszerkesztő {#text-editor}

A **Kódkiegészítés**, az **Általános**, a **Jelek és vonalzók** és a **Viselkedés** lapot a [Kód szerkesztése](editor.md#display-options) írja le. A **Szintaxistéma** és a **Kiemelés** lapot a [Betűtípusok, színek és témák](appearance.md). A kategória tartalmazza még a **Betűtípusok és színek**, az **XML-beállítások**, az **XML-sémák** és a **WPF-szerkesztő** lapot.

## Eszközök {#tools}

Az **iOS-aláírás**, az **Android-aláírás** és a **Windows-aláírás** lap a csapatait, kulcsait és tanúsítványait tárolja. Lásd: [Program közzététele](publishing.md#signing) és [iOS-alkalmazás aláírása](ios-apps.md#sign-the-app).

A **Külső eszközök** az OpenDevelopból indítható programokat sorolja fel. A **Szolgáltatáshivatkozások** a szolgáltatáshivatkozásokat létrehozó eszköz elérési útját állítja be. Az **Egységtesztek** az [Egységtesztek panel](unit-testing.md) beállításait tartalmazza.

## Csomagkezelés {#package-management}

**Általános** és **Csomagforrások**. Lásd: [Összeállítás](building.md#packages).

## Kiegészítők {#addins}

**Általános** és **Megbízható tárházak**. Lásd: [Kiegészítők](addins.md).

## Hibakeresés {#debugging}

Az **Általános** minden mentéskor alkalmazhatja a Hot Reload módosításait; lásd: [Hibakeresés](debugging.md#change-code-while-it-runs). A kategória tartalmazza a **Szimbólumok** lapot is.

## Tervezők és verziókezelés {#designers-and-version-control}

A **Windows Forms-tervező** lapjai: **Általános**, **Rácsbeállítások** és **Lokalizációs modell**. A **Tervezőfelület** a WPF-tervező beállításait, a **Git AddIn** a Git-parancsokét tartalmazza. Lásd: [Vizuális tervezők](designers.md) és [Git](git.md).
