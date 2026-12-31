---
description: Tarjoa OpenDevelopin verkkoversio omasta osoitteestasi. Miten se otetaan käyttöön Cloudflaressa, mitä toisen palvelimen on lähetettävä ja miten päivitetään.
---

# Laita verkkoversio omalle palvelimellesi

[ide.opendevelop.net](web.md) saa uuden version, kun me julkaisemme sellaisen. Jos haluat päättää itse, milloin se muuttuu, tarjoa verkkoversio omasta osoitteestasi. Se on valmiiden tiedostojen kansio säilössä [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). IDE toimii kävijän selaimessa, joten palvelin ei tarvitse .NETiä eikä tietokantaa. Vain [Git](web.md#git) tarvitsee palvelimelle pienen ohjelman, joka on valmiina Cloudflarelle.

## Valitse ensin osoite {#choose-the-address-first}

- Ota sille oma isäntänimi, kuten `ide.example.com`, ja tiedostot sen juureen. Käyttäjiesi suorittamilla ohjelmilla on sama osoite kuin IDE:llä, joten älä laita sinne toista sivustoa.
- Valitse lopullinen nimi ennen kuin muut käyttävät sitä. Selaimet säilyttävät käyttäjiesi projektit ja asetukset yhtä osoitetta varten, joten ne eivät siirry toiseen.
- Se tarvitsee HTTPS:n ja varmenteen, johon selaimet luottavat. Vain `http://localhost`, kokeiluun omalla tietokoneellasi, toimii ilman sitä.

## Ota käyttöön Cloudflaressa {#deploy-to-cloudflare}

1. Tee säilöstä haarauma (fork).
2. Muuta tiedostossa `wrangler.jsonc` kohta `routes` osoitteeksesi tai poista se käyttääksesi Cloudflaren antamaa osoitetta.
3. Luo Cloudflaren hallintapaneelissa säilöstäsi Worker, jonka nimi on `opendevelop-web`, ilman koontikomentoa ja käyttöönottokomennolla `npx wrangler deploy`.

Jokainen push ottaa sitten käyttöön kansion `site`. Voit ottaa käyttöön myös tietokoneelta, jossa on Node.js 22 tai uudempi:

```bash
npm install
npx wrangler login
npm run deploy
```

Poista käytöstä toiminnot, jotka muuttavat tiedostoja matkalla, kuten Rocket Loader ja Email Address Obfuscation.

### Git ja kirjautuminen GitHubiin {#github-app}

Säilön `server.js` välittää Gitin pyynnöt GitHubille ja vastaa osoitteisiin, jotka alkavat `/open/`. Tiedostossa `wrangler.jsonc` `GITHUB_APP_ID` ja `GITHUB_APP_NAME` nimeävät ide.opendevelop.net-sivuston sovelluksen, joka ei toimi sinun osoitteessasi. Valitse jokin:

- **Ei kirjautumista:** poista kaksi arvoa. Silloin jokainen, joka voi avata sivustosi, voi kloonata julkisia säilöjä sen kautta. Yksityiset säilöt ja `git push` eivät toimi.
- **Oma sovellus:** jokaisen on kirjauduttava, ja yksityiset säilöt sekä `git push` toimivat.
  1. [Rekisteröi GitHub-sovellus](https://github.com/settings/apps/new), jonka takaisinkutsuosoite on `https://<your address>/github/signed-in` ja säilön käyttöoikeus **Contents: Read and write**. Salli minkä tahansa tilin asentaa se, pidä käyttäjätokenien vanhentuminen päällä ja kytke webhook pois.
  2. Laita sen asiakastunnus kohtaan `GITHUB_APP_ID` ja sen julkisen osoitteen viimeinen osa kohtaan `GITHUB_APP_NAME`.
  3. Luo sovellukselle asiakassalaisuus ja lisää se Workeriin Cloudflaren hallintapaneelissa salaisuutena `GITHUB_APP_SECRET`. Älä koskaan laita sitä säilön tiedostoon.

## Käytä toista palvelinta {#use-another-server}

Mikä tahansa staattisten tiedostojen palvelin käy, jos se lähettää kansion `site` näillä otsakkeilla. Ne ovat tiedostossa `_headers`, jota Cloudflare lukee ja useimmat muut palvelimet eivät, joten lisää ne palvelimesi asetuksiin. `/open/` ja Git eivät toimi siellä, ellet suorita `server.js`-tiedostoa jollakin omalla tavallasi.

| Mille | Otsake | Miksi |
|---|---|---|
| Jokainen tiedosto | `Cross-Origin-Opener-Policy: same-origin` | Sivu jakaa muistia työsäikeidensä kanssa |
| Jokainen tiedosto | `Cross-Origin-Embedder-Policy: require-corp` | Sama syy |
| `.wasm`-tiedostot | `Content-Type: application/wasm` | Selain kääntää ne niiden saapuessa |
| `parts` kansiossa `v-...` | `Content-Encoding: zstd` | Nämä tiedostot on jo pakattu. Palvelimen ei pidä pakata niitä uudelleen |
| `index.html` | `Cache-Control: no-cache` | Selain pyytää uutta versiota joka kerta |
| Kansio `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Sen tiedostot eivät muutu koskaan. Uudella versiolla on uusi kansio |

Puuttuvan tiedoston on saatava vastaus 404 ilman viimeistä otsaketta. Muuten selain säilyttäisi sen vastauksen.

## Tarkista se {#check-it}

Avaa osoitteesi Chromessa tai Edgessä. Jos kaksi `Cross-Origin`-otsaketta puuttuu, sivu kertoo sen ennen kuin suuri lataus alkaa. Avaa sitten esimerkki `Menu` ja paina Ctrl+F5, kuten kohdassa [Kokeile esimerkkiä](web.md#try-a-sample). Tämä testaa myös .NET SDK:n, jonka selain lataa vasta silloin.

## Päivitä {#update}

Ota säilön uudet commitit haaraumaasi. Toisella palvelimella kopioi ensin uusi `v-...`-kansio ja viimeiseksi `index.html`, jotta kukaan ei saa sivua, jonka tiedostot eivät ole vielä siellä. Jätä vanha kansio joksikin aikaa paikalleen vielä auki olevia välilehtiä varten.

## Mistä olet vastuussa {#what-you-are-responsible-for}

Ylläpidät tätä palvelinta, joten sen lokit ja tietosuojaseloste ovat sinun asiasi. Gitin yhteydessä käyttäjiesi koodi ja kirjautuminen kulkevat sen kautta. Tämän sivuston [tietosuojasivu](../privacy.md#opendevelop-in-the-browser) koskee vain ide.opendevelop.net-sivustoa. Käyttäjiesi selaimet ottavat myös yhteyttä nuget.orgiin tai heidän lisäämiinsä pakettilähteisiin, kun paketteja palautetaan.

Sivuston kaiken sisällön lisenssit ovat sen kansiossa `licenses`. Jätä kansio paikalleen.

Tämä sivu noudattaa säilön README-tiedostoa ja muita tiedostoja. En ottanut itse kopiota käyttöön.
