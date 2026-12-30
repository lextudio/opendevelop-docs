# A Kezdőlap és a Súgó menü

A **Kezdőlap** akkor nyílik meg, ha az OpenDevelop megnyitandó megoldás vagy fájl nélkül indul. Felsorolja a korábban megnyitott megoldásokat. A **Súgó** menü tartalmazza a projekt weblapjaira mutató hivatkozásokat, a frissítések keresését és a Névjegy ablakot.

Ezeket a részeket a 6.0.0 tesztverzióival próbáltuk ki Windowson és Apple-chipes macOS-en.

## A Kezdőlap {#the-start-page}

![A Kezdőlap négy legutóbbi megoldással](../../manual/images/start-page.png)

A lap a dokumentumterület egyik fülén jelenik meg, és a következő részekből áll:

- Egy szalagcím az emblémával, a termék nevével, a **The .NET Workbench** felirattal és a jobb oldalon a verzióval.
- A **Projekt kiválasztása** mező. A legutóbbi megoldásait sorolja fel. Minden bejegyzés mutatja a nevet, az utolsó módosítás dátumát és az elérési utat. A lemezen már nem létező megoldások kimaradnak.
- A lista alatt a **Megoldás megnyitása**, az **Új megoldás** és a **GitHub-tárház megnyitása...** gomb. Ha bejelentkezett a [GitHubra](../../manual/github.md), a neve mellettük látható.
- A **Tanulás** szakasz. Az első olyan [útmutatókat](walkthroughs.md) mutatja, amelyeket még nem fejezett be, annyit, amennyi az ablakban elfér. Válasszon egyet, ha a lépéseit az **Útmutatók** panelen szeretné megnyitni, vagy válassza a **Minden útmutató** hivatkozást a teljes listához. Az **Elrejtés** gomb eltávolítja a szakaszt. Ha vissza szeretné hozni, válassza a **Súgó > Útmutatók** parancsot, és jelölje be a panel alján a **Megjelenítés a kezdőlapon** jelölőnégyzetet.
- Alul a szerzői jogi megjegyzés és az a közlés, hogy az OpenDevelop az MIT-licenc alatt érhető el.

### A lap újbóli megnyitása {#open-the-page-again}

Válassza a **Nézet > Kezdőlap megjelenítése** parancsot. A lap indításkor csak akkor nyílik meg, ha semmi más nincs betöltve. A program kódja szerint a parancssorban megadott megoldás vagy fájl betöltöttnek számít, és ilyenkor nincs Kezdőlap; ezt nem próbáltam ki. Nem találtam olyan beállítást, amely kikapcsolja a lapot.

### Legutóbbi megoldás megnyitása {#open-a-recent-solution}

Kattintson a megoldás nevére, vagy jelölje ki a bejegyzését, és nyomja le az Enter billentyűt. A megoldás megnyílik, és a Kezdőlap magától bezárul. Ha még nem jelölte megbízhatónak a mappát, az OpenDevelop először megkérdezi, [megbízik-e a szerzőiben](../../manual/workspace-trust.md).

A jobb gombbal egy bejegyzésre kattintva két parancsot tartalmazó menü nyílik meg:

- A **Tartalmazó mappa megnyitása az Intézőben** parancs a rendszer fájlkezelőjében mutatja meg a megoldás mappáját.
- Az **Eltávolítás a legutóbbi projektek listájából** parancs kiveszi a bejegyzést a listából. A megoldás fájljai megmaradnak.

### Nincs kipróbálva {#not-tried}

A **Tartalmazó mappa megnyitása az Intézőben** parancs, a lap a GitHubra való bejelentkezés után, valamint a lap Linuxon.

## A Súgó menü {#the-help-menu}

A menü a következő elemeket tartalmazza:

| Elem | Mit tesz |
|---|---|
| Környezetfüggő súgó (F1) | A teszt során, amikor semmi sem volt megnyitva, halványan jelent meg. Más esetben nincs kipróbálva. |
| Súgótémakörök (Alt+F1) | A menüdefiníció szerint megnyitja a `https://github.com/lextudio/OpenDevelop/blob/master/README.md` címet a böngészőben. Nem kattintottam rá. |
| Útmutatók | Megnyitja az összes [útmutatót](walkthroughs.md) tartalmazó panelt. |
| Web | Hivatkozások listája, lásd alább. |
| Frissítések keresése… | Újabb kiadást keres. Lásd: [Telepítés](installation.md#updates). |
| Névjegy… | Megnyitja a Névjegy ablakot. |

Az OpenDevelopnak nincs saját súgómegjelenítője: a **Súgótémakörök** menüelem egy weblapot nyit meg.

### A Web almenü {#the-web-submenu}

A hivatkozások: OpenDevelop a GitHubon, Dokumentáció, Letöltések, Probléma jelentése, Közreműködés, Harmadik felek közleményei és Az OpenDevelop támogatása, majd azok a projektek, amelyekre az OpenDevelop épül: AvalonEdit, AvalonDock, ILSpy, LibreWPF és SharpDbg. Az elemek és a webcímeik a menüdefinícióból származnak. Nem nyitottam meg őket.

### A Névjegy ablak {#the-about-window}

A **Súgó > Névjegy…** parancs megnyitja **Az OpenDevelopról** ablakot. A **Névjegy** lapja leírja, mi az OpenDevelop, és felsorolja a verziót, a .NET verzióját, az operációs rendszert, a kulturális beállítást, azt, hogy a folyamat 32 vagy 64 bites-e, valamint a felhasznált memóriát. A **Verzióinformációk** lapot nem nyitottam meg. A lapok alatt a verzió és a szerzői jogi megjegyzés látható. Ha problémát jelent, idézze ennek az ablaknak a tartalmát; lásd: [Hibaelhárítás](troubleshooting.md).
