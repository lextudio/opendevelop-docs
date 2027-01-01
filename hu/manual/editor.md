# Kód szerkesztése

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Kód olvasása és javítása](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Kódkiegészítés {#completion}

C#- és Visual Basic-fájlokban, valamint más, nyelvi támogatással rendelkező nyelvekben gépelés közben javaslatlista nyílik meg. A szűkítéséhez gépeljen tovább, a nyílbillentyűkkel mozoghat benne, a kijelölt bejegyzést pedig a Tab vagy az Enter billentyűvel szúrhatja be.

![A javaslatlista a plants. beírása után egy C#-fájlban](../../manual/images/completion.png)

- A Ctrl+Szóköz maga nyitja meg a listát.
- A Ctrl+Shift+Szóköz a meghívott metódus paramétereit mutatja.

Az **Eszközök > Beállítások > Szövegszerkesztő > Kódkiegészítés** lap dönti el, mikor nyíljon meg a lista, és mely billentyűk szúrjanak be egy bejegyzést.

A lista többet is elárul, ahogyan a képen látható:

- Egy név mellett a paramétereit látja, a sor végén pedig a típusát vagy a névterét. A beírt betűk félkövérek, az elavult tag át van húzva.
- A lista alatti gombok csak bizonyos fajta bejegyzéseket mutatnak, például metódusokat vagy típusokat. Vigye a mutatót egy gombra a fajtája megtekintéséhez.
- A **Nem importált** megjeleníti vagy elrejti azokat a bejegyzéseket, amelyek névterét a fájlja még nem használja. Az OpenDevelop megjegyzi ezt a választást.
- Egy billentyű, például a `.` vagy a `(`, csak ott szúrja be a bejegyzést, ahol a nyelv megengedi. Ahol új nevet ír be, például egy lambda paraméterét, csak a Tab és az Enter szúr be.
- A nyelvi kiszolgálóval rendelkező nyelvekben a Tab a kurzornál lévő teljes szót lecserélheti, ha a kiszolgáló támogatja.

Hogy mennyit lát, az a nyelvtől függ. A kép Windowsból származik. A gombokat és a billentyűket még nem próbáltam ki.

## Tippek olvasás közben {#hints-while-you-read}

A szerkesztő többet mutat abból, amit a nyelv tud. Ez C#-ban és minden olyan nyelvben működik, amelynek nyelvi kiszolgálója kínálja.

![C#-kód beágyazott tippekkel, egy kiemelt szimbólummal és összecsukási jelekkel a margón](../../manual/images/editor-language.png)

- A **beágyazott tippek** kis szürke szövegek a sorban. Megnevezik azt a paramétert, amelyhez egy érték kerül (`scale:`, `label:`), és azt a típust, amelyet a `var` helyettesít (`: double`). A fenti képen láthatók.
- **Kiemelt előfordulások**: vigye a kurzort egy szimbólumra, és a fájlbeli többi felhasználása hátteret kap.
- A **paramétersúgó** akkor nyílik meg, amikor egy hívásban vesszőt ír be, és az aktuális paraméter félkövér. A kiadási megjegyzések szerint a `(` beírásakor és a Ctrl+Shift+Szóköz billentyűkombinációval is megnyílik, és felsorolja egy metódus túlterheléseit.

  ![A Square.Area paramétersúgója, a második paraméter félkövéren](../../manual/images/parameter-help.png)

- Az **összecsukás** a kód szerkezetét követi, lásd: [Összecsukás](#folding).

A beágyazott tippek az **Eszközök > Beállítások > Szövegszerkesztő > Jelek és vonalzók** lapon a **Beágyazott paraméter- és típustippek megjelenítése** beállítással kapcsolhatók ki. Az előfordulások jelölését ugyanazon a lapon a **Szimbólumok kiemelése** kapcsolja ki.

## Villanykörte {#light-bulb}

Ha az OpenDevelop ki tudja javítani vagy jobbá tudja tenni a kurzornál lévő kódot, villanykörtét mutat. Kattintson rá a javaslatok megtekintéséhez. Ezek a Roslyntól és a projekt elemzőitől származnak.

## Mozgás a kódban {#moving-around}

| Ugrás ide | Parancs | Billentyűparancs |
|---|---|---|
| Egy sor, típus vagy fájl | **Keresés > Ugrás** | Ctrl+G |
| Egy szimbólum definíciója | **Keresés > Ugrás a definícióra** | F12, vagy Ctrl+kattintás |
| Egy illesztőtag megvalósítása | **Keresés > Ugrás a megvalósításra** | Ctrl+F12 |
| Egy változó vagy tag típusa | **Keresés > Ugrás a típusdefinícióra** | |
| Egy szimbólum összes felhasználása | **Keresés > Hivatkozások keresése** | Shift+F12 |
| Egy metódust hívó helyek | **Keresés > Hívók keresése** | |
| A metódus által hívott metódusok | **Keresés > Meghívott függvények keresése** | |
| Származtatott típusok és felülírások | **Keresés > Származtatott szimbólumok keresése** | F6 |
| Őstípusok és őstagok | **Keresés > Alapszimbólumok keresése** | Alt+Home |
| A zárójel párja | **Keresés > Ugrás a zárójel párjára** | Ctrl+] |
| A következő fül | **Ablak > Következő ablak** | Ctrl+Tab |

A **Keresés > Ugrás** (Ctrl+G) a megoldás szimbólumait, például a típusokat és metódusokat is felsorolja, pillanatokkal a gépelés után. A hívók és a hívott metódusok a **Keresési eredmények** panelen jelennek meg. Az Ugrás a megvalósításra és az Ugrás a típusdefinícióra a helyre ugrik. Hogy több hely esetén mit tesznek, azt nem próbáltuk ki.

Nagy megoldásban a **Hivatkozások keresése** egy percig vagy tovább is tarthat. Az állapotsor jelzi, hogy fut, és az ottani **Mégse** gomb leállítja.

### Milyen gyakran használnak valamit {#openlens}

C#-ban és Visual Basicben minden típus és tag fölött egy sor megmondja, milyen gyakran használják, például „3 references”. Ez az OpenLens. Kattintson rá a helyek listájáért. A számlálás a „99+ references” értéknél ér véget, mint a Visual Studióban. A lista továbbra is mindet tartalmazza, de nagy megoldásban egy percig vagy tovább is tarthat a megnyitása; az állapotsor jelzi, hogy a keresés fut.

A könyvjelző egy olyan sort jelöl meg, amelyhez vissza szeretne térni. A Ctrl+K, Ctrl+K elhelyez vagy eltávolít egyet, a Ctrl+K, Ctrl+N és a Ctrl+K, Ctrl+P pedig a következőre és az előzőre ugrik. A **Könyvjelzők** panel mindet felsorolja.

## Fogd és vidd {#drag-and-drop}

Az egérrel adatot vihet az OpenDevelop és más programok között:

- Dobjon egy fájlt a szerkesztőre a megnyitásához.
- Húzzon kijelölt szöveget másik programba, vagy szöveget másik programból a szerkesztőbe. Az Escape megszakítja a húzást.

Ezt Windowson próbáltuk ki, ahogyan a szöveg Jegyzettömbbe és vissza való másolását is. macOS-en és Linuxon nem próbáltam ki.

## Beszúrás és felülírás {#insert-and-overwrite}

Az állapotsor **INS** jelzést mutat, amíg a gépelés beszúrja a szöveget, és **OVR** jelzést, amíg felülírja a kurzor utáni szöveget. Az Insert billentyű vált a kettő között, mint a Visual Studióban. A Mac-billentyűzeteken nincs Insert billentyű. Ezt még nem próbáltam ki.

## Keresés és csere {#find-and-replace}

A **Keresés > Keresés** (Ctrl+Shift+F) és a **Keresés > Csere** (Ctrl+H) a kijelölésben, az aktuális dokumentumban, az összes megnyitott dokumentumban, a projektben vagy a megoldásban keres. Egyszerű szöveget, helyettesítő karaktereket és reguláris kifejezéseket fogadnak el. Az **Összes keresése** minden találatot felsorol a **Keresési eredmények** panelen. Az F3 a következő találatra ugrik.

## Átnevezés {#rename}

Vigye a kurzort egy szimbólumra, és válassza a **Keresés > Átnevezés** parancsot, vagy nyomja le a Ctrl+R, Ctrl+R billentyűkombinációt. Ez a szimbólumot a megoldásban mindenhol módosítja, ellentétben a kereséssel és cserével, amely csak szöveget hasonlít össze.

Az OpenDevelop 6.0.2-es verziójától az új nevet a szerkesztőben, a régi fölött megjelenő mezőbe írja. A mező alatt a **Túlterhelések átnevezése** (tagoknál, például metódusoknál jelenik meg), a **Megjegyzések belefoglalása** és a **Karakterláncok belefoglalása** lehetőség található; kezdetben ki vannak kapcsolva. Az átnevezéshez nyomja meg az Enter billentyűt. A megszakításhoz nyomja meg az Escape billentyűt, vagy kattintson máshová. Ha egy név nem használható, a mező pirossá válik, megjeleníti az okot, és nyitva marad. A korábbi verziók párbeszédpanelen kérik az új nevet. A .NET-ből vagy csomagból származó név, például a `Console`, nem nevezhető át, és ezt az állapotsor jelzi.

## Formázás {#formatting}

A **Szerkesztés > Formátum** menü behúzza, újraformázza és megjegyzésbe teszi a kódot, módosítja a kis- és nagybetűket, rendezi a sorokat, és átalakít tabulátorok és szóközök között. A szerkesztő helyi menüjében is vannak parancsok a kód megjegyzésbe tételére, behúzására és újraformázására.

Az **Újraformázás** (Ctrl+K, Ctrl+D) projektfájlokban és más XML-fájlokban is működik. A kijelölést formázza, vagy ha nincs semmi kijelölve, az egész fájlt. Csak a jelölők közötti üres helyet módosítja. A nem jól formált XML-fájl változatlan marad, és a Hibák panel megmondja, miért. Az egész fájlra vonatkozó esetet a helyi menüből, egy `.xml` fájlban, Apple-chipes macOS-en próbáltam ki, a kijelölést, projektfájlt és a billentyűparancsot nem.

A szerkesztő mentéskor is elvégezheti. Az **Eszközök > Beállítások > Szövegszerkesztő > Viselkedés** lap **Mentés** része alatt válassza **A dokumentum formázása a Mentés és az Összes mentése parancsnál** beállítást. A mellette lévő beállítás mentéskor eltávolítja és rendezi a `using` direktívákat. Eleinte mindkettő ki van kapcsolva. A formázást a **Fájl > Mentés** paranccsal egy C#-fájlon próbáltam ki; a `using` beállítást nem.

### EditorConfig {#editorconfig}

Ha egy fájl mappájában vagy afölötti mappában van `.editorconfig` fájl, a szerkesztő a következő beállításokat veszi belőle:

- a behúzás stílusát, a behúzás méretét és a tabulátor szélességét;
- az `insert_final_newline` és a `trim_trailing_whitespace` értékét mentéskor.

A fájlban lévő beállítás felülírja az **Eszközök > Beállítások** azonos beállítását. Az `.editorconfig` fájl módosítása után válassza a **Szerkesztés > Formátum > EditorConfig: Újratöltés** parancsot. A **Szerkesztés > Formátum > EditorConfig: Érvényes beállítások megjelenítése** megmutatja, mi érvényes a megnyitott fájlra.

## Nagy fájlok {#large-files}

A 3 000 000 karakternél hosszabb fájl **Nagy fájl** értesítéssel nyílik meg. Az értesítés szerint a szintaxisszínezés, a keresés, a szerkesztés és a Ctrl+Szóköz billentyűvel kért kódkiegészítés továbbra is működik, míg a szemantikus színezés, az élő diagnosztika, az OpenLens, a beágyazott tippek, az összecsukás és a gépelés közbeni kódkiegészítés ki van kapcsolva ennél a fájlnál. Csak azt ellenőriztem, hogy az értesítés megjelenik, és hogy a fájlnak van szintaxisszínezése.

## Nagy megoldások {#large-solutions}

Egy sok projektet tartalmazó megoldás megnyitása után a hibák és a hivatkozásszámok megjelenése időbe telik, különösen lassú számítógépen. A kódkiegészítés nem vár rájuk: az OpenDevelop leállítja a számlálást, amíg a listát készíti. A fejlesztők ezt magának az OpenDevelopnak a megoldásával próbálták ki Ubuntun, egy négyprocesszoros számítógépen: a kiegészítési lista egy-két másodperc után jelent meg, miközben a számlálás folytatódott, a hibák pedig 20 másodpercen belül jelentek meg és tűntek el.

## Kínai, japán vagy koreai szöveg beírása {#typing-chinese-japanese-or-korean}

A macOS-en vagy Linuxon beviteli móddal összeállított szöveg alá van húzva, amíg el nem fogadja. Ezután egyetlen **Visszavonás** a teljes szöveget eltávolítja. Ezt nem próbáltam ki.

## Mentetlen fájlok {#unsaved-files}

Az OpenDevelop minden módosított fájlról rákérdez, amikor bezárja, arról is, amely egyetlen megnyitott megoldáshoz sem tartozik. Két szövegfájllal próbáltam ki, macOS-en, az IDE automatizálásán keresztül: a megszakítás nyitva tartotta az IDE-t, a mentés pedig mindkét fájlt kiírta.

Az OpenDevelop néhány másodpercenként a mentetlen szöveget is lemásolja. Összeomlás vagy áramszünet után a következő indítás felajánlja a visszaállítását. Az OpenDevelop 6.0.2-től a **Visszaállítás** a megoldást vagy a mappát is újra megnyitja, majd a szöveget beleteszi a fájljaiba.

## Összecsukás {#folding}

Kattintson a blokk bal oldalán lévő jelre az összecsukásához. A Ctrl+M, Ctrl+M ugyanezt teszi a kurzornál lévő blokkal, a Ctrl+M, Ctrl+L pedig az összes blokkal. A **Szerkesztés > Összecsukás > Csak a definíciók megjelenítése** a metódustörzseket csukja össze.

## Kódsablonok {#code-templates}

A kódsablon egy rövid szó, amely egy kódrészletet jelöl. Írja be a szót, és a Tab billentyűvel szúrja be a kódot. A sablonokat az **Eszközök > Beállítások > Kódolás > Kódsablonok** lapon módosíthatja, és ott adhat hozzá sajátokat.

## Megjelenítési beállítások {#display-options}

Az **Eszközök > Beállítások > Szövegszerkesztő** tartalmazza a szerkesztő lapjait:

- **Általános**: sorszámok, minitérkép, sortörés, összecsukás, valamint a típusok és tagok fölötti hivatkozásszámok. A minitérkép az egész fájlt mutatja a jobb szélen, a szöveg és a függőleges görgetősáv között. Alapértelmezés szerint ki van kapcsolva.
- **Jelek és vonalzók**: szóközök, tabulátorok, az aktuális sor, oszlopvonalzó, kiemelt szimbólumok és beágyazott tippek.
- **Viselkedés**: tabulátorok, behúzás és az egérgörgő.

A betűtípusokról és színekről lásd: [Betűtípusok, színek és témák](appearance.md).

## Mit próbáltunk ki {#what-was-tried}

A 6.0.0 egyik tesztverziójában, Apple-chipes macOS-en, az IDE automatizálásán keresztül. Az ellenőrzések a `tests/check-features.py` fájlban találhatók.

Egy C#-konzolprojektben:

- a fenti képen látható három beágyazott tippet, az `area` kiemelt felhasználásait, valamint a két osztály és a `Main` összecsukását;
- a paramétersúgót vessző beírása után (`double Square.Area(int scale, string label)`, ahol a `string label` az aktív paraméter), valamint a `(` beírása után egy kétszeres túlterhelésű metódus hívásában, amely mindkettőt felsorolta;
- a `Square` szimbólumot az **Ugrás** ablakban;
- az **Ugrás a megvalósításra** parancsot az `IShape.Area` tagról a `Square.Area` tagra, az **Ugrás a típusdefinícióra** parancsot egy változóról az osztályára, valamint a **Hívók keresése** parancsot (egy helyet talált);
- a **Meghívott függvények keresése** parancsot a `Main` metóduson: két helyet talált, a `Calc.Add` metódust és a `Calc` konstruktorát; a `Console.WriteLine` nem szerepelt;
- a minitérkép induláskor ki volt kapcsolva, és megjelent, miután bekapcsoltam.

Egy Visual Basic-konzolprojektben: a `name.` utáni kódkiegészítés 122 bejegyzést sorolt fel, köztük a `Chars` elemet; a `name` fölé vitt mutatóra ez jelent meg: `(local variable) name As String`; a villanykörte egy sornál 7 műveletet kínált, például az **Extract method** műveletet; a `'Len' is not a member of 'String'` összeállítási hibát pedig a szerkesztő is megjelölte. Visual Basicben nem jelentek meg beágyazott tippek és kiemelt felhasználások.

A HTML nyelvi kiszolgálóval (`vscode-langservers-extracted`, lásd: [HTML IntelliSense](html-intellisense.md)): megtalálta az `other.html` és az `x.png` hivatkozást, az összecsukás működött, egy elem mindkét címkéje kiemelődött, a `div` fölé vitt mutatóra megjelent az elem leírása, a **Format Document** parancs tabulátorokkal húzta be a kódot, és a kiegészítési lista a `<` beírása után megnyílt. A kiszolgáló nem kínált gyorsjavítást: az IDE azt válaszolta, hogy nem kezel kódműveleteket.

Nem próbáltuk ki: a Ctrl+Shift+Szóköz billentyűkombinációt, a beágyazott tippek és a kiemelések kikapcsolását, más nyelvi kiszolgálókat, a Windowst és a Linuxot. Az automatizálásnak nincs módja megnyomni ezt a billentyűkombinációt vagy módosítani ezeket a beállításokat, és az ablakokat nem kattintottam végig kézzel. A villanykörtének nincs kerete.
