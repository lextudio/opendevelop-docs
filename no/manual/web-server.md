---
description: Server nettversjonen av OpenDevelop fra din egen adresse. Hvordan du distribuerer den til Cloudflare, hva en annen server må sende, og hvordan du oppdaterer.
---

# Legge nettversjonen på din egen server

[ide.opendevelop.net](web.md) får en ny versjon når vi publiserer en. For å bestemme selv når den endres serverer du nettversjonen fra din egen adresse. Den er en mappe med ferdige filer, i repositoriet [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). IDE-en kjører i nettleseren til den besøkende, så serveren trenger verken .NET eller en database. Bare [Git](web.md#git) trenger et lite program på serveren, som er klart for Cloudflare.

## Velge adressen først {#choose-the-address-first}

- Bruk et eget vertsnavn, for eksempel `ide.example.com`, med filene i roten. Programmene brukerne dine kjører, har samme adresse som IDE-en, så ikke legg et annet nettsted der.
- Velg det endelige navnet før andre bruker det. Nettlesere oppbevarer prosjektene og innstillingene til brukerne dine for én adresse, så de flyttes ikke til en annen.
- Den trenger HTTPS med et sertifikat nettleserne stoler på. Bare `http://localhost`, for å prøve på din egen datamaskin, virker uten.

## Distribuere til Cloudflare {#deploy-to-cloudflare}

1. Lag en fork av repositoriet.
2. I `wrangler.jsonc` endrer du `routes` til adressen din, eller tar den ut for å bruke adressen Cloudflare gir deg.
3. I Cloudflares kontrollpanel oppretter du en Worker fra repositoriet ditt, med navnet `opendevelop-web`, ingen byggekommando og distribusjonskommandoen `npx wrangler deploy`.

Hver push distribuerer da mappen `site`. Du kan også distribuere fra en datamaskin med Node.js 22 eller nyere:

```bash
npm install
npx wrangler login
npm run deploy
```

Slå av det som endrer filer på veien, for eksempel Rocket Loader og Email Address Obfuscation.

### Git og påloggingen hos GitHub {#github-app}

`server.js` i repositoriet sender Gits forespørsler videre til GitHub og svarer på adressene som begynner med `/open/`. I `wrangler.jsonc` navngir `GITHUB_APP_ID` og `GITHUB_APP_NAME` appen til ide.opendevelop.net, som ikke virker for adressen din. Velg ett av disse:

- **Ingen pålogging:** ta ut de to verdiene. Da kan alle som kan åpne nettstedet ditt, klone offentlige repositorier gjennom det. Private repositorier og `git push` virker ikke.
- **En egen app:** alle må logge på, og private repositorier og `git push` virker.
  1. [Registrer en GitHub App](https://github.com/settings/apps/new) med tilbakekallingsadressen `https://<your address>/github/signed-in` og repositorietillatelsen **Contents: Read and write**. La hvilken som helst konto installere den, behold utløpet av brukertokener på, og slå av webhooken.
  2. Sett klient-ID-en i `GITHUB_APP_ID` og den siste delen av den offentlige adressen i `GITHUB_APP_NAME`.
  3. Opprett en klienthemmelighet for appen, og legg den til i Workeren i Cloudflares kontrollpanel som hemmeligheten `GITHUB_APP_SECRET`. Legg den aldri i en fil i repositoriet.

## Bruke en annen server {#use-another-server}

Hvilken som helst server for statiske filer virker hvis den sender mappen `site` med disse headerne. De står i filen `_headers`, som Cloudflare leser, men de fleste andre servere ikke gjør, så legg dem inn i konfigurasjonen til serveren din. `/open/` og Git virker ikke der, med mindre du kjører `server.js` på din egen måte.

| For | Header | Hvorfor |
|---|---|---|
| Hver fil | `Cross-Origin-Opener-Policy: same-origin` | Siden deler minne med workerne sine |
| Hver fil | `Cross-Origin-Embedder-Policy: require-corp` | Det samme |
| `.wasm`-filer | `Content-Type: application/wasm` | Nettleseren kompilerer dem mens de kommer |
| `parts` i mappen `v-...` | `Content-Encoding: zstd` | Disse filene er allerede komprimert. Serveren må ikke komprimere dem på nytt |
| `index.html` | `Cache-Control: no-cache` | Nettleseren spør etter en ny versjon hver gang |
| Mappen `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Filene i den endres aldri. En ny versjon har en ny mappe |

En manglende fil må få svaret 404, uten den siste headeren. Ellers ville nettleseren beholdt det svaret.

## Kontrollere det {#check-it}

Åpne adressen din i Chrome eller Edge. Hvis de to `Cross-Origin`-headerne mangler, sier siden fra før den store nedlastingen starter. Åpne deretter eksemplet `Menu` og trykk på Ctrl+F5, som i [Prøve et eksempel](web.md#try-a-sample). Dette tester også .NET SDK, som nettleseren først da laster ned.

## Oppdatere {#update}

Ta de nye commitene fra repositoriet inn i forken din. På en annen server kopierer du den nye `v-...`-mappen først og `index.html` til slutt, slik at ingen får en side der filene ikke er på plass ennå. La den gamle mappen ligge en stund, for fanene som fortsatt er åpne.

## Hva du har ansvaret for {#what-you-are-responsible-for}

Du driver denne serveren, så loggene og personvernerklæringen er din sak. Med Git går koden og påloggingen til brukerne dine gjennom den. [Personvernsiden](../privacy.md#opendevelop-in-the-browser) på dette nettstedet handler bare om ide.opendevelop.net. Nettleserne til brukerne dine kontakter også nuget.org, eller pakkekildene de har lagt til, når pakker gjenopprettes.

Lisensene for alt på nettstedet ligger i mappen `licenses`. La den mappen ligge.

Denne siden følger README-filen og filene i repositoriet. Jeg distribuerte ikke en kopi selv.
