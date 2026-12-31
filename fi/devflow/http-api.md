# HTTP-rajapinta

Jokainen agentti vastaa samoihin pyyntöihin polussa `/api/v1`. Taulukot ovat peräisin agentin README-tiedostosta ja sen reittiluettelosta. Sarake tai lause kertoo, milloin pyyntö suoritettiin näitä sivuja varten. Esimerkeissä käytetään porttia 9500 sivulta [Lisää DevFlow sovellukseesi](add-to-your-app.md). Rungot ovat JSON-muotoisia, ja niissä on otsake `Content-Type: application/json`.

## Tarkastele {#look}

| Pyyntö | Vastaus |
|---|---|
| `GET /agent/status` (suoritettu) | Kehys, versio, portti ja se, mitä agentti osaa tehdä. |
| `GET /ui/tree` (suoritettu) | Ikkunat ja niiden ohjausobjektit puuna. Jokaisella solmulla on `id`, `type`, `text`, `isVisible`, `isEnabled` ja `bounds`. |
| `GET /ui/elements/{id}` | Yksi ohjausobjekti. |
| `GET /ui/screenshot` (suoritettu OpenDevelopissa) | Kuva. Parametrilla `?id=<id>` kuvassa on ikkuna tai ohjausobjekti, jolla on kyseinen id. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | Etsi ohjausobjekteja CSS-tyylisellä valitsimella, selvitä, mikä ohjausobjekti on tietyssä pisteessä, ja tarkista ehto. |
| `GET /network/requests` | HTTP-pyynnöt, jotka sovellus on tehnyt `DevFlowHttp.CreateClient()`-kutsulla luodulla asiakkaalla. |

Avoimet ponnahdusikkunat, kuten valikot ja avattavat luettelot, ovat puussa erillisiä ylimmän tason solmuja, joiden tyyppi on `PopupRoot`. Ikkunan näyttökuva ei sisällä niitä; pyydä ponnahdusikkuna sen omalla `id`:llä.

## Toimi {#act}

| Pyyntö | Runko |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` tai `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Osoitinsyöte näytön koordinaateissa. `drag` tekee koko eleen yhdellä pyynnöllä; `press`, `drag-move` ja `release` jakavat sen osiin. |
| `POST /ui/actions/keydown`, `keyup` | Paina näppäin pohjaan ja vapauta se. |
| `POST /ui/actions/batch` | Useita toimintoja yhdessä pyynnössä. |

`elementId` voi olla myös ohjausobjektin nimi, jos sillä on nimi, esimerkiksi `NameBox`. OpenDevelopia vastaan dokumentaatiota varten suoritettiin: `tap` ja `fill` `elementId`:llä sekä ikkunan näyttökuva sen `id`:llä. Ei suoritettu: `clear`, `focus`, `key`, `scroll`, osoitintoiminnot, `batch`, kyselyt ja `assert` sekä verkkoluettelo. Niiden rungot ovat agentin README-tiedostossa.

## Mukautetut toiminnot {#custom-actions}

| Pyyntö | Mitä se tekee |
|---|---|
| `GET /invoke/actions` | Luettelee toiminnot, jotka sovellus on merkinnyt määritteellä `[DevFlowAction]`, ja niiden parametrit. |
| `POST /invoke/actions/{name}` | Kutsuu yhtä toimintoa. Runko `{"args":[...]}`. Vastauksessa on `success`, `returnValue` ja `returnType`. |

## Varaus {#lease}

Agentti hylkää jokaisen sovellusta muuttavan pyynnön, kuten napautuksen tai mukautetun toiminnon kutsun, kunnes kutsujalla on **varaus**. Lukupyynnöt eivät vaadi varausta. Ilman varausta vastaus on tila 409, `"reason":"lease"` ja teksti "Another DevFlow session is driving this app".

Tee varaus valitsemallasi nimellä ja lähetä sama nimi otsakkeessa `X-DevFlow-Lease` jokaisessa muuttavassa pyynnössä:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Varauspyynnön vastauksessa on `"youHold": true` ja `"expiresInMs": 10000`. Varaus vapautuu, kun kymmeneen sekuntiin ei tule pyyntöä, joten pitkä tauko vaatii pyynnön `{"action":"heartbeat","leaseId":"my-script"}`. Luovuta varaus pyynnöllä `{"action":"release",...}`. `{"action":"status"}` kertoo, kenellä se on. Toinen kutsuja voi ottaa varauksen ensimmäiseltä vain käyttämällä arvoa `"force": true`.

Vastauksen teksti johtaa harhaan, kun varaus ei ole kenelläkään: se näkyy myös silloin, kun et ole tehnyt varausta. Oma sovelluksesi voi poistaa tarkistuksen käytöstä asetuksella `AgentOptions.RequireMutationLease = false`.

Varaus estää kahta kutsujaa, esimerkiksi kahta komentosarjaa, käyttämästä samaa sovellusta yhtä aikaa.
