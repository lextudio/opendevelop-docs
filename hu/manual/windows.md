# Ablakok, panelek és elrendezések

Az IDE ablaka a szerkesztő körüli **panelekből** áll. A Projektek panel, a Tulajdonságok panel és a Kimenet panel is panel. Az **elrendezés** ezek elhelyezése.

A lap egyes részei az OpenDevelop forráskódjának olvasásából származnak, és az IDE-ben nem próbáltuk ki őket. Ezeknél ezt jelezzük.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Ismerkedés az OpenDeveloppal](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Panel megjelenítése és elrejtése {#show-and-hide-a-pad}

A **Nézet** menü sorolja fel a paneleket: Eszközök, Vázlat, Hibák, Feladatlista, Kimenet, Tulajdonságok (F4), Projektek, Csomagkezelő konzol és WPF-tervező miniatűrnézete. Az alatta lévő **Eszközök** elem többet tartalmaz: Keresési eredmények, Könyvjelzők, Definíciónézet, Egységtesztek és XPath-lekérdezés. A **Hibakeresés** elem a hibakereséshez tartozó paneleket tartalmazza: Töréspontok, Hívási verem, Konzol, Betöltött modulok, Helyi változók, Szálak és Figyelő. A **Terminál**, a [C# Interactive és az F# Interactive](interactive.md) is a Nézet menüben van.

A nem megnyitott panel nem látható az ablakban. A megjelenítéséhez válassza az elemét a Nézet menüben. A panel címsorában lévő bezárás gomb újra elrejti. Az elrejtett panel ugyanazon az oldalon nyílik meg újra, például a Terminál alul. Friss ablakban a Vázlat panel a bal oldalon rejtve van, a Keresési eredmények, Könyvjelzők és Definíciónézet panel pedig alul.

A forráskód szerint a panel címsorában három gomb van:

- A nyíl menüt nyit a Float, Detach to window, Dock, Auto hide és Hide parancsokkal. A pontos neveket a képernyőn ellenőrizze.
- A rajzszög be- és kikapcsolja az automatikus elrejtést. Az automatikusan elrejtőző panel az ablak szélére csukódik össze.
- A kereszt bezárja a panelt.

Húzzon egy panelt az ablak másik oldalára, vagy hagyja lebegni. A dokkoló kódtár ezt támogatja, és az OpenDevelopban semmi sem kapcsolja ki; nem próbáltuk ki. Nincs olyan parancs, amely egyetlen panelt állítana vissza.

macOS-en és Linuxon a paneleket és dokumentumokat lebegő ablakba is kihúzhatja, az ablakot az egyetlen fülénél fogva mozgathatja, majd újra dokkolhatja, akár egy másik lebegő ablakba is. Linuxon Waylanddel a programok nem választhatják meg, hol legyenek az ablakaik. Ezért a lebegő panel a rendszer által választott helyen nyílik meg újra; a mérete, a dokkolása és az automatikus elrejtése megmarad.

Amikor bezárja egy csoport vagy ablak utolsó lapját, a korábban használt dokumentum lesz aktív, így az **Ablak** menü parancsai elérhetők maradnak.

## Elrendezések {#layouts}

Az elrendezés a panelek névvel elmentett elhelyezése. Az elrendezések az OpenDevelop 6.0 **Ablak** menüjében vannak:

| Menüelem | Mit tesz |
|---|---|
| **Ablakelrendezés mentése** | A jelenlegi elrendezést egy beírt néven menti. |
| **Ablakelrendezés alkalmazása** | Almenü. Felsorolja az **Alapértelmezett elrendezés**, a **Visszafejtő-elrendezés** és a **Csak dokumentumok** elemet, majd a mentett elrendezéseit. |
| **Ablakelrendezések kezelése** | Ablakot nyit a mentett elrendezéseihez. |
| **Ablakelrendezés visszaállítása** | Visszatér a szabványos elrendezéshez. |

A 6.0.1-es verziótól, ha a **Csak dokumentumok** vagy egy mentett elrendezés után vissza szeretné kapni a saját elrendezését, válassza ki újra a bepipált elrendezést. A közben a paneleken végzett módosítások elvesznek.

A régebbi eszköztári lista, amely az **Alapértelmezett elrendezés** feliratot mutatta, valamint az **&lt;Edit&gt;** bejegyzés az **Edit layouts** ablakával ebben a verzióban nincs meg.

Ezeket a lépéseket a 6.0.0 egyik tesztverziójával, macOS-en, az IDE automatizálásán keresztül próbáltuk ki, amely az ablakok nélkül végzi el a menüelemek feladatát. A **Ablakelrendezés mentése**, az **Ablakelrendezések kezelése** parancsot és az **Ablakelrendezés alkalmazása** almenüt nem nyitottam meg egérrel; az almenü nevei az automatizálás menülistájából származnak:

- A Projektek, Tulajdonságok és Feladatlista panellel megnyitva az elrendezést `Mine` néven mentettem. Ezután minden panelt elrejtettem. Az ablak csak az eszköztárakat és a szerkesztőterületet mutatta. A `Mine` alkalmazása visszahozta a három panelt a helyére.
- A **Csak dokumentumok** ugyanígy minden panelt elrejtett.
- Egy elrendezés átnevezése és törlése működött, és a mentett lista követte. Nem létező név alkalmazása hibát jelzett, és semmit sem változtatott.
- Az **Ablakelrendezés visszaállítása** a Projektek, Egységtesztek és Eszközök fület visszatette balra, a Tulajdonságok panelt jobbra, a Feladatlistát pedig alul tartotta, mint az Alapértelmezett elrendezésben. A megnyitott Feladatlista panel nyitva maradt.

Még ugyanebből a verzióból:

- Az általam mentett elrendezés az IDE bezárása és ugyanazzal a beállításmappával való újraindítása után is szerepelt a listában, és az alkalmazása sikert jelzett.
- A **Visszafejtő-elrendezésre** váltva a Projektek, Eszközkészlet és Egységtesztek fül balra került, a Keresés panel a szerkesztő fölé, a Tulajdonságok és Csevegés fül jobbra, az Elemzés, Hibalista, Kimenet és Feladatlista panel pedig alulra.
- Egy kis konzolprogramban töréspontig végeztem hibakeresést. A munkamenet alatt az aktív elrendezés neve Debug volt, a leállítás után pedig ismét Default.

Amit nem próbáltam ki: az **Ablakelrendezés mentése** és az **Ablakelrendezések kezelése** megnyitását egérrel. Amikor az IDE automatizálásából futtattam ezeket a parancsokat, nem jelent meg ablak, ezért nem láttam, hogyan néznek ki. Maguk a menük felugró ablakok, amelyekre a teszteszközöm nem tud kattintani.

## Teljes képernyő {#full-screen}

A **Nézet > Teljes képernyő** parancs hatására az ablak keret nélkül kitölti az egész elsődleges képernyőt. A kilépéshez válassza újra. Nincs billentyűparancsa. Ez a forráskódból származik; azt, hogy macOS-en hogyan néz ki, nem ellenőriztük.

## Hol tárolódnak az elrendezések {#where-layouts-are-stored}

A mentett elrendezések a beállításmappa `layouts/saved` mappájában lévő fájlok. Egy fájl, az `Index.xml` sorolja fel őket, és minden elrendezés egy generált nevű fájl, például `27bb7569974c484eadfeae97ace0019a.xml`. A beépített elrendezés a `layouts/Default.xml`.

| Rendszer | Beállításmappa |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

A fájlokat csak egy macOS-en végzett tesztfuttatás beállításmappájában néztem meg; a windowsos és linuxos mappák a forráskódból származnak. A `-configdir:<folder>` indítási kapcsoló az egész beállításmappát áthelyezi.
