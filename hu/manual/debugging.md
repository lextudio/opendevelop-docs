---
description: Hibakeresés .NET-programokban az OpenDeveloppal. Töréspontok, lépésenkénti végrehajtás, változók, figyelőkifejezések, csatlakozás folyamathoz és indítási profilok, a billentyűparancsokkal együtt.
---

# Hibakeresés

Ez a lap egy kis programot használ. Ha követni szeretné, hozzon létre egy konzolalkalmazást [Az első projekt](first-project.md) című lap szerint, és cserélje le a `Program.cs` tartalmát:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [C# tanulása](walkthroughs/learn-csharp.md), [Az első konzolprogram](walkthroughs/first-console-program.md), [TypeScript-program írása](walkthroughs/first-node-program.md), [Haladó hibakeresés](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Megállás egy sornál {#stop-at-a-line}

1. Kattintson a margóra a `total += i;` sortól balra, vagy vigye a kurzort a sorra, és nyomja le az F9 billentyűt. A töréspontot piros jel mutatja.
2. Nyomja le az F5 billentyűt. A program elindul, és a sor futtatása előtt megáll.
3. Nézze meg a **Helyi változók** panelt: a `total` értéke 0, az `i` értéke 1.
   ![A program a töréspontnál áll, és a panel mutatja a változókat](../../manual/images/debugging.png)

4. Nyomja le az F10 billentyűt a sor futtatásához. A `total` értéke 1 lesz.
5. Az F5 billentyűvel folytathatja a futást, amíg a program újra el nem éri a töréspontot, a Shift+F5 billentyűkkel pedig befejezheti a programot.

## Parancsok {#commands}

| Művelet | Parancs | Billentyűparancs |
|---|---|---|
| Indítás a hibakeresőben | **Hibakeresés > Futtatás** | F5 |
| Indítás a hibakereső nélkül | **Hibakeresés > Futtatás hibakereső nélkül** | Ctrl+F5 (macOS-en Alt+F5) |
| Töréspont beállítása vagy eltávolítása | **Hibakeresés > Töréspont elhelyezése/törlése** | F9 |
| A sor futtatása | **Hibakeresés > Átlépés** | F10 |
| Belépés a sorban hívott metódusba | **Hibakeresés > Belépés** | F11 |
| A metódus befejezése és megállás a hívójában | **Hibakeresés > Kilépés** | Shift+F11 |
| Futtatás a következő töréspontig | **Hibakeresés > Hibakeresés folytatása** | F5 |
| A futó program megállítása ott, ahol éppen tart | **Hibakeresés > Megszakítás** | |
| A program befejezése | **Hibakeresés > Folyamat leállítása** | Shift+F5 |
| A hibakeresés befejezése, miközben a program tovább fut | **Hibakeresés > Leválasztás** | |

Amíg a program áll, a szerkesztő helyi menüjében a **Futtatás a kurzorig** és az **Aktuális utasítás beállítása** parancs is megtalálható.

A 6.0.1-es verziótól a Ctrl+F10 (macOS-en Cmd+F10) hibakeresés közben a kurzor soráig futtatja a programot. Szintén a 6.0.1-es verziótól a saját ablakban lévő dokumentumok és a lapcsoportok a helyükön maradnak, amikor a hibakeresés elindul vagy befejeződik, a billentyűzet pedig visszakerül a dokumentumba.

## Többet tudó töréspontok {#breakpoints-that-do-more}

Kattintson a jobb gombbal egy töréspontra, ha módosítani szeretné, hogy mikor álljon meg:

- **Feltételes**: csak akkor, ha egy kifejezés igaz, például `i == 2`.
- **Találatszám**: csak akkor, ha a program adott számú alkalommal elérte a sort. Írja be az `5`, a `>=5`, vagy minden harmadik alkalomhoz a `%3` értéket.
- **Napló**: nem áll meg, hanem üzenetet ír a kimenetre.

A **Töréspontok** panel felsorolja az összes töréspontot. Itt letilthat egy töréspontot anélkül, hogy elveszítené.

## A program vizsgálata {#look-at-the-program}

Ezek a panelek a **Nézet > Hibakeresés** menüben találhatók:

| Panel | Tartalom |
|---|---|
| **Helyi változók** | Az aktuális metódus változói |
| **Figyelő** | Az Ön által megadott kifejezések |
| **Hívási verem** | Az aktuális sorhoz vezető hívások; duplán kattintva egy hívásra odaugorhat |
| **Szálak** | A program szálai |
| **Konzol** | Kiértékeli a beírt kifejezést |
| **Betöltött modulok** | A betöltött szerelvények |

## Mit indítson az F5 {#choose-what-f5-starts}

Az F5 az indítási projektet indítja el, amelyet a **Projekt > Beállítás indítási projektként** paranccsal adhat meg. A Hibakeresés eszköztár listája a projekt `Properties/launchSettings.json` fájljában lévő profilokat tartalmazza, amelyek argumentumokat, környezeti változókat és URL-címeket állítanak be. Ha a projekt több platformot céloz, a lista azt is eldönti, melyik fusson.

A [megoldás nélkül megnyitott](projects.md#open-a-folder) mappában a `.vscode/launch.json` fájlja alapján végezhet hibakeresést. Egyetlen `node` konfigurációt próbáltam ki: az eszköztár **Futtatás** gombja elindította a programot az `args` értékeivel, és a program megállt egy töréspontnál. Ehhez Node.js szükséges. A többi konfigurációtípust nem próbáltam ki.

## Hibakeresés egy már futó programban {#debug-something-that-already-runs}

A **Hibakeresés > Csatlakozás folyamathoz** parancs egy futó .NET-programhoz csatlakoztatja a hibakeresőt. A **Hibakeresés > Végrehajtható fájl hibakeresése** parancs olyan programot indít el, amely nem része a megoldásnak. Akkor is csatlakozhat, ha már hibakeresést végez egy másik programban.

A hibakeresés befejezéséhez válasszon az alábbiak közül:

| Parancs | Olyan program, amelyhez Ön csatlakozott | Olyan program, amelyet az OpenDevelop indított |
|---|---|---|
| **Hibakeresés > Folyamat leállítása** | Tovább fut | Befejeződik |
| **Hibakeresés > Leválasztás** | Tovább fut | Tovább fut |

Mindkettő az összes olyan programra hat, amelyben hibakeresést végez. A csatlakoztatott program akkor is tovább fut, ha bezárja az OpenDevelopot. A két parancsot macOS-en próbáltam ki konzolalkalmazásokkal, Windowson és Linuxon nem, és az OpenDevelop bezárását sem próbáltam ki.

A **Hibakeresés > Újracsatlakozás a folyamathoz** parancs ismét a legutóbbi programhoz csatlakozik, akkor is, ha azt közben újraindították. macOS-en próbáltam ki egy konzolalkalmazással.

## Hibakeresés több programban {#debug-several-programs}

A hibakereső egyszerre több programot is kezelhet, például több [indítási projektet](projects.md#the-startup-project), egy [Aspire](aspire.md)-alkalmazás szolgáltatásait vagy egy olyan folyamatot, amelyhez hibakeresés közben csatlakozik. Ha az egyik program megáll, a többi is szünetel, a **Folytatás** parancs pedig mindegyiket továbbfuttatja. Ha azt szeretné, hogy a többi tovább fusson, törölje a jelölést a **Minden program megállítása, ha az egyik megáll** jelölőnégyzetből az **Eszközök > Beállítások > Hibakeresés** lapon. Ezt a szüneteltetést nem próbáltam ki.

A hibakereső paneljei, a **Folytatás** parancs és a léptetőparancsok egyetlen programot követnek. A programot a Hibakeresés eszköztáron lévő folyamatlistában választhatja ki, vagy a **Folyamatok** ablakban duplán rákattintva. Ha egy másik program akkor áll meg, amikor egy már megállított programot vizsgál, az IDE a folytatás után jeleníti meg.

A **Leállítás** parancs mindegyik program hibakeresését befejezi. Azok, amelyekhez Ön csatlakozott, tovább futnak.

Két indítási projektet és egy Aspire-alkalmazás két szolgáltatását próbáltam ki Apple-chipes macOS-en, az IDE automatizálásán keresztül: mindkét program szerepelt a listában, mindkettőt ki lehetett választani, és a **Leállítás** parancs befejezte őket. Egy második programhoz is csatlakoztam: a **Leállítás** parancs befejezte az elindított programot, a csatlakoztatott pedig tovább futott. Azt nem próbáltam ki, hogy egy másik program megáll, miközben egyet vizsgálok.

## Belépés egy csomagba {#step-into-a-package}

A hibakereső a SourceLink segítségével meg tudja nyitni egy NuGet-csomag forráskódját, ha a csomag rögzíti, hol található a forrása. A forráskód akkor töltődik le, amikor belép a csomagba, vagy kijelöli annak egyik keretét. Ezt nem próbáltam ki.

## Hibakeresés forráskód nélküli kódban {#decompiled-code}

Egy kódtárban a forráskódja nélkül is végezhet hibakeresést. Az OpenDevelop visszafejti C#-kódra.

1. Szüneteltesse a programot, például egy töréspontnál.
2. A **Hívási verem** ablak kihagyja a kódtárak kereteit. Kattintson benne a jobb gombbal, és válassza a **Külső kód megjelenítése** parancsot. Az a visszafejtett keret, amelyben a program megállt, mindig szerepel a listában.
3. Kattintson duplán a kódtár egyik keretére. A visszafejtett fájl az éppen futó utasításnál nyílik meg.
4. Állítson be töréspontokat ebben a fájlban, nézze meg a helyi változókat, vagy lépkedjen a kódban.

A lapon egy lakat látható, a név után pedig a **[visszafejtett]** felirat, és a kódtár megjelenik a **Projektek** panelen. A kódot olvashatja, de nem módosíthatja. A töréspontok akkor is működnek, ha újra elindítja a programot. Ha a hibakereső megtalálja a kódtár eredeti szimbólumait és forráskódját, azokat jeleníti meg, és nem végez visszafejtést.

A **Betöltött modulok** ablakban is kattinthat a jobb gombbal egy kódtárra, majd kiválaszthatja a **Visszafejtett kód megnyitása** parancsot. Lásd: [Szerelvény olvasása a forráskódja nélkül](assemblies.md).

A **Belépés** parancs csak akkor lép be egy kódtár kódjába, ha **A „Csak a saját kód” funkció használata a lépésenkénti végrehajtáskor** beállítás ki van kapcsolva az **Eszközök > Beállítások > Hibakeresés** lapon. Alapértelmezés szerint be van kapcsolva, és ekkor a **Belépés** parancs a saját kódjában marad. Ha a beállítás ki van kapcsolva, a hibakereső a .NET kis segédmetódusaiban is megáll; a **Kilépés** paranccsal térhet vissza.

Egy nagy kódtár az első használatkor időbe telik: a .NET alapkódtára a számítógépemen 20–25 másodpercig, egy lassú virtuális gépen több mint két percig tartott. Az állapotsor mutatja az előrehaladást, a **Mégse** gomb pedig leállítja a műveletet. Ekkor a kód nem érhető el addig, amíg újra el nem indítja a hibakeresést.

Ha nem nyílik meg kód:

- Lehet, hogy a **Szimbólumok nélküli kód visszafejtése hibakereséskor** beállítás ki van kapcsolva az **Eszközök > Beállítások > Visszafejtő** lapon. Ilyenkor az állapotsor jelzi ezt.
- Egyes kódtárakban nincs hibakeresési címtárbejegyzés, ezért az OpenDevelop nem tud szimbólumokat készíteni hozzájuk. Ezt a **Kimenet** panel jelzi.

Ezt macOS-en és Linuxon próbáltam ki, a fejlesztők pedig Windowson, a .NET kódtáraival és a Newtonsoft.Jsonnal.

## C#- és C++-kód együttes hibakeresése {#native-code}

Windows x64 rendszeren egyetlen hibakeresési munkamenet lefedheti a C#-programot és az általa hívott C++-kódtárakat is.

1. Állítsa össze a C++-kódtárat hibakeresési információkkal, és tartsa meg a `.pdb` fájlját.
2. Nyissa meg a C#-projekt beállításait a **Projekt > Projektbeállítások** paranccsal. A **Hibakeresés** lapon jelölje be **A natív kód hibakeresése is (C++, Windows x64 rendszeren)** beállítást. Alapértelmezés szerint ki van kapcsolva.
3. Állítson be töréspontokat a `.cs` és a `.cpp` fájlokban, és nyomja le az F5 billentyűt.

A **Hívási verem** ablak ekkor egyetlen listában mutatja mindkét nyelv hívásait. A C++-függvények helyi változói és paraméterei a struktúrájukkal együtt jelennek meg, a **Belépés**, az **Átlépés** és a **Kilépés** parancs pedig a C#-ból a C++-ba és vissza is átlép.

A beállítás a projekt `EnableUnmanagedDebugging` tulajdonsága. Ha csak egy indítási profilban szeretné bekapcsolni, írja ezt a `Properties/launchSettings.json` fájlba:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Amire nem képes:

- Csak Windows x64 rendszeren működik. Más rendszereken csak a C#-kódban végezhető hibakeresés.
- Az F5 billentyűvel indított programokhoz való, a **Csatlakozás folyamathoz** parancshoz nem.
- A C++-változók értékét megnézheti, de nem módosíthatja. A figyelőkifejezés csak változókat, tagokat és elemeket nevezhet meg, például `a.b->c[1]`.
- A C++-kódban lévő töréspontnak nem lehet feltétele.
- A Hot Reload ki van kapcsolva. Ezt a **Hibakeresés** kimenet jelzi.
- A program befejeződik, amikor leállítja a hibakeresést. Nem lehet leválasztani róla a hibakeresőt.
- A szimbólumok nélküli C++-kódnak nincs olyan forráskódja, amelyben meg lehetne állni.

A `/clr` kapcsolóval készült C++/CLI-kódtárakhoz nincs szükség a beállításra: a felügyelt kódjuk hibakeresése ugyanúgy működik, mint a C#-é.

A fejlesztők Windows x64 rendszeren próbálták ki ezt az IDE-ben, a 6.0.0 egyik tesztverziójával és a hozzá tartozó hibakeresővel. Én nem próbáltam ki.

Ha a C++-kódtárat is az OpenDevelopban szeretné megnyitni és összeállítani, lásd: [C++-projektek](cpp-projects.md).

## A kód módosítása futás közben {#change-code-while-it-runs}

A **Hibakeresés > Hot Reload indítása** parancs a Hot Reload funkcióval indítja el a programot, ha a projekt típusa támogatja. Szerkessze a kódot, majd válassza a **Hibakeresés > Hot Reload-módosítások alkalmazása** parancsot. Az **Eszközök > Beállítások > Hibakeresés > Általános** lapon beállíthatja, hogy a módosítások minden mentéskor érvénybe lépjenek. A Hot Reload ki van kapcsolva, amíg [C++-kódban is hibakeresést végez](#native-code).

A C# Hot Reload a **Hibakeresés > Csatlakozás folyamathoz** parancs után is működik, ha a program a `DOTNET_MODIFIABLE_ASSEMBLIES=debug` környezeti változóval indult, és megegyezik a projekt kimeneti mappájában lévő builddel. macOS-en próbáltam ki egy konzolalkalmazással: egy nem mentett módosítás is érvénybe lépett. Linuxon még nem futott. Ha a program nem tud módosításokat fogadni, például mert hiányzik a változó, a **Hibakeresés** kimenetben megjelenik egy „No Hot Reload:” kezdetű sor, amely megadja az okot. A tárolókról lásd: [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## További ablakok és parancsok {#more-debugger-windows}

Ezt a részt a 6.0.0 egyik tesztverzióján próbáltam ki Apple-chipes macOS-en, egy kis konzolalkalmazással, az IDE automatizálásán keresztül. Amit nem próbáltam ki, azt jelzem. A projektnek ezekhez a funkciókhoz készült saját tesztjei Windowson és macOS-en futnak. Linuxon csak az alapvető hibakeresést ellenőrzik.

**További ablakok.** Az **Automatikus**, a **Párhuzamos vermek**, a **Memória**, a **Regiszterek** és a **Visszafejtett gépi kód** ablak új. A **Gyorsfigyelés** ablak (Shift+F9) kiértékel egy kifejezést, és a lépésenkénti végrehajtás közben is követi. A **Szálak** ablakban befagyaszthat szálakat, válthat közöttük, és megjelölheti azokat, amelyeket később újra meg szeretne találni; a megjelölést nem próbáltam ki.

- A **Feladatok** ablak a program befejezetlen feladatait sorolja fel: az `await` utasításnál várakozó `async` metódusokat és a szálakon futó feladatokat. A **Párhuzamos vermek** ablak tetején lévő lista a szálak és a feladatok között vált.
- A **Párhuzamos figyelés** ablak az Ön kifejezéseinek értékét mutatja az aktuális metódus minden hívásában, az összes szálon.
- A **Veremkövetés-kezelő** ablakba beilleszthet egy veremkivonatot, például egy naplóból. Kattintson duplán egy sorra, hogy a megnyitott megoldásban a kódjához ugorjon. A más számítógépről származó elérési utat a fájl neve alapján egyezteti.
- Az **Élő vizuális fa** és az **Élő tulajdonságkezelő** ablak egy futó WPF-program elemeit és azok tulajdonságait mutatja. A programot a Hot Reload funkcióval indítsa el. Az **Elem kijelölése** paranccsal rákattinthat egy elemre a programban, hogy megtalálja a fában, és ott módosíthat egy helyi értéket. Amíg a program szünetel, az ablakok nem mutatnak újat. Ezt a kettőt nem próbáltam ki.

  A 6.0.1-es verziótól, ha a futó program címsorában a Hot Reload jelvényre mutat, két gomb jelenik meg hozzájuk. Az **Élő vizuális fa** az adott ablakkal együtt előtérbe hozza az IDE-t, az **Elem kijelölése** pedig elindítja vagy befejezi egy elem kiválasztását.

A **Regiszterek** ablak a vektorregisztereket és a lebegőpontos vezérlőregisztereket is tartalmazza: ARM64-en a `V0`–`V31`, x64-en az `XMM0`–`XMM15` regisztereket. A 32 bites x86-programoknál nincsenek ilyenek. Csak akkor láthatók, ha a hívási verem legfelső kerete van kijelölve. A vektorregiszterek elemleírása double, float és egész értékként is megjeleníti a tartalmat. A `V0`–`V31` regisztereket Apple-chipes macOS-en láttam; az x64-et nem próbáltam ki.

**Konzolos programok a terminálban.** A hibakereséssel futtatott konzolos program a **Terminál** panelen fut, ahol beírhatja a bemenetét. A panel a hibakeresés közben és a program befejeződése után is elöl marad. Ha a kimenetet inkább a **Hibakeresés** kimenetben szeretné látni, kapcsolja ki a **Konzolos programok futtatása a Terminál ablakban, amely fogadja a bemenetüket** beállítást az **Eszközök > Beállítások > Hibakeresés** lapon. Ha a program nem indítható el, helyette a **Hibakeresés** kimenet kerül előtérbe, az okkal együtt. Olyan programot, amely nem indítható el, nem próbáltam ki.

macOS és Linux rendszeren a hibakereső nélkül indított (Ctrl+F5, macOS-en Alt+F5) konzolos program is a **Terminál** panelen fut, ugyanennek a beállításnak megfelelően. Windows rendszeren megtartja a saját konzolablakát. Az ilyen programnál a **Folyamat leállítása** (Shift+F5) nem érhető el: nyomja meg a Ctrl+C billentyűt a lapján, vagy zárja be a lapot.

**Érték módosítása.** A **Helyi változók** ablakban új értéket adhat egy helyi változónak. Egy kibontott érték tagjait és tömbelemeit is módosíthatja ott. A **Figyelő** és a **Gyorsfigyelés** ablakban, valamint az elemleírásban végzett módosítást nem próbáltam ki.

**Érték keresése.** A **Helyi változók**, az **Automatikus** és a **Figyelő** ablakban keresősáv található, amely nevet, értéket vagy típust keres, a kibontott értékeken belül is. Alapesetben rejtve van: nyomja le a Ctrl+F (macOS-en Cmd+F) billentyűkombinációt a panelen, vagy kattintson a jobb gombbal a sorok mellé, és válassza a **Keresés** parancsot. Az Escape billentyű bezárja, és újra megjelenít minden értéket. Az érték helyi menüjében lévő **Értékek megjelenítése hexadecimálisan** parancs az összes szám megjelenítését megváltoztatja.

**Gyűjtemények.** A listák és a tömbök megjelenítője minden elemhez egy sort, az elemek minden tagjához pedig egy oszlopot jelenít meg. A sorokat szűrheti, rendezheti, és CSV-fájlba exportálhatja. Ezt nem próbáltam ki.

**Többet tudó töréspontok.** Kattintson a jobb gombbal egy töréspontra, ha azt szeretné, hogy **Ideiglenes** legyen, vagyis a program megállítása után törlődjön, ha a **Szűrő** paranccsal egy szálra vagy folyamatra szeretné korlátozni, vagy ha a **Várakozás erre** paranccsal egy másik törésponthoz szeretné kötni. A **Címkék** paranccsal címkéket adhat a töréspontoknak, hogy a **Töréspontok** ablakban csoportosítsa őket. A csoport jelölőnégyzete az összes töréspontját be- vagy kikapcsolja. A **Töréspontok exportálása** és a **Töréspontok importálása** parancs fájlba menti, illetve onnan visszaolvassa őket. A **Szűrő** és a **Várakozás erre** parancsot nem próbáltam ki.

**Mozgás a programban.** A **Futtatás kényszerítése a kurzorig** parancs a kurzor soráig futtatja a programot, és figyelmen kívül hagyja a közben elért töréspontokat. A **Következő utasítás megjelenítése** parancs visszavisz a következőként futó utasításhoz, miután más kódot nézett meg. A **Hibakeresés** eszköztár felsorolja a szálakat és a veremkereteket, amíg a program szünetel. A három közül csak az elsőt próbáltam ki.

**Második példány.** A projekt helyi menüjében a **Hibakeresés > Új példány indítása** parancs újra elindítja a projektet azok mellett a programok mellett, amelyekben már hibakeresést végez.

**Forrásgenerátorok.** A `DebugRoslynComponent` indítási profillal rendelkező generátor- vagy elemzőprojekt az F5 billentyűvel indul, és a benne lévő töréspontok működnek. Ezt nem próbáltam ki.

**Töréspontok és lépésenkénti végrehajtás.** A függvény-töréspont a neve alapján áll meg egy metódusban: **Hibakeresés > Új függvény-töréspont**. A pillanatképpont a program megállítása nélkül rögzíti a változókat a **Pillanatképek** ablakban. A **Hibakeresés > Belépés adott hívásba** parancs felsorolja a sorban lévő hívásokat, és kiválaszthatja, melyikbe lépjen be. A **Run to Click** funkció egy nyilat jelenít meg a sor mellett, amíg a program szünetel, és a nyílra kattintva a program odáig fut. Azt a beállítást, amely a lépésenkénti végrehajtás közben felfüggesztve tartja a többi szálat, nem próbáltam ki.

**A szerkesztőben.** Amíg a program szünetel, a változók értéke kis színes buborékokban jelenik meg az őket használó sorok után: kékesszürke az érték, narancssárga az, amely a legutóbbi megállás óta megváltozott, és világoszöld egy lépés időtartama. A szerkesztő szélességébe nem férő érték rövidítve jelenik meg, vagy kimarad, ezért egy szélesebb szerkesztő többet mutat. Az értékek kikapcsolásához törölje a jelölést a **Változók értékének megjelenítése a sorok végén hibakereséskor** jelölőnégyzetből az **Eszközök > Beállítások > Hibakeresés** lapon.

A PerfTip-buborékok megmutatják, mennyi ideig tartott egy lépés, az adatbuborékok pedig rögzíthetők a sorukhoz. A JSON-karakterláncokhoz van olyan megjelenítő, amely faszerkezetben mutatja őket. A HTML- és a képmegjelenítőt nem próbáltam ki.

**Kivételek.** Ha egy kivétel megállítja a programot, a sor alatt egy kártya mutatja a típusát és az üzenetét, párbeszédpanel helyett.

**Kódtárak.** A hibakereső a kódtár eredeti szimbólumait az Ön szimbólummappáiban, valamint – ha bekapcsolja – szimbólumkiszolgálókon keresi. Az eredeti forráskódot jeleníti meg, mielőtt [visszafejtéshez](#decompiled-code) folyamodna. Ezt a Newtonsoft.Json kódtárral próbáltam ki. A PDB-fájlba beágyazott forráskódot is megjeleníti; ezt nem próbáltam ki.

**Memóriaképek.** A **Hibakeresés > Memóriakép hibakeresése** parancs megnyit egy memóriaképfájlt, így megtekintheti a szálait, a vermeit és a változóit. A memóriaképnek ugyanolyan operációs rendszerről és architektúráról kell származnia, mint az IDE-nek. Megnyitottam egy olyan memóriaképet, amelyet a .NET-futtatókörnyezet írt egy program összeomlásakor (`DOTNET_DbgEnableMiniDump=1`), és egy olyat, amelyet egy töréspontnál mentettem a **Hibakeresés > Memóriakép mentése másként** paranccsal.

**Csak a saját kód.** Az **Eszközök > Beállítások > Hibakeresés** lapon lévő beállítás kezdetben be van kapcsolva. Ha kikapcsolja, a **Belépés** parancs [a kódtárakba](#decompiled-code) is belép.

## Ha a program nem áll meg egy töréspontnál {#if-a-breakpoint-is-not-hit}

- Állítsa össze a Debug konfigurációt. A Release kód optimalizált, ezért előfordulhat, hogy egy sor már nem létezik önállóan.
- Állítsa össze újra, ha a kód a legutóbbi összeállítás óta megváltozott.
