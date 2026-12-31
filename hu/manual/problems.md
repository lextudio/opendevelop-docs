# Hibák és feladatok

Két panel sorolja fel a kód problémáit és nyitott teendőit: a **Hibalista** azt, amit a fordító talált, a **Feladatlista** pedig az olyan megjegyzéseket, mint a `TODO`. Magáról az összeállításról lásd: [Összeállítás](building.md).

Ezeket a lépéseket macOS-en, az OpenDevelop 5.9.8-ban próbáltuk ki [Az első OpenAvalon-program](../ui-framework/first-program.md) TipCalculator mintájával. Ahol a szöveg 6.0-t ír, ott a 6.0.0 egyik tesztverziójában újra kipróbáltam.

## Hibalista {#error-list}

![A Hibalista panel a három gombjával](../../manual/images/error-list-pad.png)

A panel tetején három gomb van. Mindegyik a bejegyzések számát mutatja: **Hibák**, **Figyelmeztetések** (Warnings) és **Üzenetek** (Messages). Az alattuk lévő táblázat oszlopai: `!` (a bejegyzés fajtája), **Sor**, **Leírás**, **Fájl** és **Elérési út**.

Két legördülő lista szűkíti a listát:

| Legördülő lista | Lehetőségek |
|---|---|
| **Hatókör** | Entire Solution, Open Documents, Current Project, Current Document |
| **Forrás** | Build + Live Analysis, Build Only, Live Analysis Only |

Az összeállítási bejegyzések a legutóbbi összeállításból származnak. Az élő elemzés bejegyzéseit a nyelvi szolgáltatás adja gépelés közben. A mindkettő által jelzett hiba egyszer szerepel. A 6.0-ban a szűrőt az IDE automatizálásán keresztül, egyetlen összeállítási hibával ellenőriztem, nem a legördülő listákból választva.

Egy hibás sort írtam a `Tip.cs` fájlba:

```csharp
int broken = "text";
```

A szerkesztő gépelés közben pirossal aláhúzza. Egy összeállítás után a 6.0-ban a panel „1 Errors, 0 Warnings, 0 Messages” feliratot és egyetlen sort mutatott: „Cannot implicitly convert type 'string' to 'int' (CS0029)” a sorával és oszlopával. Az 5.9.8-ban ugyanez a hiba kétszer szerepelt, mert a `dotnet build` a záró összegzésben minden diagnosztikát újra kiír, és az IDE mindkét sort beolvasta; a 6.0 egyszer sorolja fel. Az első próba egy macOS-en Windowst célzó projekttel történt; ott az összeállítás korán leállt egy NETSDK1100 figyelmeztetéssel, és a fordító eléréséhez hozzáadtam a projekthez az `<EnableWindowsTargeting>true</EnableWindowsTargeting>` elemet.

A panelt a **Nézet > Hibalista** paranccsal nyithatja meg. Egy bejegyzésre duplán kattintva a kódhoz ugrik, mint az [Összeállítás](building.md#errors-and-output) lapon. A 6.0-ban a fenti hibára való dupla kattintás megnyitotta a `Tip.cs` fájlt úgy, hogy a kurzor a 7. sor 18. oszlopában volt; az első kattintás csak kijelölte a sort. A Feladatlistában is működött, az alább látható módon.

## Feladatlista {#task-list}

![A Feladatlista panel egy TODO és egy HACK bejegyzéssel](../../manual/images/task-list.png)

A **Feladatlista** panel a címkével kezdődő megjegyzéseket gyűjti össze. Ezt a két sort írtam a `Tip.cs` fájlba:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

A panel mindkettőt felsorolta a sorukkal (7 és 8), a szöveggel és a fájllal. Az oszlopok: `!`, **Sor**, **Leírás**, **Fájl** és **Elérési út**. A `TODO` sorra való dupla kattintás a kurzort a szerkesztőben a 7. sor 5. oszlopába vitte.

### Címkék {#tags}

A panel tetején minden címkéhez egy gomb van: `TODO`, `HACK`, `FIXME`, `UNDONE` és `NOTE`. A lenyomott gomb az adott címke megjegyzéseit mutatja. A `TODO` kikapcsolásakor a lista csak a `HACK` bejegyzést tartotta meg. Az **Eszközök > Beállítások** ablakban a címkéknek saját **Feladatlista** lapjuk van; lásd: [Beállítások](options.md). Ez a lap az öt címkét a **Címkék listája** mezőben sorolja fel, egy **Név** mezővel és a **Hozzáadás**, **Módosítás** és **Eltávolítás** gombbal. Saját címke hozzáadásához írja be a mezőbe, és nyomja meg a **Hozzáadás** gombot. A 6.0-ban hozzáadtam a `MYTAG` címkét, és egy `// MYTAG: three` megjegyzés megjelent a panelen. Az IDE automatizálásán keresztül adtam hozzá, és nem indítottam újra az IDE-t annak ellenőrzésére, hogy megmarad-e.

### Mely megjegyzéseket találja meg {#which-comments-are-found}

A 6.0-ban ezeket a megjegyzéseket egy C#-fájlban, egy `.vb` végződésű fájlban, egy `.txt` végződésű fájlban és egy XAML-fájlban próbáltam ki. A panel az aktuális fájlra volt állítva:

| Megjegyzés | Felsorolja |
|---|---|
| `// TODO: text` és `//TODO no space` | Igen |
| `int a; // TODO: text` a kód után | Igen |
| `//   TODO: text` több szóközzel | Igen |
| `// TODO` szöveg nélkül | Igen, `TODO` szöveggel |
| `var u = "http://x"; // TODO: y` | Igen |
| `// todo: text` kisbetűvel | Nem |
| `/* TODO: text */` | Nem |
| `/// <summary>TODO: text</summary>` | Nem |
| `// not a TODO: text`, a címke középen | Nem |
| `"TODO: text"` egy karakterláncban | Nem |
| `<!-- TODO: text -->` XAML-ben | Nem |
| `' TODO: text` és `REM TODO: text` Visual Basicben | Igen |
| `' HACK: text` Visual Basicben | Igen |
| `// TODO: text` egy `.txt` fájlban | Igen |

Tehát a címkének a megjegyzés elején, nagybetűkkel kell állnia. Az 5.9.8-ban a Visual Basic-megjegyzéseket nem találta meg, és nem sorolta fel azt a sort, amelyben a megjegyzés előtt egy karakterláncban `//` volt; a 6.0-ban mindkettő működik. A címke előtti tabulátort nem próbáltuk ki újra.

### A lista nem követ minden módosítást {#the-list-does-not-follow-every-edit}

Amikor egy fájlba beírtam a `// TODO: live` sort, majd egy utolsó Entert, a bejegyzés azonnal megjelent. Amikor aztán visszavontam a gépelést, a bejegyzés a listában maradt, és a szövege hibás volt: `TODO: liveusing System.ComponentModel;` állt benne, amely a régi megjegyzést összeilleszti az utána következő sorral. Akkor tűnt el, amikor a fájlokat újra átvizsgálták, amit egy tesztparanccsal végeztem. Az 5.9.8-ban egy fájlt akkor vizsgált át újra, amikor megnyitotta, Entert nyomott benne, és néhány más esetben; nem ellenőriztem, hogy a 6.0-ban még mely esetek számítanak. A fájl mentését ezúttal nem próbáltuk ki. Ha egy bejegyzés elavult, nyissa meg újra a fájlt. Az 5.9.8-ban a fájlban lenyomott Enter is működött.

### Hatókör {#scope}

A gombok bal oldalán lévő mező megmondja, hol keres a panel. A **Megoldás** értéket mutatta. A panel a következő hatóköröket ismeri: megoldás, projekt, összes megnyitott fájl, aktuális fájl, névtér és aktuális osztály. Az aktuális fájlra állítva mindkét bejegyzés megmaradt, mert mindkét megjegyzés a megnyitott fájlban van. Tesztparanccsal állítottam be. A tesztemben a lista kattintással való megnyitása és egy elem kiválasztása nem változtatta meg a hatókört, ezért nem tudom megmondani, hogyan viselkedik egérrel.
