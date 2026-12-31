# Dockerfile-kiemelés és -kódkiegészítés

Ez a Container Manager kiegészítő része, amely az [extra kiegészítők](extra-addins.md) egyike, és OpenDevelop 6.0.0 vagy újabb szükséges hozzá.

A Dockerfile-okat a kiegészítő önmagában is színezi. A kódkiegészítéshez, a rámutatáskor megjelenő súgóhoz, a hibajelzéshez, a formázáshoz és a vázlathoz nyelvi kiszolgáló kell, amelyet az OpenDevelop nem telepít. Dockerre nincs szüksége.

## Mely fájlok {#which-files}

A kiegészítő a következő neveket fogadja el, a kis- és nagybetűktől függetlenül:

- `Dockerfile` és `Dockerfile.*`
- `Containerfile` és `Containerfile.*`
- `*.dockerfile` és `*.containerfile`

Az a fájl, amelynek a kiterjesztése másik nyelvhez tartozik, annál a nyelvnél marad. A `Dockerfile.cs` C#-fájl.

## Mit nyújt a nyelvi kiszolgáló {#what-the-language-server-gives-you}

A nyelvi kiszolgálóval a Dockerfile a következőket kapja:

- Hibajelzés a **Hibalistában** és hullámos aláhúzással. A szöveg kijavítása után eltűnnek.
- Kódkiegészítés kérésre és gépelés közben.
- Rámutatáskor megjelenő súgó.
- Ugrás a definícióra. A `COPY --from=build` utasításon a `build` nevű szakaszra ugrik.
- Formázás, amely behúzza a folytatósorokat.
- Szemantikus színezés.
- A **Vázlat** panel.
- Átnevezés. Vigye a kurzort egy szakasznévre, és nyomja le a Ctrl+R billentyűkombinációt, vagy használja a **Keresés** menüt. A deklaráció és a felhasználásai, például a `COPY --from=...`, együtt változnak. Az új név csak akkor tartalmazhat `-` vagy `.` karaktert, ha a régi is tartalmaz.
- Gyorsjavítások. A kurzornál lévő villanykörte a kiszolgáló javításait kínálja, például a `from` nagybetűsre alakítását.

A Hivatkozások keresése nem érhető el, mert ez a kiszolgáló nem kínálja.

## A nyelvi kiszolgáló telepítése {#install-the-language-server}

Két dologra van szüksége:

1. [Node.js](https://nodejs.org).
2. A `dockerfile-language-server-nodejs` npm-csomag, amelynek parancsa a `docker-langserver`. Ez az MIT-licencű [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server).

Telepítse a Node.js-t, majd futtassa:

```bash
npm install --global dockerfile-language-server-nodejs
```

Ezután nyisson meg újra bármely Dockerfile-t. Az OpenDevelopot nem kell újraindítania.

## Hol keresi az OpenDevelop {#where-opendevelop-looks}

Az OpenDevelop a kiszolgálót az alábbi sorrendben keresi, és az első helyen megáll, ahol megtalálja:

1. Az `OD_DOCKERFILE_LSP_BIN` környezeti változó, amely a kiszolgáló teljes elérési útját tartalmazza. Ha be van állítva, semmi mást nem keres.
2. A `PATH`.
3. macOS-en és Linuxon: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` és az `nvm` verziói. Windowson: `%APPDATA%\npm` és `Program Files\nodejs`.

Az OpenDevelop a kiszolgálót a mellette talált `node` programmal futtatja. Így az `nvm` működik, és az OpenDevelopot nem kell terminálból indítania.

## Ha nem található {#if-it-is-not-found}

Ilyenkor egy Dockerfile megnyitása üzenetet, nem hibát tesz a **Hibalistába**. A forrása a **Container Manager**, és megmondja, hogy a Node.js vagy az npm-csomag hiányzik-e. A színezés továbbra is működik.

Ehhez a laphoz az üzenet helyi menüjében a **Súgóhivatkozás megnyitása** paranccsal juthat el. Telepítse, ami hiányzik, a fentiek szerint, majd nyisson meg újra egy Dockerfile-t.

## Mit próbáltunk ki {#what-was-tried}

Apple-chipes macOS-en, a `PATH` útvonalon talált `dockerfile-language-server-nodejs` 0.15.0-val, az IDE-ben: a hibajelzés, a kódkiegészítés, a rámutatáskor megjelenő súgó, az Ugrás a definícióra, a formázás, a szemantikus színezés és a **Vázlat** panel működött, a `Dockerfile.dev` nevű fájlban is. A villanykörte alkalmazott egy javítást a szerkesztőben. Egy szakaszt a deklarációjánál és a felhasználásánál is átneveztünk. Ez az átnevezés a nyelvi szolgáltatáson keresztül történt; magát az átnevező párbeszédpanelt nem próbáltuk ki. A hiányzó kiszolgálóra vonatkozó üzenetet, a hivatkozását és a kiszolgáló újraindítás nélküli megtalálását egy helyettesítő kiszolgálóval próbáltuk ki.

Linuxon csak a kiszolgáló keresésének tesztjei sikerültek egy tárolóban. Az IDE-t ott nem próbáltuk ki. Windowson a fejlesztők látták a színeket, de a nyelvi kiszolgálót senki sem próbálta ki.
