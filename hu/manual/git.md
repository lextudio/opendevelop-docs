# Git

Az OpenDevelop megmutatja a fájljai Git-állapotát. Két nézete is van a tárházakhoz:

- A **[Git-módosítások](#stage-and-commit)** előkészíti és commitolja a módosításait.
- A **[Git Workbench](#git-workbench)** az összes commit gráfját mutatja, és kezeli az ágakat, címkéket és stash-bejegyzéseket.

A számítógépe `git` programját használják, az Ön beállításaival, bejelentkezésével és hookjaival. Ha az OpenDevelop nem találja, [adja meg az elérési útját](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Verziók kezelése Gittel](walkthroughs/use-git.md), [Ágak egyesítése a Gitben](walkthroughs/git-branches.md), [Munka a GitHubbal](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Mit mutat a Projektek panel {#what-the-projects-pad-shows}

Ha egy megoldás mappája Git-tárház, a módosított fájl ikonján kis jel látható a **Projektek** panelen.

![Megjelölt módosított fájl a Projektek panelen](../../manual/images/git.png)

## Módosított sorok a szerkesztőben {#changed-lines-in-the-editor}

A Git által követett fájlban a kód bal oldalán, a margón lévő sáv jelöli azokat a sorokat, amelyek eltérnek a legutóbbi committól:

| Szín | Jelentés |
|---|---|
| Zöld | Ön által hozzáadott sorok |
| Kék | Ön által módosított sorok, valamint az eltávolított sorok fölötti sor |
| Sárga | A fájl legutóbbi mentése óta módosított sorok |

A módosított sor melletti hozzáadott sor kékkel van jelölve, a módosítás részeként. A sávok olyan fájlnál is megjelennek, amely nincs a megnyitott megoldásban.

A sávra mutatva egy előugró ablakban a sorok commitolt változatának kellene megjelennie; ezt nem próbáltuk ki.

## Parancsok {#commands}

Kattintson a jobb gombbal egy megoldásra, projektre, mappára vagy fájlra a **Projektek** panelen. Ezek a parancsok a menü végén vannak:

| Teendő | Parancs | Mi nyílik meg |
|---|---|---|
| Módosítások commitolása | **Git Commit** | **Git-módosítások** |
| A változások megtekintése | **Git Diff** | Fájlnál az [összehasonlítás](#compare-a-file), mappánál a **Git-módosítások** |
| Az előzmények olvasása | **Git Show Log** | A napló a **Kimenet** panelen |
| A tárház gráfjának megtekintése | **Megjelenítés itt: Git Workbench** | **Git Workbench** |

## Előkészítés és commit {#stage-and-commit}

Nyissa meg a **Nézet > Git-módosítások** panelt. A panel jobb oldalon van.

A 6.0.1-es verziótól, ha a megoldás vagy a megnyitott mappa nincs Git-tárolóban, válassza a panelen a **Git-tároló létrehozása** lehetőséget. Ez létrehozza a tárolót abban a mappában, hozzáad egy .NET-hez való `.gitignore` fájlt, ha még nincs, és semmit sem véglegesít. Az első ág neve a Git `init.defaultBranch` beállítása szerinti. A munkaterületnek [megbízhatónak](first-project.md#open-a-project-you-already-have) kell lennie.

1. Mutasson egy fájlra a **Nincs előkészítve** listában, és válassza az **Előkészítés** parancsot, vagy a lista fölötti **Összes előkészítése** parancsot.
2. Írja meg a commitüzenetet.
3. Válassza a **Commit** gombot, vagy nyomja le a Ctrl+Enter billentyűkombinációt az üzenetben.

A legutóbbi commit javításához előbb jelölje be a **Javítás** lehetőséget. Ha az üzenet üres, az OpenDevelop kitölti a legutóbbi commit üzenetével.

A **Módosítások elvetése** eldobja a nem előkészített változásokat. Az OpenDevelop kétszer rákérdez. Az új fájlok törlődnek. Ez nem vonható vissza.

A fenti gombok lekérik (fetch), pullolják, pusholják és stasholják a változásokat. A **Pull** vagy a **Push** melletti szám megmutatja, hány commit vár.

A 6.0.1-es verziótól a panel egy véglegesítés után megjeleníti annak kivonatát és tárgyát. Távoli tároló nélküli tárolóban a **Fetch**, a **Pull** és a **Push** szürke.

Egy fájl azonnal megjelenik a listában, amint az OpenDevelopban menti, létrehozza, törli vagy átnevezi.

## Fájl összehasonlítása {#compare-a-file}

Kattintson duplán egy fájlra a **Git-módosítások** panelen vagy egy commit részleteiben. Egy fül egymás mellett mutatja a teljes fájlt a módosítás előtt és után. Az Alt+Le és az Alt+Fel a következő és az előző módosításra ugrik.

![Git-módosítások a jobb oldalon és a Program.cs összehasonlítása](../../manual/images/git-changes.png)

A nem commitolt módosításoknál nem kell a teljes fájlt venni:

- **Egyetlen módosítás:** a két oldal közötti gombokkal készítheti elő, vonhatja vissza az előkészítést, vagy vetheti el.
- **Néhány sor:** jelölje ki őket, kattintson a jobb gombbal, és válassza a **Kijelölt sorok előkészítése**, a **Kijelölt sorok előkészítésének visszavonása** vagy a **Kijelölt sorok elvetése** parancsot.

Az a fájl, amely nem UTF-8 szöveg, csak egészben készíthető elő.

## Git Workbench {#git-workbench}

Nyissa meg a **Nézet > Git Workbench** parancsot. Egy fül a legújabb 300 commitot mutatja az ágaikkal, címkéikkel és a stash-bejegyzésekkel. A **Több betöltése** a régebbieket hozza be.

![Egy kis tárház gráfja a Git Workbenchben](../../manual/images/git-workbench.png)

| Teendő | Hogyan |
|---|---|
| Commit és fájljai megtekintése | Jelölje ki |
| Két commit összehasonlítása | Jelölje ki mindkettőt |
| Commit keresése | Írjon be üzenetet, szerzőt, ágat, címkét vagy kivonatot a **Commitok keresése** mezőbe, és nyomja le az Enter billentyűt. Csak a betöltött commitok között keres |
| Egyetlen ág megjelenítése vagy a távoliak elrejtése | Használja az eszköztár ágainak listáját és a **Távoli ágak megjelenítése** beállítást |
| Ág vagy címke létrehozása, cherry-pick, revert, checkout vagy reset | Kattintson a jobb gombbal egy commitra |
| Ág checkoutja, merge-elése, rebase-e, pusholása, átnevezése vagy törlése | Kattintson a jobb gombbal a nevére a gráfban. A dupla kattintás checkoutolja |
| Stash-bejegyzés alkalmazása vagy eldobása | Kattintson rá a jobb gombbal |

Mielőtt egy parancs munkát veszítene, commitokat írna át vagy egy távoli tárházat módosítana, az OpenDevelop rákérdez.

Ha egy megnyitott fájlban mentetlen szöveg van, a checkout és a hard reset előbb rákérdez. A **Mégse** megtartja a szöveget.

Ha a tárházban almodulok vannak, válassza ki az egyiket a tárházak listájából.

### Mely címkék vannak pusholva {#see-which-tags-are-pushed}

| A gráf ezt mutatja | A címke |
|---|---|
| `v1.0 \| origin` | Az `origin` távoli tárházon van |
| `v1.0 \| ↑` | Egyetlen távoli tárházon sincs |
| `v1.0 \| origin ≠` | Az `origin` tárházon másik commiton van |
| `v1.0` | Nem ismert. Válassza a **Frissítés** parancsot a távoli tárház lekérdezéséhez |

Amikor pushol egy ágat, az OpenDevelop felkínálja a távoli tárházon hiányzó címkéket, de nem jelöli ki őket: egy címke kiadást indíthat. Egyetlen címke pusholásához vagy törléséhez kattintson rá a jobb gombbal.

## Ütközések feloldása {#resolve-conflicts}

Ha egy merge, rebase, cherry-pick vagy revert ütközésnél megáll, a **Git-módosítások** megnyílik, és a **Folytatás** és a **Megszakítás** gombot mutatja.

1. Kattintson duplán egy ütköző fájlra. A két oldal fent, az eredmény alul látható.
2. Minden ütközésnél válassza az eredmény bal oldalán a **Bal**, a **Jobb** vagy a **Mindkettő** lehetőséget, vagy szerkessze az eredményt. Az Alt+Le a következő, az Alt+Fel az előző ütközésre ugrik.
3. Ha a **Conflicts left** (hátralévő ütközések) értéke 0, válassza a **Megjelölés feloldottként** parancsot. Ez menti a fájlt, előkészíti, és bezárja a fület.
4. Ha minden fájl fel van oldva, válassza a **Folytatás** gombot a **Git-módosítások** panelen. Merge után ez létrehozza a merge commitot.

![Három ütközés a Plant.cs fájlban, mindegyik mellett a Bal, Jobb és Mindkettő lehetőséggel](../../manual/images/git-merge.png)

Ha egy teljes fájl egyik oldalát szeretné átvenni, kattintson rá a jobb gombbal a **Git-módosítások** panelen, és válassza az **Egyik oldal használata** parancsot. Képeknél és az egyik oldal által törölt fájlnál is ez a mód.

A **Megszakítás** visszaáll a korábbi állapotra. A feloldott ütközések elvesznek.

## Beállítások {#options}

Az **Eszközök > Beállítások > Git AddIn** lapon:

| Beállítás | Alapértelmezés |
|---|---|
| **Új fájlok automatikus hozzáadása a Githez** | Be |
| **Törölt fájlok automatikus eltávolítása a Gitből** | Be |
| **A git elérési útja (üres: megkeresés)** | Üres |
| **Git Workbench: egyszerre betöltendő commitok száma** | 300 |
| **Git Workbench: tároló megnyitásakor a távoli tárolók címkéinek lekérdezése, hogy látszódjon, melyek vannak pusholva** | Be |

## Korlátok {#limits}

- Olyan mappában, amelyben nem [bízik meg](workspace-trust.md), megnézheti a tárházat, de nem módosíthatja: a `git` elindíthat a tárház által megnevezett programokat.
- Nincs interaktív rebase, és távoli tárházakat nem vehet fel és nem szerkeszthet.
- A [webes verzióban](web.md) is megvannak ezek a nézetek a GitHub tárházaihoz. Abban [nincsenek hookok, SSH és Git LFS](web.md#git).

A fejlesztők Windowson és macOS-en próbálták ki ezeket a nézeteket, az [ütközéseket feloldó](#resolve-conflicts) lapot csak Windowson. Én nem próbáltam ki őket.

## Egyéb Git-műveletek {#other-git-work}

Minden máshoz nyissa meg a **Terminál** panelt, és ott használja a `git` programot. A **Git Workbench** magától mutatja az eredményt. A terminál annak a projektnek a mappájában indul, amelyre jobb gombbal kattintva a **Megnyitás a Terminálban** parancsot választja.

GitHub-tárház klónozásáról lásd: [GitHub](github.md).
