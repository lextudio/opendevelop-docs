# Betűtípusok, színek és témák

## Az IDE témája {#theme-of-the-ide}

Az ablakok és menük témáját az **Eszközök > Beállítások > Általános > IDE-téma** alatt választhatja ki: Visual Studio Light, Dark vagy Blue.

Windowson az ablak és a párbeszédpanelek címsora követi a témát. Windows 10-en csak világos vagy sötét lehet. Linuxon akkor követi, ha az asztali környezet hagyja a programot választani. Ezt nem próbáltam ki.

A macOS-en a párbeszédpanel címsora is a témától függően világos vagy sötét.

A macOS-en az **Eszközök > Beállítások > Általános > macOS Window** lap dönti el, hogy a menü a macOS menüsorában legyen-e, és hogy az ablak áttetsző legyen-e.

## Kérdések és figyelmeztetések {#message-boxes}

A kérdéseket és figyelmeztetéseket tartalmazó ablakok követik a témát. Egy igen–nem kérdésre az Y vagy az N billentyűvel válaszolhat, a Ctrl+C pedig kimásolja a szöveget, például hibajelentéshez. Az Escape mégsem-nek számít, de az a kérdés, amelyen csak **Igen** és **Nem** gomb van, nyitva marad. Ezt még nem próbáltam ki.

## A szerkesztő betűtípusa {#editor-font}

A betűtípust és méretét az **Eszközök > Beállítások > Szövegszerkesztő > Általános** lapon választhatja ki. Ugyanezen a lapon kapcsolhatók be a ligatúrák. A szerkesztő betűtípusa nem változtatja meg a menüket és a paneleket.

Az alapértelmezés az OpenMono, amely az OpenDevelopmal együtt érkezik, ezért nem kell telepíteni. A terminálnak saját betűtípusa van az **Eszközök > Beállítások > Általános > Terminál** lapon.

Másik betűtípus használatához előbb telepítse az operációs rendszerben:

- Windows: válassza a betűtípusfájl helyi menüjében a **Telepítés** parancsot.
- macOS: nyissa meg a fájlt a Betűkönyvben (Font Book).
- Linux: másolja a fájlt a `~/.local/share/fonts` mappába, és futtassa az `fc-cache` parancsot.

Ha a betűtípus nincs a listában, indítsa újra az OpenDevelopot. Rögzített szélességű betűtípust válasszon, különben a kód oszlopai nem igazodnak egymáshoz. Azok a karakterek, amelyek a betűtípusban nincsenek meg, például a kínai írásjegyek vagy az emojik, másik betűtípussal jelennek meg.

Megjegyzés

- Windowson az OpenDevelop ClearType-ot használ.
- A macOS-en az OpenDevelop a Core Textet használja a szerkesztő, a menük és a panelek kis betűs szövegeihez.
- Linuxon az OpenDevelop a FreeType-ot használja. Ha a rendszer FreeType-kódtára hiányzik, az OpenDevelop a beépített megjelenítőt használja.

## A kód színei {#colors-of-the-code}

Az **Eszközök > Beállítások > Szövegszerkesztő > Szintaxistéma** lapon választható ki a kód színezése minden színezett fájlban, a C#-fájlokban is. Egy témát a világos, egyet pedig a sötét IDE-témákhoz választ. A szerkesztő az IDE-vel együtt vált közöttük, és az új választás azonnal érvénybe lép.

| Mihez | Témák |
|---|---|
| Világos IDE-témák | AtomOneLight, HighContrastLight, Light, LightPlus (az alapértelmezés), QuietLight, SolarizedLight, VisualStudioLight |
| Sötét IDE-téma | Abbys, AtomOneDark, Dark, DarkPlus (az alapértelmezés), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

A téma színezi azokat a neveket is, amelyeket a nyelvi szolgáltatás ismer, például az osztályokat, metódusokat, paramétereket és mezőket.

### Saját szintaxistémák {#your-own-syntax-themes}

Az egyéni szintaxistémák a 6.0.0 újdonságai. Az **Eszközök > Beállítások > Szövegszerkesztő > Egyéni szintaxistémák** lapon találhatók. Minden témának van neve, és addig megmarad, amíg nem törli. A **Szintaxistéma** listában „*name* (custom)” néven jelenik meg a világos vagy a sötét oldalon.

Egy Önnek tetsző téma néhány színének módosításához:

1. Válassza ki a témát a **Szintaxistéma** lapon.
2. Az **Egyéni szintaxistémák** lapon válassza az **Aktuális másolása** parancsot, és adjon nevet a másolatnak.
3. Válassza a **Színek szerkesztése** parancsot. Minden elemnek, például a Comment, a Keyword vagy a class name elemnek van színe (`#RRGGBB`), **Félkövér** jelölőnégyzete és **Visszaállítás** gombja. Az üres szín megtartja a téma színét.
4. Válassza ki a másolatot a **Szintaxistéma** lapon.

Ha egy másik szerkesztő témáját szeretné átvenni, válassza az **Importálás** parancsot az **Egyéni szintaxistémák** lapon, és adjon nevet a témának. Minden importálás új témát hoz létre. Az importálás a következőket fogadja:

| Fájl | Megjegyzések |
|---|---|
| Visual Studio `.vssettings` | A kód színei. Az egyszerű szöveg háttere dönti el, hogy világos vagy sötét. Az automatikusra állított színek a Visual Studio Light vagy Dark témából származnak. |
| Visual Studio `.vstheme` | Csak a szövegszerkesztő színei. A formátumban nincs félkövér, ezért semmi sem lesz félkövér. |
| VS Code színtéma, `.json` | A `type` mezője dönti el, hogy világos vagy sötét. Az a kódfajta, amelyet a téma szín nélkül hagy, a Light+ vagy a Dark+ színét kapja, nem az egyszerű szövegét. |

A VS Code-bővítményt (`.vsix`) nem olvassa be. Csomagolja ki, és importálja a `themes` mappájában lévő `.json` fájlt. A `.tmTheme` fájlt sem olvassa be.

Az **Átnevezés** és a **Törlés** ugyanezen a lapon található; a Törlés előbb rákérdez. Ha a használatban lévő témát törli, a szerkesztő visszaáll a LightPlus vagy a DarkPlus témára.

Ezeket a lépéseket a 6.0.0 egyik tesztverziójában, macOS-en, az IDE automatizálásán keresztül ellenőriztük, nem kézzel. Magát a **Színek szerkesztése** ablakot nem nyitottuk meg.

Az **Eszközök > Beállítások > Szövegszerkesztő > Kiemelés** lap a kód körüli színeket módosítja: a háttért és a normál szöveget, a kijelölést, a sorszámokat, a jelölőket és az oszlopvonalzót. Az importáló gombja ezeket a színeket egy Visual Studio `.vssettings` fájlból veszi, a kód színeit figyelmen kívül hagyja. Az importálást nem próbáltuk ki.

Ezek a beállítások csak a színeket módosítják. A kódkiegészítés, a hibák és a navigáció nem függ tőlük.

## Ha egy fájl nem színes {#if-a-file-has-no-colors}

A fájl nyelvét a kiterjesztése alapján ismeri fel, ezért először azt ellenőrizze. A Korlátozott módban lévő megoldásnak csak alapszintű színezése van; lásd: [Az első projekt](first-project.md#open-a-project-you-already-have).
