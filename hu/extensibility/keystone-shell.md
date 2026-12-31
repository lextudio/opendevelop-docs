# Keystone Shell: az OpenDevelop gazdájára épülő termékek {#keystone-shell-products-built-on-the-opendevelop-host}

A Keystone Shell egy kísérlet, amely az OpenDevelopot önálló termékekké szabja. Egy termék az OpenDevelop ablaka és kiegészítőbetöltője saját névvel és ikonnal, az IDE részei közül csak a szükségesekkel, és egy vagy több bővítménnyel. A Visual Studio is hasonló elgondolást követett az izolált héjával. A „Keystone Shell” kódnév, akárcsak maga a Keystone.

Ez a lap elmagyarázza, hogyan működik, és miért. Azt nem mondja el, hogyan kell terméket készíteni, mert ehhez még nincs SDK.

::: warning Állapot
A szabvány vázlat, és a 6.x verziók során kísérleti. Három termék létezik ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) és [OpenProbe](../tools/openprobe.md)), és csak helyben, Apple-chipes macOS-en állítottam össze és próbáltam ki őket. Semmi sem tölthető le, a Windowst és a Linuxot pedig nem próbáltuk ki.
:::

## Az alapgondolat {#the-idea}

Az OpenDevelop egyes képességei köréjük épített IDE nélkül is hasznosak: tárolók kezelése, lefordított kódtár olvasása, program teljesítményprofilozása. Ahelyett, hogy mindegyikhez egy második alkalmazást írnánk, a feladatot ugyanaz a bővítmény végzi, amelyet az IDE is betölt. A termék csak egy nevet, egy ikont és egy listát ad hozzá.

Ebből négy szabály következik:

- **Egy bővítmény, két otthon.** A termék nem tartalmaz funkciókódot. A funkciói olyan bővítményekben vannak, amelyek változatlanul betöltődnek az IDE-be is, és a bővítmény sosem kérdezi meg, melyik termékben fut. Azt kérdezi meg, hogy egy képesség rendelkezésre áll-e.
- **Csak Keystone.** A termékekben lévő bővítmények kizárólag a [Keystone API-t](concepts.md) használják. A régi kiegészítőrendszer a gazda belső részeit teszi közzé, és egy ráépített szabvány ezeket befagyasztaná.
- **Választható részek.** A termék azokat a gazdaablakokat jeleníti meg, amelyeket felsorol, és semmi mást. Amit egy későbbi gazda hozzáad, az a meglévő termékekben ki van kapcsolva, így a gazda frissítése sosem ad hozzájuk menüt.
- **Nincs megosztott állapot.** A terméknek saját beállításmappája, saját egypéldányos azonosítója, saját ideiglenes mappája és saját macOS-csomagazonosítója van. Sosem olvassa vagy írja az OpenDevelop beállításait, így a kettő egymás mellett futhat.

## Mi a termék {#what-a-product-is}

A termék egy mappa, amelyben az alkalmazás gyökerében egy `product.json` fájl található. A gazda minden más előtt beolvassa, még a nyitóképernyő előtt is. Enélkül a gazda az OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- Az `id` fordított DNS-név. A beállításmappa, az egypéldányos azonosító és a csomagazonosító ebből származik, ezért sosem változik.
- A `name`, a `version`, a `publisher` és az `icon` a címsorban, a macOS menüjében, az üzenetablakokban és a Névjegy ablakban jelenik meg. Nincs tartaléknév: név nélküli termék nem állítható össze.
- Az `extensions` pontosan a betöltődő bővítményeket sorolja fel. A mappában lévő minden mást figyelmen kívül hagy.
- A `workspace` a termék által megnyitható legnagyobb munkaterület: `none`, `folder` vagy `solution`. A gazda a `solution` értéket még nem fogadja el.
- Az `updates` nem kötelező. Enélkül a termék sosem keres frissítéseket, és sosem használja az OpenDevelop hírcsatornáját.

## Részek {#parts}

A rész a gazda saját ablakainak egy névvel ellátott darabja. A termék részeket nevez meg, sosem menüútvonalakat vagy osztályneveket, ezért a gazda szabadon átrendezheti a menüit és paneljeit. Az első verzió a következőket tartalmazza:

| Rész | Mit ad hozzá |
|---|---|
| (mindig) | Az ablakot, az állapotsort, valamint a Fájl > Kilépés, Nézet, Ablak és Súgó > Névjegy menüket |
| `options` | Eszközök > Beállítások |
| `themes` | A téma kiválasztását. Enélkül a termék a rendszert követi |
| `terminal` | A Terminál panelt |
| `output` | A Kimenet panelt |
| `editor` | Szöveges dokumentumokat, valamint a Szerkesztés, a Formázás és a Keresés menüt |
| `folders` | A Mappa megnyitása parancsot, a Mappanézetet és a Munkaterület-megbízhatóságot. Szükséges hozzá az `editor` |
| `decompiler` | Az ILSpy-kiegészítő szerelvényböngészőjét és visszafejtőjét, az ILSpy saját menüelemeivel. Szükséges hozzá az `editor` |

A szabvány a `properties`, `errors`, `projects` és `debugger` részeket is megnevezi, de a gazda még nem valósítja meg őket. Az a név, amelyet a gazda nem ismer, üzenettel leállítja az indulást.

Az elemek nélküli menü nem jelenik meg. Az a menü, amelyhez egy felsorolt bővítmény elemeket ad, megjelenik, akkor is, ha a gazda olyan menüje, amely egyébként nem lenne a termékben, például az Elemzés az OpenProbe esetében.

## Mit tölt be a gazda {#what-the-host-loads}

A gazda csak a felsorolt részek és a felsorolt bővítmények mögött álló kiegészítőket tölti be. A magához a gazdához tartozó három kiegészítőt a részek szerint szűri. Hogy egy bővítmény mit ad hozzá, az a saját dolga.

Egy bővítmény függhet olyan kiegészítőtől, amely a termékből kihagyott részhez tartozik. A Profiler például a **Profile Selected Tests** parancsa miatt függ az egységtesztelő kiegészítőtől. A gazda ilyenkor e kiegészítő nélkül tölti be a bővítményt, és kihagyja a rá vonatkozó hivatkozásokat. Ezt mellőzött függőségnek hívják. A hiányzó részt igénylő parancsokat el kell rejteni.

## Egy rész kérése {#asking-for-a-part}

Ha egy bővítmény hiányzó részt használ, `ExtensibilityUnavailableException` kivételt kap, amely megnevezi a részt. Sosem történik csendben semmi. Ha el szeretne rejteni egy parancsot olyan termékben, amelyből hiányzik egy rész, használja az aktiválási megszorítást:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Ez a `Shell.AbsentParts` környezeti értéket olvassa, amely felsorolja a termékből kihagyott részeket. Az IDE-ben minden rész megvan, így a parancs a korábbiak szerint jelenik meg. A `ShellPart` az OpenDevelop saját API-ja, a Visual Studio bővíthetőségi modelljében nincs megfelelője, ezért kísérleti, és az `ODEXT003` diagnosztika tartozik hozzá.

## Miért nagyok {#why-they-are-big}

Egy eddig összeállított termék kicsomagolva 180–200 MB, csomagolva pedig nagyjából 50 MB. Ebből körülbelül 24 MB a termékkel szállított .NET-futtatókörnyezet. Maga az OpenDevelop 922 MB.

| Alkalmazás | Részek | Kicsomagolva | Csomagolva |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` és a Profiler | 180 MB | 48 MB |

Ezek Apple-chipes macOS-re készült összeállítások a gazda Debug-összeállításából. A megtakarítás nagy része abból adódik, ami sosem töltődik be: a .NET csak akkor tölt be egy szerelvényt, amikor egy azt használó metódust lefordít, ezért egy projektek nélküli gazdának nincs szüksége Roslynra, MSBuildre vagy NuGetre, amíg egyetlen indulási útvonal sem érinti őket. A szerelvényeken belül semmit sem vágunk le. A gazda név szerint keresi a típusokat a jegyzékfájlok és az XAML alapján, ezért az IL-linker és a Native AOT nem alkalmazható.

## Ami még nincs kész {#what-is-not-done}

- Windows és Linux. A csomagoló parancsfájl rájuk is meg van írva, de ott még nem futott.
- SDK a termékekhez: projekttípus összeállítási ellenőrzésekkel, F5, csomagolás és megfelelőségi ellenőrzés. Ma egy terméket az OpenDevelop tárházának egyik parancsfájlja csomagol.
- A szabványban csak megnevezett részek.
- Egyetlen kiadás sem állít össze terméket, és a séma nincs befagyasztva. Akkor fagyasztjuk be, amikor egy második, eltérő termék is elkészült rá.

## Lásd még {#see-also}

- [A bővítmények működése](concepts.md)
- [Önálló eszközök](../tools/README.md): mit csinál a három termék.
- Az OpenDevelop tárházában található [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) tervezési jegyzet, amely a mérvadó szöveg.
