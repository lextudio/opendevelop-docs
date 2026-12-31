# Menük és eszköztárak

Megjelenítheti és elrejtheti az eszköztárakat, létrehozhat sajátokat, és módosíthatja, mi van a menükben és az eszköztárakon. Ez az OpenDevelop 6.0.1 újdonsága. Az asztali verzióra vonatkozik; a webes, az Android- és az iPad-verzióban nincs meg.

## A Testreszabás ablak megnyitása {#open}

Háromféleképpen:

- Válassza az **Eszközök > Testreszabás** parancsot.
- Kattintson a jobb gombbal egy eszköztárra vagy a menüsorra, és válassza a **Testreszabás** parancsot.
- Kattintson a főablak egyik eszköztára végén lévő nyílra, válassza a **Gombok hozzáadása vagy eltávolítása** parancsot, majd a **Testreszabás** parancsot.

A módosítás azonnal érvénybe lép, ezért nincs **Mégse** gomb. Az ablakot a **Bezárás** gombbal zárhatja be.

## Eszköztárak megjelenítése, elrejtése és hozzáadása {#toolbars}

Az **Eszköztárak** lap felsorolja az eszköztárakat. Az eszköztár jelölőnégyzete megjeleníti vagy elrejti.

- Az **Új** gomb saját eszköztárat hoz létre.
- Az **Átnevezés** és a **Törlés** a saját eszköztáraihoz való.
- A **Visszaállítás** visszaállítja az IDE egy módosított eszköztárát. Előbb rákérdez.

A paneleken lévő eszköztárak nem szerepelnek ebben a listában, és nem módosíthatók.

## Menük és eszköztárak módosítása {#commands}

A **Parancsok** lapon válassza ki, mit módosít: a **Menüsor** lehetőséggel a menüsort vagy egyik almenüjét, az **Eszköztár** lehetőséggel egy eszköztárat. A lista mutatja, mi van benne.

| Gomb | Mit tesz |
|---|---|
| **Parancs hozzáadása** | Parancsot szúr a kijelölt bejegyzés elé. Kategóriából választhatja ki, vagy rákereshet. |
| **Törlés** | Kiveszi a kijelölt bejegyzést. |
| **Fel**, **Le** | Áthelyezi a kijelölt bejegyzést. |
| **Csoport kezdete** | Elválasztó vonalat tesz a kijelölt bejegyzés elé, vagy eltávolítja. |
| **Összes visszaállítása** | Visszaállítja az összes menüt és eszköztárat, és törli a saját eszköztárait. Előbb rákérdez. |

A Delete billentyű is kiveszi a kijelölt bejegyzést, az Alt a fel vagy le nyílbillentyűvel pedig áthelyezi.

Hozzáadhatja a főmenü, a főablak eszköztárai és az eszközablakok parancsait. A helyi menük parancsait nem kínálja fel.

A menüből vagy eszköztárból kivett parancs megtartja a billentyűparancsát. A billentyűparancsok módosításához válassza a **Billentyűzet** gombot, amely az **Eszközök > Beállítások > Billentyűzet** lapot nyitja meg. Lásd: [Billentyűparancsok](shortcuts.md).

## Egy eszköztár gombjai {#add-or-remove-buttons}

Egy eszköztár gyors módosításához kattintson a végén lévő nyílra, és válassza a **Gombok hozzáadása vagy eltávolítása** parancsot. Pipa jelöli, mi van az eszköztáron. A lista nyitva marad, így több gombot is módosíthat.

## Eszköztár áthelyezése {#move}

Húzza az eszköztárat a bal végén lévő fogantyújánál fogva. Egy sorban bárhová teheti, az elejére is, vagy saját sorba.

## Ha minden el van rejtve {#get-back}

Kattintson a jobb gombbal a menüsor sorára, és válassza a **Testreszabás** parancsot. Ez akkor is működik, ha minden eszköztár el van rejtve, és minden menü üres.

## Hol tárolódnak a módosítások {#where}

A módosításai a `CommandBars.xml` fájlban, a [beállításmappában](windows.md#where-layouts-are-stored) vannak. Csak azt tartalmazza, ami eltér az IDE alapállapotától, így egy későbbi verzió hozzáadhatja saját parancsait.
