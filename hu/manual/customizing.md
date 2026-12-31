# Menük és eszköztárak

Megjelenítheti és elrejtheti az eszköztárakat, létrehozhat sajátokat, és módosíthatja, mi van a menükben, az eszköztárakon és a helyi menükben. Ez az OpenDevelop 6.0.1 újdonsága. Az asztali verzióra vonatkozik; a webes, az Android- és az iPad-verzióban nincs meg.

## A Testreszabás ablak megnyitása {#open}

Háromféleképpen:

- Válassza az **Eszközök > Testreszabás** parancsot.
- Kattintson a jobb gombbal egy eszköztárra vagy a menüsorra, és válassza a **Testreszabás** parancsot.
- Kattintson a főablak egyik eszköztára végén lévő nyílra, válassza a **Gombok hozzáadása vagy eltávolítása** parancsot, majd a **Testreszabás** parancsot.

Billentyűzettel az Alt billentyűvel lépjen a menüsorra, majd nyomja le a Shift+F10 billentyűkombinációt vagy a helyi menü billentyűt. Ez megnyitja az eszköztárak listáját.

A módosítás azonnal érvénybe lép, ezért nincs **Mégse** gomb. Az ablakot a **Bezárás** gombbal zárhatja be.

## Eszköztárak megjelenítése, elrejtése és hozzáadása {#toolbars}

Az **Eszköztárak** lap felsorolja az eszköztárakat. Az eszköztár jelölőnégyzete megjeleníti vagy elrejti.

- Az **Új** gomb saját eszköztárat hoz létre.
- Az **Átnevezés** és a **Törlés** a saját eszköztáraihoz való.
- A **Visszaállítás** visszaállítja az IDE egy módosított eszköztárát. Előbb rákérdez.

A paneleken lévő eszköztárak nem szerepelnek ebben a listában, és nem módosíthatók.

## Menük és eszköztárak módosítása {#commands}

A **Parancsok** lapon válassza ki, mit módosít: a **Menüsor** lehetőséggel a menüsort vagy egyik almenüjét, az **Eszköztár** lehetőséggel egy eszköztárat, a **Helyi menü** lehetőséggel egy helyi menüt. A lista mutatja, mi van benne.

| Gomb | Mit tesz |
|---|---|
| **Parancs hozzáadása** | Parancsot szúr a kijelölt bejegyzés elé. Kategóriából választhatja ki, vagy rákereshet. |
| **Törlés** | Kiveszi a kijelölt bejegyzést. |
| **Fel**, **Le** | Áthelyezi a kijelölt bejegyzést. |
| **Csoport kezdete** | Elválasztó vonalat tesz a kijelölt bejegyzés elé, vagy eltávolítja. |
| **Kijelölés módosítása** | Módosítja a kijelölt bejegyzés nevét vagy megjelenését. Lásd [alább](#modify). |
| **Összes visszaállítása** | Visszaállítja az összes menüt és eszköztárat, és törli a saját eszköztárait. Előbb rákérdez. |

A Delete billentyű is kiveszi a kijelölt bejegyzést, az Alt a fel vagy le nyílbillentyűvel pedig áthelyezi.

Hozzáadhatja a főmenü, a főablak eszköztárai és az eszközablakok parancsait. Az a parancs, amely csak egy helyi menüben létezik, csak abba a menübe adható hozzá.

A kivett almenü vagy lista csak az **Összes visszaállítása** gombbal hozható vissza.

A menüből vagy eszköztárból kivett parancs megtartja a billentyűparancsát. A billentyűparancsok módosításához válassza a **Billentyűzet** gombot, amely az **Eszközök > Beállítások > Billentyűzet** lapot nyitja meg. Lásd: [Billentyűparancsok](shortcuts.md).

### Helyi menük {#context-menus}

A helyi menük listájában a szövegszerkesztő, a dokumentumok lapfülei, a **Projektek** panel bejegyzésfajtái, a **Kimenet** panel, a **Hibalista** és más panelek helyi menüi szerepelnek az almenüikkel együtt. A bejegyzéseket ugyanúgy adhatja hozzá, távolíthatja el, helyezheti át és csoportosíthatja, mint a menüsorban. A **Szálak** panel, a hibakereső elemleírásai és a Windows Forms-tervező helyi menüi nem szerepelnek a listában.

Az IDE egy másik nyitott ablaka újraindítás után, vagy az ott végzett következő módosítás után mutatja a változást.

### Nevek és megjelenés {#modify}

Jelöljön ki egy bejegyzést, és nyomja meg a **Kijelölés módosítása** gombot:

- A **Név...** más nevet ad a bejegyzésnek. A névben lévő `&` jelöli azt a betűt, amely a hozzáférési billentyű.
- Az **Alapértelmezett stílus**, a **Csak szöveg (mindig)**, a **Csak szöveg (menükben)** és a **Kép és szöveg** lehetőség határozza meg, mi látható. A menünek csak neve van.
- A **Visszaállítás** visszaállítja a nevet és a megjelenést.

A bejegyzés képe nem módosítható.

## Egy eszköztár gombjai {#add-or-remove-buttons}

Egy eszköztár gyors módosításához kattintson a végén lévő nyílra, és válassza a **Gombok hozzáadása vagy eltávolítása** parancsot. Pipa jelöli, mi van az eszköztáron. A lista nyitva marad, így több gombot is módosíthat.

## Eszköztár áthelyezése {#move}

Húzza az eszköztárat a bal végén lévő fogantyújánál fogva. Egy sorban bárhová teheti, az elejére is, vagy saját sorba.

## Ha minden el van rejtve {#get-back}

Kattintson a jobb gombbal a menüsor sorára, és válassza a **Testreszabás** parancsot. Ez akkor is működik, ha minden eszköztár el van rejtve, és minden menü üres.

## Hol tárolódnak a módosítások {#where}

A módosításai a `CommandBars.xml` fájlban, a [beállításmappában](windows.md#where-layouts-are-stored) vannak. Csak azt tartalmazza, ami eltér az IDE alapállapotától, így egy későbbi verzió hozzáadhatja saját parancsait.
