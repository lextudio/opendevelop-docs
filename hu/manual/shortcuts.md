# Billentyűparancsok

A 6.0.1-es verziótól a billentyűsémát az **Eszközök > Beállítások > Általános > Billentyűzet** oldalon, a **Séma** mezőben lehet kiválasztani:

- A **Visual Studio** az alapértelmezett, frissítés után is. A billentyűi az első táblázatokban találhatók, a [Fájlok](#files) résztől kezdve.
- A **[SharpDevelop](#sharpdevelop)** a 6.0.0-s verzió billentyűit tartalmazza. Válassza ezt, ha vissza szeretné kapni őket.
- A **[Rider](#rider)** az adott program billentyűit tartalmazza.

A saját maga által módosított billentyűparancsok megmaradnak. Ugyanezen az oldalon bármelyik billentyűparancsot megváltoztathatja, és a billentyűit saját sémaként mentheti.

A vessző egymás után lenyomott billentyűket jelöl, a pontosvessző két azonos hatású billentyűt választ el, a `/` pedig egy sor parancsait. A kötőjel azt jelenti, hogy nincs billentyű. Egyes billentyűket a billentyűzet vagy az asztali környezet lefoglalhat: lásd [macOS](#macos), [Linux](#linux) és [Windows](#windows).

## Fájlok {#files}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| Fájl létrehozása | **Fájl > Új > Fájl** | Ctrl+N | Cmd+N |
| Megoldás létrehozása | **Fájl > Új > Megoldás** | Ctrl+Shift+N | Cmd+Shift+N |
| Új elem hozzáadása egy projekthez | **Hozzáadás > Új elem** | Ctrl+Shift+A | Cmd+Shift+A |
| Meglévő fájl hozzáadása egy projekthez | **Hozzáadás > Meglévő elem** | Alt+Shift+A | Cmd+Option+A |
| Fájl megnyitása | **Fájl > Megnyitás > Fájl** | Ctrl+O | Cmd+O |
| Projekt vagy megoldás megnyitása | **Fájl > Megnyitás > Projekt/megoldás** | Ctrl+Shift+O | Cmd+Shift+O |
| Mentés | **Fájl > Mentés** | Ctrl+S | Cmd+S |
| Összes mentése | **Fájl > Összes mentése** | Ctrl+Shift+S | Cmd+Shift+S |
| A fájl bezárása | **Fájl > Bezárás > Fájl** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| A megoldás bezárása | **Fájl > Bezárás > Megoldás** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| A fájl újratöltése a lemezről | **Fájl > Fájl újratöltése** | – | – |
| Nyomtatás | **Fájl > Nyomtatás** | Ctrl+P | Cmd+P |

## Szerkesztés {#editing}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| Visszavonás, ismétlés | **Szerkesztés > Visszavonás**, **Szerkesztés > Ismétlés** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Kivágás, másolás, beillesztés | **Szerkesztés > Kivágás**, **Másolás**, **Beillesztés** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Beillesztés a vágólap előzményeiből | **Szerkesztés > Beszúrás > Beillesztés a vágólapgyűrűből** | Ctrl+Shift+V | Cmd+Shift+V |
| Új GUID beszúrása | **Szerkesztés > Beszúrás > Új GUID beszúrása** | Ctrl+Shift+G | Cmd+Shift+G |
| Minden kijelölése | **Szerkesztés > Összes kijelölése** | Ctrl+A | Cmd+A |
| A sor törlése | **Sor törlése** | Ctrl+Shift+L | Cmd+Shift+L |
| A kijelölés körbevétele kóddal | **Szerkesztés > Formátum > Körbevétel** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| A kijelölés megjegyzésbe foglalása | **Szerkesztés > Formátum > Terület megjegyzésbe foglalása** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Behúzás | **Szerkesztés > Formátum > Behúzás** | Ctrl+I | Cmd+I |
| Újraformázás | **Szerkesztés > Formátum > Újraformázás** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| A using direktívák eltávolítása és rendezése | **Using direktívák eltávolítása és rendezése** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Gyorsjavítások megjelenítése | A villanykörte | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| A kurzornál lévő blokk összecsukása vagy kibontása | **Szerkesztés > Összecsukás > Összecsukás/kibontás** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| Minden blokk összecsukása vagy kibontása | **Szerkesztés > Összecsukás > Minden összecsukása/kibontása** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| A metódustörzsek összecsukása | **Szerkesztés > Összecsukás > Csak a definíciók megjelenítése** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## Keresés és navigálás {#search-and-navigation}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| Keresés | **Keresés > Keresés** | Ctrl+Shift+F | Cmd+Shift+F |
| A következő találat keresése | **Keresés > Következő keresése** | F3 | F3 |
| Csere | **Keresés > Csere** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| Ugrás sorra, típusra vagy fájlra | **Keresés > Ugrás** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Ugrás a definícióra | **Keresés > Ugrás a definícióra** | F12 | F12 |
| Ugrás a típus definíciójára | **Ugrás a típusdefinícióra** | – | – |
| Minden használat keresése | **Keresés > Hivatkozások keresése** | Shift+F12 | Shift+F12 |
| A hívók keresése | **Hívók keresése** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Ugrás a megvalósításra | **Keresés > Ugrás a megvalósításra** | Ctrl+F12 | Cmd+F12 |
| Származtatott szimbólumok keresése | **Keresés > Származtatott szimbólumok keresése** | F6 | F6 |
| Alapszimbólumok keresése | **Keresés > Alapszimbólumok keresése** | Alt+Home | Option+Home |
| Ugrás a zárójel párjára | **Keresés > Ugrás a zárójel párjára** | Ctrl+] | Cmd+] |
| Visszalépés, előrelépés | **Navigálás vissza**, **Navigálás előre** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| Szimbólum átnevezése | **Keresés > Átnevezés** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Könyvjelző elhelyezése vagy törlése | **Keresés > Könyvjelző elhelyezése/törlése** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Ugrás a következő vagy előző könyvjelzőre | **Keresés > Következő könyvjelző**, **Előző könyvjelző** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Minden könyvjelző törlése | **Keresés > Minden könyvjelző törlése** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Összeállítás és hibakeresés {#building-and-debugging}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| A megoldás összeállítása | **Összeállítás > Megoldás összeállítása** | Ctrl+Shift+B | Cmd+Shift+B |
| A megoldás újbóli összeállítása | **Összeállítás > Megoldás újbóli összeállítása** | Alt+F8 | Option+F8 |
| A kijelölt projekt összeállítása vagy újbóli összeállítása | A projekt parancsai az **Összeállítás** menüben | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Futó összeállítás leállítása | **Összeállítás > Összeállítás megszakítása** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Futtatás vagy folytatás megállás után | **Hibakeresés > Futtatás**, **Hibakeresés folytatása** | F5 / F5 | F5 / F5 |
| Futtatás hibakereső nélkül | **Hibakeresés > Futtatás hibakereső nélkül** | Ctrl+F5 | Option+F5 |
| Az utolsó összeállítás futtatása | **Hibakeresés > Utolsó összeállítás futtatása** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| A program leállítása | **Hibakeresés > Folyamat leállítása** | Shift+F5 | Shift+F5 |
| A program szüneteltetése | **Hibakeresés > Megszakítás** | Ctrl+Alt+Break | Cmd+Option+Break |
| Csatlakozás futó programhoz | **Hibakeresés > Csatlakozás folyamathoz** | Ctrl+Alt+P | Cmd+Option+P |
| Kódmódosítások alkalmazása a futó programra | **Hot Reload-módosítások alkalmazása** | Alt+F10 | Option+F10 |
| Átlépés, belépés, kilépés | **Hibakeresés > Átlépés**, **Belépés**, **Kilépés** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Belépés a sor egyik hívásába | **Belépés adott hívásba** | Shift+Alt+F11 | Shift+Option+F11 |
| Töréspont elhelyezése vagy törlése | **Hibakeresés > Töréspont elhelyezése/törlése** | F9 | F9 |
| A kurzor soráig futtatás hibakeresés közben (6.0.1-től) | **Futtatás a kurzorig** | Ctrl+F10 | Cmd+F10 |
| Futtatás a kurzor soráig a töréspontok figyelmen kívül hagyásával | **Futtatás kényszerítése a kurzorig** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Egy másik sor utasításának futtatása következőként | **Aktuális utasítás beállítása** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| Visszatérés a következőként lefutó sorhoz | **Következő utasítás megjelenítése** | Alt+Num * | Option+Num * |
| Egy érték megtekintése, amíg a program áll | **Gyorsfigyelés** | Shift+F9 | Shift+F9 |
| Kód küldése a [C# vagy F# Interactive](interactive.md) ablakba | **Szerkesztés > Küldés a C# Interactive-nak**, **Küldés az F# Interactive-nak** | Alt+Enter | Option+Enter |
| Kifejezés figyelése | **Hibakeresés > Figyelőkifejezés hozzáadása** | Ctrl+F7 | Cmd+F7 |

A 6.0.1-es verziótól a Shift+F10 vagy a menübillentyű megnyitja a helyi menüt a **Projektek** panelen és a hibakereső paneljein. A szerkesztőben a menü a kurzornál nyílik meg.

## Ablakok és panelek {#windows-and-pads}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| A Tulajdonságok panel megjelenítése | **Nézet > Tulajdonságok** | F4 | F4 |
| A Projektek panel megjelenítése | **Nézet > Projektek** | Ctrl+Alt+L | Cmd+Option+L |
| Az Eszközök panel megjelenítése | **Nézet > Eszközök** | Ctrl+Alt+X | Cmd+Option+X |
| A Kimenet panel megjelenítése | **Nézet > Kimenet** | Ctrl+Alt+O | Cmd+Option+O |
| A Vázlat panel megjelenítése | **Nézet > Vázlat** | Ctrl+Alt+T | Cmd+Option+T |
| A Hibalista megjelenítése | **Nézet > Hibalista** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| A Feladatlista megjelenítése | **Nézet > Feladatlista** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| A Keresési eredmények panel megjelenítése | **Nézet > Eszközök > Keresési eredmények** | – | – |
| A Könyvjelzők panel megjelenítése | **Nézet > Eszközök > Könyvjelzők** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Az Egységtesztek panel megjelenítése | **Nézet > Eszközök > Egységtesztek** | – | – |
| A Git-módosítások panel megjelenítése | **Nézet > Git-módosítások** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| A Git Workbench megnyitása | **Git Workbench** | – | – |
| A hibakereső paneljeinek megjelenítése: Töréspontok, Hívási verem, Szálak | **Nézet > Hibakeresés** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| A hibakereső paneljeinek megjelenítése: Betöltött modulok, Regiszterek, Visszafejtett gépi kód | **Nézet > Hibakeresés** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| A hibakereső paneljeinek megjelenítése: Folyamatok, Konzol | **Nézet > Hibakeresés** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| A terminál megjelenítése | **Nézet > Terminál** | `` Ctrl+` `` | `` Control+` `` |
| Másik terminál indítása | **Nézet > Új terminál** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ugrás a következő vagy előző fülre | **Ablak > Következő ablak**, **Előző ablak** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| Előnézeti fül nyitva tartása | **Ablak > Lap nyitva tartása** | Ctrl+Alt+Home | Cmd+Option+Home |
| Teljes képernyő | **Teljes képernyő** | Alt+Shift+Enter | Option+Shift+Enter |
| Egy Windows Forms-terv kódjának megjelenítése | **Kód megjelenítése** | F7 | F7 |
| A beállítások megnyitása | **Eszközök > Beállítások** | – | – |
| Környezetfüggő súgó | **Súgó > Környezetfüggő súgó** | F1 | F1 |
| Súgótémakörök | **Súgó > Súgótémakörök** | Alt+F1 | Option+F1 |

## SharpDevelop séma {#sharpdevelop}

Ezek a 6.0.0-s verzió billentyűi.

### Fájlok {#sd-files}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| Fájl létrehozása | **Fájl > Új > Fájl** | Ctrl+N | Cmd+N |
| Megoldás létrehozása | **Fájl > Új > Megoldás** | Ctrl+Shift+N | Cmd+Shift+N |
| Fájl megnyitása | **Fájl > Megnyitás > Fájl** | Ctrl+O | Cmd+O |
| Projekt vagy megoldás megnyitása | **Fájl > Megnyitás > Projekt/megoldás** | Ctrl+Shift+O | Cmd+Shift+O |
| Mentés | **Fájl > Mentés** | Ctrl+S | Cmd+S |
| Összes mentése | **Fájl > Összes mentése** | Ctrl+Shift+S | Cmd+Shift+S |
| A fájl bezárása | **Fájl > Bezárás > Fájl** | Ctrl+F4 | Cmd+F4 |
| A megoldás bezárása | **Fájl > Bezárás > Megoldás** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| A fájl újratöltése a lemezről | **Fájl > Fájl újratöltése** | Ctrl+Shift+U | Cmd+Shift+U |
| Nyomtatás | **Fájl > Nyomtatás** | Ctrl+P | Cmd+P |

### Szerkesztés {#sd-editing}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| Visszavonás, ismétlés | **Szerkesztés > Visszavonás**, **Szerkesztés > Ismétlés** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Kivágás, másolás, beillesztés | **Szerkesztés > Kivágás**, **Másolás**, **Beillesztés** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Beillesztés a vágólap előzményeiből | **Szerkesztés > Beszúrás > Beillesztés a vágólapgyűrűből** | Ctrl+Shift+V | Cmd+Shift+V |
| Új GUID beszúrása | **Szerkesztés > Beszúrás > Új GUID beszúrása** | Ctrl+Shift+G | Cmd+Shift+G |
| Minden kijelölése | **Szerkesztés > Összes kijelölése** | Ctrl+A | Cmd+A |
| A sor törlése | **Sor törlése** | Ctrl+D | Cmd+D |
| A kijelölés körbevétele kóddal | **Szerkesztés > Formátum > Körbevétel** | Ctrl+J | Cmd+J |
| A kijelölés megjegyzésbe foglalása | **Szerkesztés > Formátum > Terület megjegyzésbe foglalása** | Ctrl+/ | Cmd+/ |
| Behúzás | **Szerkesztés > Formátum > Behúzás** | Ctrl+I | Cmd+I |
| Újraformázás | **Szerkesztés > Formátum > Újraformázás** | Ctrl+Shift+I | Cmd+Shift+I |
| Gyorsjavítások megjelenítése | A villanykörte | Ctrl+T | Cmd+T |
| A kurzornál lévő blokk összecsukása vagy kibontása | **Szerkesztés > Összecsukás > Összecsukás/kibontás** | Ctrl+Shift+M | Cmd+Shift+M |
| Minden blokk összecsukása vagy kibontása | **Szerkesztés > Összecsukás > Minden összecsukása/kibontása** | Ctrl+Shift+L | Cmd+Shift+L |
| A metódustörzsek összecsukása | **Szerkesztés > Összecsukás > Csak a definíciók megjelenítése** | Ctrl+Shift+P | Cmd+Shift+P |

### Keresés és navigálás {#sd-search-and-navigation}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| Keresés | **Keresés > Keresés** | Ctrl+Shift+F | Cmd+Shift+F |
| A következő találat keresése | **Keresés > Következő keresése** | F3 | F3 |
| Csere | **Keresés > Csere** | Ctrl+H | Control+H |
| Ugrás sorra, típusra vagy fájlra | **Keresés > Ugrás** | Ctrl+G | Cmd+G |
| Ugrás a definícióra | **Keresés > Ugrás a definícióra** | Ctrl+Enter | Cmd+Enter |
| Minden használat keresése | **Keresés > Hivatkozások keresése** | F12 | F12 |
| Ugrás a megvalósításra | **Keresés > Ugrás a megvalósításra** | Ctrl+F12 | Cmd+F12 |
| Származtatott szimbólumok keresése | **Keresés > Származtatott szimbólumok keresése** | F6 | F6 |
| Alapszimbólumok keresése | **Keresés > Alapszimbólumok keresése** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| Ugrás a zárójel párjára | **Keresés > Ugrás a zárójel párjára** | Ctrl+B | Cmd+B |
| Szimbólum átnevezése | **Keresés > Átnevezés** | Ctrl+R | Cmd+R |
| Könyvjelző elhelyezése vagy törlése | **Keresés > Könyvjelző elhelyezése/törlése** | Ctrl+M | Control+M |
| Ugrás a következő vagy előző könyvjelzőre | **Keresés > Következő könyvjelző**, **Előző könyvjelző** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Összeállítás és hibakeresés {#sd-building-and-debugging}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| A megoldás összeállítása | **Összeállítás > Megoldás összeállítása** | F8 | F8 |
| A megoldás újbóli összeállítása | **Összeállítás > Megoldás újbóli összeállítása** | Alt+F8 | Option+F8 |
| A kijelölt projekt összeállítása vagy újbóli összeállítása | A projekt parancsai az **Összeállítás** menüben | F9 / Alt+F9 | F9 / Option+F9 |
| Futó összeállítás leállítása | **Összeállítás > Összeállítás megszakítása** | Pause | Pause |
| Futtatás vagy folytatás megállás után | **Hibakeresés > Futtatás**, **Hibakeresés folytatása** | F5 / F5 | F5 / F5 |
| Futtatás hibakereső nélkül | **Hibakeresés > Futtatás hibakereső nélkül** | Ctrl+F5 | Control+F5 |
| Az utolsó összeállítás futtatása | **Hibakeresés > Utolsó összeállítás futtatása** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| A program leállítása | **Hibakeresés > Folyamat leállítása** | Shift+F5 | Shift+F5 |
| Átlépés, belépés, kilépés | **Hibakeresés > Átlépés**, **Belépés**, **Kilépés** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Belépés a sor egyik hívásába | **Belépés adott hívásba** | Shift+Alt+F11 | Shift+Option+F11 |
| Töréspont elhelyezése vagy törlése | **Hibakeresés > Töréspont elhelyezése/törlése** | F7 | F7 |
| A kurzor soráig futtatás hibakeresés közben (6.0.1-től) | **Futtatás a kurzorig** | Ctrl+F10 | Cmd+F10 |
| Futtatás a kurzor soráig a töréspontok figyelmen kívül hagyásával | **Futtatás kényszerítése a kurzorig** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Egy érték megtekintése, amíg a program áll | **Gyorsfigyelés** | Shift+F9 | Shift+F9 |
| Kód küldése a [C# vagy F# Interactive](interactive.md) ablakba | **Szerkesztés > Küldés a C# Interactive-nak**, **Küldés az F# Interactive-nak** | Alt+Enter | Option+Enter |
| Kifejezés figyelése | **Hibakeresés > Figyelőkifejezés hozzáadása** | Ctrl+F7 | Cmd+F7 |

### Ablakok és panelek {#sd-windows-and-pads}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| A Tulajdonságok panel megjelenítése | **Nézet > Tulajdonságok** | F4 | F4 |
| A terminál megjelenítése | **Nézet > Terminál** | `` Ctrl+` `` | `` Control+` `` |
| Másik terminál indítása | **Nézet > Új terminál** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ugrás a következő vagy előző fülre | **Ablak > Következő ablak**, **Előző ablak** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| Előnézeti fül nyitva tartása | **Ablak > Lap nyitva tartása** | Ctrl+Alt+Home | Cmd+Option+Home |
| Környezetfüggő súgó | **Súgó > Környezetfüggő súgó** | F1 | F1 |
| Súgótémakörök | **Súgó > Súgótémakörök** | Alt+F1 | Option+F1 |

## Rider séma {#rider}

Csak azok a parancsok szerepelnek, amelyeknek ebben a sémában van billentyűjük.

### Fájlok {#rider-files}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| Fájl létrehozása | **Fájl > Új > Fájl** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Fájl megnyitása | **Fájl > Megnyitás > Fájl** | Ctrl+O | Cmd+O |
| Projekt vagy megoldás megnyitása | **Fájl > Megnyitás > Projekt/megoldás** | Ctrl+Shift+O | Cmd+Shift+O |
| Mentés | **Fájl > Mentés** | Ctrl+S | Cmd+S |
| Összes mentése | **Fájl > Összes mentése** | Ctrl+Shift+S | Cmd+Shift+S |
| A fájl bezárása | **Fájl > Bezárás > Fájl** | Ctrl+F4 | Cmd+F4 |
| A megoldás bezárása | **Fájl > Bezárás > Megoldás** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Nyomtatás | **Fájl > Nyomtatás** | Ctrl+P | Cmd+P |

### Szerkesztés {#rider-editing}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| Visszavonás, ismétlés | **Szerkesztés > Visszavonás**, **Szerkesztés > Ismétlés** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Kivágás, másolás, beillesztés | **Szerkesztés > Kivágás**, **Másolás**, **Beillesztés** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Beillesztés a vágólap előzményeiből | **Szerkesztés > Beszúrás > Beillesztés a vágólapgyűrűből** | Ctrl+Shift+V | Cmd+Shift+V |
| Új GUID beszúrása | **Szerkesztés > Beszúrás > Új GUID beszúrása** | Ctrl+Shift+G | Cmd+Shift+G |
| Minden kijelölése | **Szerkesztés > Összes kijelölése** | Ctrl+A | Cmd+A |
| A kijelölés körbevétele kóddal | **Szerkesztés > Formátum > Körbevétel** | Ctrl+Alt+T | Cmd+Option+T |
| A kijelölés megjegyzésbe foglalása | **Szerkesztés > Formátum > Terület megjegyzésbe foglalása** | Ctrl+/ | Cmd+/ |
| Behúzás | **Szerkesztés > Formátum > Behúzás** | Ctrl+Alt+I | Cmd+Option+I |
| Újraformázás | **Szerkesztés > Formátum > Újraformázás** | Ctrl+Alt+L | Cmd+Option+L |
| Gyorsjavítások megjelenítése | A villanykörte | Alt+Enter | Option+Enter |
| A kurzornál lévő blokk összecsukása vagy kibontása | **Szerkesztés > Összecsukás > Összecsukás/kibontás** | Ctrl+. | Cmd+. |
| Minden blokk összecsukása vagy kibontása | **Szerkesztés > Összecsukás > Minden összecsukása/kibontása** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| A metódustörzsek összecsukása | **Szerkesztés > Összecsukás > Csak a definíciók megjelenítése** | Ctrl+Shift+P | Cmd+Shift+P |

### Keresés és navigálás {#rider-search-and-navigation}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| Keresés | **Keresés > Keresés** | Ctrl+Shift+F | Cmd+Shift+F |
| A következő találat keresése | **Keresés > Következő keresése** | F3 | F3 |
| Csere | **Keresés > Csere** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| Ugrás sorra, típusra vagy fájlra | **Keresés > Ugrás** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| Ugrás a definícióra | **Keresés > Ugrás a definícióra** | Ctrl+B | Cmd+B |
| Ugrás a típus definíciójára | **Ugrás a típusdefinícióra** | Ctrl+Shift+B | Cmd+Shift+B |
| Minden használat keresése | **Keresés > Hivatkozások keresése** | Alt+F7 | Option+F7 |
| Ugrás a megvalósításra | **Keresés > Ugrás a megvalósításra** | Ctrl+Alt+B | Cmd+Option+B |
| Származtatott szimbólumok keresése | **Keresés > Származtatott szimbólumok keresése** | F6 | F6 |
| Alapszimbólumok keresése | **Keresés > Alapszimbólumok keresése** | Ctrl+U | Cmd+U |
| Ugrás a zárójel párjára | **Keresés > Ugrás a zárójel párjára** | Ctrl+Shift+M | Cmd+Shift+M |
| Visszalépés, előrelépés | **Navigálás vissza**, **Navigálás előre** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Szimbólum átnevezése | **Keresés > Átnevezés** | Shift+F6 | Shift+F6 |
| Könyvjelző elhelyezése vagy törlése | **Keresés > Könyvjelző elhelyezése/törlése** | F11 | F11 |

### Összeállítás és hibakeresés {#rider-building-and-debugging}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| A megoldás összeállítása | **Összeállítás > Megoldás összeállítása** | Ctrl+F9 | Cmd+F9 |
| Futó összeállítás leállítása | **Összeállítás > Összeállítás megszakítása** | Pause | Pause |
| Futtatás vagy folytatás megállás után | **Hibakeresés > Futtatás**, **Hibakeresés folytatása** | Shift+F9 / F9 | Shift+F9 / F9 |
| Futtatás hibakereső nélkül | **Hibakeresés > Futtatás hibakereső nélkül** | Shift+F10 | Shift+F10 |
| Az utolsó összeállítás futtatása | **Hibakeresés > Utolsó összeállítás futtatása** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| A program leállítása | **Hibakeresés > Folyamat leállítása** | Ctrl+F2 | Cmd+F2 |
| Csatlakozás futó programhoz | **Hibakeresés > Csatlakozás folyamathoz** | Ctrl+Alt+F5 | – |
| Átlépés, belépés, kilépés | **Hibakeresés > Átlépés**, **Belépés**, **Kilépés** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| Belépés a sor egyik hívásába | **Belépés adott hívásba** | Shift+F7 | Shift+F7 |
| Töréspont elhelyezése vagy törlése | **Hibakeresés > Töréspont elhelyezése/törlése** | Ctrl+F8 | Cmd+F8 |
| A kurzor soráig futtatás hibakeresés közben (6.0.1-től) | **Futtatás a kurzorig** | Alt+F9 | Option+F9 |
| Futtatás a kurzor soráig a töréspontok figyelmen kívül hagyásával | **Futtatás kényszerítése a kurzorig** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Egy érték megtekintése, amíg a program áll | **Gyorsfigyelés** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Kód küldése a [C# vagy F# Interactive](interactive.md) ablakba | **Szerkesztés > Küldés a C# Interactive-nak**, **Küldés az F# Interactive-nak** | Ctrl+\\ | Cmd+\\ |
| Kifejezés figyelése | **Hibakeresés > Figyelőkifejezés hozzáadása** | Ctrl+F7 | Cmd+F7 |

### Ablakok és panelek {#rider-windows-and-pads}

| Teendő | Parancs | Windows, Linux | macOS |
|---|---|---|---|
| A Tulajdonságok panel megjelenítése | **Nézet > Tulajdonságok** | F4 | F4 |
| A Projektek panel megjelenítése | **Nézet > Projektek** | Alt+1 | Cmd+1 |
| A Kimenet panel megjelenítése | **Nézet > Kimenet** | Alt+4 | Cmd+4 |
| A Vázlat panel megjelenítése | **Nézet > Vázlat** | Alt+7 | Cmd+7 |
| A Hibalista megjelenítése | **Nézet > Hibalista** | Alt+6 | Cmd+6 |
| A Keresési eredmények panel megjelenítése | **Nézet > Eszközök > Keresési eredmények** | Alt+3 | Cmd+3 |
| A Könyvjelzők panel megjelenítése | **Nézet > Eszközök > Könyvjelzők** | Shift+F11 | Shift+F11 |
| Az Egységtesztek panel megjelenítése | **Nézet > Eszközök > Egységtesztek** | Alt+Shift+8 | Cmd+Shift+8 |
| A Git-módosítások panel megjelenítése | **Nézet > Git-módosítások** | Alt+0 | Cmd+0 |
| A Git Workbench megnyitása | **Git Workbench** | Alt+9 | Cmd+9 |
| A hibakereső paneljeinek megjelenítése: Töréspontok, Hívási verem, Szálak | **Nézet > Hibakeresés** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| A terminál megjelenítése | **Nézet > Terminál** | Alt+F12 | Option+F12 |
| Másik terminál indítása | **Nézet > Új terminál** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ugrás a következő vagy előző fülre | **Ablak > Következő ablak**, **Előző ablak** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| Előnézeti fül nyitva tartása | **Ablak > Lap nyitva tartása** | Ctrl+Alt+Home | Cmd+Option+Home |
| A beállítások megnyitása | **Eszközök > Beállítások** | Ctrl+Alt+S | Cmd+Option+S |
| Környezetfüggő súgó | **Súgó > Környezetfüggő súgó** | F1 | F1 |
| Súgótémakörök | **Súgó > Súgótémakörök** | Alt+F1 | Option+F1 |

## macOS {#macos}

A táblázatok macOS oszlopa úgy nevezi meg a billentyűket, ahogy a Macen hívják őket. A Control billentyű ott is működik, ahol a Command, ezért ahol a Commanddal való kombinációt a macOS magának tartja, ott Control szerepel.

- Az F billentyűk a Macet vezérlik, amíg le nem nyomva tartja az Fn billentyűt, vagy be nem kapcsolja a macOS billentyűzetbeállításaiban **Az F1, F2 stb. billentyűk használata szabványos funkcióbillentyűkként** lehetőséget.
- A macOS az F11 billentyűre megjeleníti az asztalt. Módosítsa ezt a billentyűt a billentyűzetbeállításokban, vagy adjon más billentyűt a parancsnak.
- A Mac billentyűzetén nincs Pause és Break billentyű.

## Linux {#linux}

Linuxon a billentyűk ugyanazok, mint Windowson. Az asztali környezet elkaphat egy billentyűt, mielőtt az OpenDevelop megkapná. Ubuntun például a Ctrl+Alt+T terminált nyit, a Ctrl+Alt+L zárolhatja a képernyőt, a Ctrl+Alt+F10 nem érkezik meg, a Ctrl+Alt+Left és a Ctrl+Alt+Right munkaterületet válthat, az Alt+F7, Alt+F8 és Alt+F10 pedig ablakot mozgat, átméretez és teljes méretre állít. Adjon más billentyűt a parancsnak az **Eszközök > Beállítások > Általános > Billentyűzet** helyen, vagy módosítsa az asztali környezet billentyűjét.

## Windows {#windows}

Az AltGr és egy betű mindig a hozzá tartozó karaktert írja be. Ctrl+Alt billentyűparancshoz a bal oldali Alt billentyűt használja.
