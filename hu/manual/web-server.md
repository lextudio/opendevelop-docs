---
description: Szolgálja ki az OpenDevelop webes verzióját saját címről. Hogyan telepíthető a Cloudflare-re, mit kell küldenie egy másik kiszolgálónak, és hogyan frissíthető.
---

# A webes verzió elhelyezése saját kiszolgálón

Az [ide.opendevelop.net](web.md) akkor kap új verziót, amikor mi közzéteszünk egyet. Ha maga szeretné eldönteni, mikor változzon, szolgálja ki a webes verziót saját címről. Ez elkészült fájlok mappája a [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web) tárházban. Az IDE a látogató böngészőjében fut, ezért a kiszolgálónak nincs szüksége .NET-re és adatbázisra. Csak a [Git](web.md#git) igényel egy kis programot a kiszolgálón, amely a Cloudflare-hez elkészült.

## Először a címet válassza ki {#choose-the-address-first}

- Vegyen egy saját gépnevet, például `ide.example.com`, a fájlokkal a gyökerében. A felhasználói által futtatott programoknak ugyanaz a címük, mint az IDE-nek, ezért ne tegyen oda másik webhelyet.
- A végleges nevet még azelőtt válassza ki, hogy mások használni kezdenék. A böngészők a felhasználók projektjeit és beállításait egy címhez tárolják, ezért ezek nem költöznek át másikra.
- HTTPS szükséges a böngészők által megbízhatónak tartott tanúsítvánnyal. Csak a `http://localhost`, a saját számítógépen végzett próbához, működik nélküle.

## Telepítés a Cloudflare-re {#deploy-to-cloudflare}

1. Forkolja a tárházat.
2. A `wrangler.jsonc` fájlban módosítsa a `routes` értékét a saját címére, vagy vegye ki, ha a Cloudflare által adott címet szeretné használni.
3. A Cloudflare irányítópultján hozzon létre a tárházából egy Workert `opendevelop-web` néven, összeállítási parancs nélkül, `npx wrangler deploy` telepítési paranccsal.

Ezután minden push telepíti a `site` mappát. Node.js 22 vagy újabb verzióval rendelkező számítógépről is telepíthet:

```bash
npm install
npx wrangler login
npm run deploy
```

Kapcsolja ki azt, ami útközben módosítja a fájlokat, például a Rocket Loadert és az Email Address Obfuscationt.

### Git és bejelentkezés a GitHubra {#github-app}

A tárházban lévő `server.js` továbbítja a Git kéréseit a GitHubnak, és válaszol a `/open/` kezdetű címekre. A `wrangler.jsonc` fájlban a `GITHUB_APP_ID` és a `GITHUB_APP_NAME` az ide.opendevelop.net alkalmazását nevezi meg, amely az Ön címéhez nem működik. Válasszon egyet:

- **Nincs bejelentkezés:** vegye ki a két értéket. Ekkor mindenki, aki meg tudja nyitni a webhelyét, klónozhat rajta keresztül nyilvános tárházakat. A privát tárházak és a `git push` nem működnek.
- **Saját alkalmazás:** mindenkinek be kell jelentkeznie, és a privát tárházak és a `git push` működnek.
  1. [Regisztráljon egy GitHub-alkalmazást](https://github.com/settings/apps/new) a `https://<your address>/github/signed-in` visszahívási címmel és a **Contents: Read and write** tárházjogosultsággal. Engedje, hogy bármely fiók telepítse, hagyja bekapcsolva a felhasználói tokenek lejáratát, és kapcsolja ki a webhookot.
  2. Az ügyfél-azonosítóját írja a `GITHUB_APP_ID` értékébe, a nyilvános címének utolsó részét pedig a `GITHUB_APP_NAME` értékébe.
  3. Hozzon létre ügyféltitkot az alkalmazáshoz, és adja hozzá a Workerhez a Cloudflare irányítópultján `GITHUB_APP_SECRET` titokként. Soha ne tegye a tárház egyetlen fájljába sem.

## Másik kiszolgáló használata {#use-another-server}

Bármely statikus fájlokat kiszolgáló szerver megfelel, ha a `site` mappát ezekkel a fejlécekkel küldi. Ezek a `_headers` fájlban vannak, amelyet a Cloudflare olvas, a legtöbb más kiszolgáló nem, ezért adja meg őket a kiszolgálója konfigurációjában. A `/open/` és a Git ott nem működik, hacsak nem futtatja a `server.js` fájlt valamilyen saját módon.

| Mire | Fejléc | Miért |
|---|---|---|
| Minden fájl | `Cross-Origin-Opener-Policy: same-origin` | A lap memóriát oszt meg a workereivel |
| Minden fájl | `Cross-Origin-Embedder-Policy: require-corp` | Ugyanaz |
| `.wasm` fájlok | `Content-Type: application/wasm` | A böngésző érkezés közben fordítja le őket |
| `parts` a `v-...` mappában | `Content-Encoding: zstd` | Ezek a fájlok már tömörítettek. A kiszolgáló ne tömörítse őket újra |
| `index.html` | `Cache-Control: no-cache` | A böngésző minden alkalommal új verziót kér |
| A `v-...` mappa | `Cache-Control: public, max-age=31536000, immutable` | A fájljai sosem változnak. Az új verzió új mappát kap |

A hiányzó fájl 404-es választ kapjon, az utolsó fejléc nélkül. Különben a böngésző megtartaná ezt a választ.

## Ellenőrzés {#check-it}

Nyissa meg a címét Chrome-ban vagy Edge-ben. Ha a két `Cross-Origin` fejléc hiányzik, a lap ezt még a nagy letöltés előtt jelzi. Ezután nyissa meg a `Menu` mintát, és nyomja le a Ctrl+F5 billentyűkombinációt, a [Minta kipróbálása](web.md#try-a-sample) szerint. Ez a .NET SDK-t is teszteli, amelyet a böngésző csak ekkor tölt le.

## Frissítés {#update}

Vegye át a tárház új commitjait a forkjába. Másik kiszolgálón először az új `v-...` mappát másolja, az `index.html` fájlt pedig utoljára, hogy senki ne kapjon olyan lapot, amelynek a fájljai még nincsenek ott. A régi mappát egy ideig hagyja a helyén a még nyitott fülek miatt.

## Amiért Ön felel {#what-you-are-responsible-for}

Ezt a kiszolgálót Ön üzemelteti, ezért a naplói és az adatvédelmi tájékoztatója az Ön dolga. A Git használatakor a felhasználói kódja és bejelentkezése áthalad rajta. Ennek a webhelynek az [adatvédelmi oldala](../privacy.md#opendevelop-in-the-browser) csak az ide.opendevelop.netre vonatkozik. A felhasználói böngészői a nuget.org-ot vagy az általuk hozzáadott csomagforrásokat is elérik, amikor csomagokat állítanak vissza.

A webhely minden tartalmának licence a `licenses` mappában van. Ezt a mappát hagyja a helyén.

Ez a lap a tárház README-jét és fájljait követi. Magam nem telepítettem példányt.
