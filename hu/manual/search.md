# Keresés

A **Keresés > Keresés** (Ctrl+Shift+F) a **Keresés fájlokban** ablakot nyitja meg. A megoldás fájljaiban lévő szövegben keres, és a találatokat a **Keresési eredmények** panelen mutatja. Szimbólum átnevezéséről lásd: [Kód szerkesztése](editor.md).

Ezeket a lépéseket macOS-en, [Az első OpenAvalon-program](../ui-framework/first-program.md) TipCalculator mintájával próbáltuk ki. Az ablakot és a beállításokat a 6.0.0 egyik tesztverziójában újra kipróbáltuk, az alább jelzettek szerint; a korábbi tesztek az 5.9.8-ban történtek.

## A Keresés fájlokban ablak {#the-find-in-files-window}

![A Keresés fájlokban ablak](../../manual/images/find-in-files.png)

| Mező | Mit tesz |
|---|---|
| **Keresett szöveg** | A keresendő szöveg. A lista megjegyzi a korábbi kereséseket. |
| **Keresés helye** | Hol keressen: **Aktuális dokumentum**, **Aktuális kijelölés**, **Minden megnyitott dokumentum**, **Teljes projekt** vagy **Teljes megoldás**. |
| **Fájltípusok** | Fájlnévminta, kezdetben `*.*`. |
| **Kis- és nagybetű megkülönböztetése** | Megkülönbözteti a `Percent` és a `percent` szöveget. Nélküle mindkettő találat. |
| **Csak teljes szó** | A szöveget csak teljes szóként találja meg. |
| **Reguláris kifejezések használata** | A szöveget reguláris kifejezésként értelmezi. |

Az **Összes keresése** lefuttatja a keresést, és minden találatot felsorol. A **Következő keresése** nem érhető el, amíg be nem ír szöveget. A 6.0-ban beírtam a `Percent` szöveget, és háromszor megnyomtam a **Következő keresése** gombot. A szerkesztő minden alkalommal a következő találatot jelölte ki, a kis- és nagybetű megkülönböztetése nélkül: a `percent` szöveget a `Tip.cs` 8. sorában, a `Percent` szöveget a 18. sorában és a `percent` szöveget a 20. sorában. Az ablak közben nyitva maradt. Az ablak bezárása után egyszer küldtem F3-at egy teszteszközből; a kijelölés nem mozdult, de lehet, hogy az eszköz nem úgy küldi a billentyűt, ahogyan egy billentyűzet, ezért az F3 és a **Keresés > Következő keresése** nincs megerősítve.

A **Keresés helye** neveit az OpenDevelop forráskódjából vettük; az ablak öt bejegyzést mutatott, és a teljes megoldás keresését kipróbáltuk. A beállításokat egy tesztparanccsal próbáltuk ki, amely ugyanazt a keresést a megnyitott fájlokon futtatja, a minta egy másolatával, amelyben volt egy `Words.cs` fájl, az első sora `// Percent percent PERCENT PercentX xPercent`:

- A **Kis- és nagybetű megkülönböztetése** nélkül a `Percent` keresése minden írásmódot megtalált, a `PercentX` és az `xPercent` szöveget is. Vele csak a pontos írásmódot.
- A **Csak teljes szó** kihagyta a `PercentX` és az `xPercent` szöveget. A **Kis- és nagybetű megkülönböztetése** egyidejű bekapcsolásával csak a pontos teljes szót találta meg.
- A **Reguláris kifejezések használata** mellett az `a.b` megtalálta az `a.b`, az `a1b` és az `a+b` szöveget. Nélküle csak az `a.b` szöveget. A hiányos zárójelet tartalmazó `(` minta az „Invalid pattern '(' at offset 1. Not enough )'s.” hibát adta, és nem volt találat.
- **Fájltípusok**: az 5.9.8-ban ennek a mezőnek a tesztben nem volt hatása. A 6.0-ban ugyanaz a tesztparancs a teljes megoldáson és a megnyitott fájlokon futtatva `.cs` és `.xaml` fájlokban talált egyezést a `*.*` és a `*.cs;*.xaml` mintával, csak `.cs` fájlokban a `*.cs` mintával, csak `.xaml` fájlokban a `*.xaml` mintával, és semmit a `*.txt` mintával. Ezután ugyanezeket a mintákat az ablak **Fájltípusok** mezőjébe írtam, és megnyomtam az **Összes keresése** gombot. A Keresési eredmények panel 6 találatot mutatott a `*.cs`, 2-t a `*.xaml`, 8-at a `*.cs;*.xaml` mintára, és egyet sem a `*.txt` mintára.


## A Keresési eredmények panel {#the-search-results-pad}

Nyomja meg az **Összes keresése** gombot, és a **Keresési eredmények** panel megnyílik az ablak alján.

![A Keresési eredmények panel a Percent találataival](../../manual/images/search-results.png)

A felső sor megmondja, mit kerestek, és hány találat van hány fájlban, például „Occurrences of 'Percent' (8 occurrences in 2 files)”. Minden találat egy sor, benne zárójelben a sor- és oszlopszám, a sor szövege a találattal félkövéren, és a fájl. A **Kis- és nagybetű megkülönböztetése** nélkül a `Percent` keresése a `percent` szöveget is megtalálta.

Az Ablak menü **Eszközök** eleme felsorolja a Keresési eredmények panelt (ezen a verzión nem próbáltuk ki). A panel eszköztárának végén lévő két nyilas gomb kibontja és összecsukja az összes csoportot. Az elején lévő két keresőikonos gombot nem próbáltuk ki.

## Csere {#replace}

A **Keresés > Csere** (Ctrl+H) ugyanez az ablak a szöveg módosításához. A cserét egy tesztparanccsal próbáltam ki, amely ugyanazt a munkát végzi a szerkesztőben megnyitott szövegen, és nem menti a fájlt:

- Egy csoportot tartalmazó reguláris kifejezés, a `foo\((\d+)\)` cseréje `bar[$1]` értékre, a `foo(1)` szöveget `bar[1]` szövegre, a `foo(22)` szöveget `bar[22]` szövegre cserélte.
- A **Kis- és nagybetű megkülönböztetése** és a **Csak teljes szó** mellett a `Percent` cseréje `Q`-ra csak az egyetlen önálló `Percent` szót módosította, a `percent`, `PERCENT`, `PercentX` és `xPercent` szöveget nem.

Magát az ablakot a **Csere** és az **Összes cseréje** gombbal ehhez a laphoz nem nyitottuk meg.
