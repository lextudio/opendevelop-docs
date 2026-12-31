---
description: Bied de webversie van OpenDevelop aan vanaf een eigen adres. Hoe u haar op Cloudflare implementeert, wat een andere server moet meesturen en hoe u bijwerkt.
---

# De webversie op uw eigen server zetten

[ide.opendevelop.net](web.md) krijgt een nieuwe versie wanneer wij er een publiceren. Om zelf te beslissen wanneer ze verandert, biedt u de webversie vanaf uw eigen adres aan. Het is een map met kant-en-klare bestanden, in de opslagplaats [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). De IDE draait in de browser van de bezoeker, dus de server heeft geen .NET en geen database nodig. Alleen [Git](web.md#git) heeft een klein programma op de server nodig, dat klaar is voor Cloudflare.

## Kies eerst het adres {#choose-the-address-first}

- Neem een eigen hostnaam, zoals `ide.example.com`, met de bestanden in de hoofdmap ervan. De programma’s die uw gebruikers uitvoeren, hebben hetzelfde adres als de IDE, dus zet daar geen andere site.
- Kies de definitieve naam voordat anderen haar gebruiken. Browsers bewaren de projecten en instellingen van uw gebruikers voor één adres, dus die verhuizen niet naar een ander.
- Er is HTTPS met een door de browsers vertrouwd certificaat nodig. Alleen `http://localhost`, om het op uw eigen computer uit te proberen, werkt zonder.

## Implementeren op Cloudflare {#deploy-to-cloudflare}

1. Fork de opslagplaats.
2. Wijzig in `wrangler.jsonc` `routes` naar uw adres, of haal het eruit om het adres te gebruiken dat Cloudflare u geeft.
3. Maak in het dashboard van Cloudflare een Worker uit uw opslagplaats, met de naam `opendevelop-web`, zonder buildopdracht, en met de implementatieopdracht `npx wrangler deploy`.

Elke push implementeert dan de map `site`. U kunt ook vanaf een computer met Node.js 22 of nieuwer implementeren:

```bash
npm install
npx wrangler login
npm run deploy
```

Schakel uit wat bestanden onderweg verandert, zoals Rocket Loader en Email Address Obfuscation.

### Git en de aanmelding bij GitHub {#github-app}

`server.js` in de opslagplaats geeft de verzoeken van Git door aan GitHub en beantwoordt de adressen die met `/open/` beginnen. In `wrangler.jsonc` noemen `GITHUB_APP_ID` en `GITHUB_APP_NAME` de app van ide.opendevelop.net, die niet werkt voor uw adres. Kies er een:

- **Geen aanmelding:** haal de twee waarden eruit. Iedereen die uw site kan openen, kan dan openbare opslagplaatsen erdoorheen klonen. Privéopslagplaatsen en `git push` werken niet.
- **Een eigen app:** iedereen moet zich aanmelden, en privéopslagplaatsen en `git push` werken.
  1. [Registreer een GitHub App](https://github.com/settings/apps/new) met het callbackadres `https://<your address>/github/signed-in` en de machtiging voor opslagplaatsen **Contents: Read and write**. Laat elk account haar installeren, houd de vervaldatum van gebruikerstokens aan en zet de webhook uit.
  2. Zet de client-ID ervan in `GITHUB_APP_ID` en het laatste deel van het openbare adres in `GITHUB_APP_NAME`.
  3. Maak een clientgeheim voor de app en voeg het in het dashboard van Cloudflare als geheim `GITHUB_APP_SECRET` aan de Worker toe. Zet het nooit in een bestand van de opslagplaats.

## Een andere server gebruiken {#use-another-server}

Elke server voor statische bestanden werkt als hij de map `site` met deze headers verstuurt. Ze staan in het bestand `_headers`, dat Cloudflare leest en de meeste andere servers niet, dus voer ze in de configuratie van uw server in. `/open/` en Git werken daar niet, tenzij u `server.js` op een of andere eigen manier uitvoert.

| Voor | Header | Waarom |
|---|---|---|
| Elk bestand | `Cross-Origin-Opener-Policy: same-origin` | De pagina deelt geheugen met haar workers |
| Elk bestand | `Cross-Origin-Embedder-Policy: require-corp` | Hetzelfde |
| `.wasm`-bestanden | `Content-Type: application/wasm` | De browser compileert ze terwijl ze binnenkomen |
| `parts` in de map `v-...` | `Content-Encoding: zstd` | Deze bestanden zijn al gecomprimeerd. De server mag ze niet opnieuw comprimeren |
| `index.html` | `Cache-Control: no-cache` | De browser vraagt elke keer om een nieuwe versie |
| De map `v-...` | `Cache-Control: public, max-age=31536000, immutable` | De bestanden ervan veranderen nooit. Een nieuwe versie heeft een nieuwe map |

Een ontbrekend bestand moet het antwoord 404 krijgen, zonder de laatste header. Anders zou de browser dat antwoord bewaren.

## Controleren {#check-it}

Open uw adres in Chrome of Edge. Als de twee `Cross-Origin`-headers ontbreken, zegt de pagina dat voordat de grote download begint. Open daarna het voorbeeld `Menu` en druk op Ctrl+F5, zoals in [Een voorbeeld uitproberen](web.md#try-a-sample). Dit test ook de .NET SDK, die de browser pas dan downloadt.

## Bijwerken {#update}

Haal de nieuwe commits van de opslagplaats in uw fork. Kopieer op een andere server eerst de nieuwe map `v-...` en `index.html` als laatste, zodat niemand een pagina krijgt waarvan de bestanden er nog niet zijn. Laat de oude map een tijdje staan, voor de tabbladen die nog open zijn.

## Waarvoor u verantwoordelijk bent {#what-you-are-responsible-for}

U beheert deze server, dus de logboeken en de privacyverklaring ervan zijn uw zaak. Met Git gaan de code en de aanmelding van uw gebruikers erdoorheen. De [privacypagina](../privacy.md#opendevelop-in-the-browser) van deze site gaat alleen over ide.opendevelop.net. De browsers van uw gebruikers nemen ook contact op met nuget.org, of met de pakketbronnen die ze hebben toegevoegd, wanneer pakketten worden hersteld.

De licenties van alles in de site staan in de map `licenses`. Laat die map staan.

Deze pagina volgt de README en de bestanden van de opslagplaats. Ik heb zelf geen kopie geïmplementeerd.
