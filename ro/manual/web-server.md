---
description: Serviți versiunea web a OpenDevelop de la o adresă proprie. Cum se implementează în Cloudflare, ce trebuie să trimită un alt server și cum se actualizează.
---

# Puneți versiunea web pe propriul server

[ide.opendevelop.net](web.md) primește o versiune nouă când publicăm una. Pentru a hotărî singuri când se schimbă, serviți versiunea web de la propria adresă. Este un folder de fișiere gata făcute, în depozitul [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). IDE-ul rulează în browserul vizitatorului, așa că serverul nu are nevoie de .NET și nici de bază de date. Numai [Git](web.md#git) are nevoie de un mic program pe server, pregătit pentru Cloudflare.

## Alegeți mai întâi adresa {#choose-the-address-first}

- Luați un nume de gazdă propriu, cum ar fi `ide.example.com`, cu fișierele la rădăcina lui. Programele pe care le rulează utilizatorii au aceeași adresă ca IDE-ul, așa că nu puneți acolo alt site.
- Alegeți numele final înainte ca alții să îl folosească. Browserele păstrează proiectele și setările utilizatorilor pentru o singură adresă, așa că ele nu se mută la alta.
- Are nevoie de HTTPS cu un certificat în care browserele au încredere. Numai `http://localhost`, pentru o probă pe propriul calculator, funcționează fără el.

## Implementare în Cloudflare {#deploy-to-cloudflare}

1. Faceți fork depozitului.
2. În `wrangler.jsonc`, schimbați `routes` la adresa dumneavoastră sau scoateți-o pentru a folosi adresa pe care v-o dă Cloudflare.
3. În panoul de control Cloudflare, creați un Worker din depozitul dumneavoastră, cu numele `opendevelop-web`, fără comandă de compilare și cu comanda de implementare `npx wrangler deploy`.

Fiecare push implementează apoi folderul `site`. Puteți implementa și de pe un calculator cu Node.js 22 sau mai nou:

```bash
npm install
npx wrangler login
npm run deploy
```

Dezactivați ce modifică fișierele pe drum, cum ar fi Rocket Loader și Email Address Obfuscation.

### Git și conectarea la GitHub {#github-app}

`server.js` din depozit transmite cererile Git către GitHub și răspunde la adresele care încep cu `/open/`. În `wrangler.jsonc`, `GITHUB_APP_ID` și `GITHUB_APP_NAME` numesc aplicația ide.opendevelop.net, care nu funcționează pentru adresa dumneavoastră. Alegeți una:

- **Fără conectare:** scoateți cele două valori. Atunci oricine poate deschide site-ul poate clona depozite publice prin el. Depozitele private și `git push` nu funcționează.
- **O aplicație proprie:** toată lumea trebuie să se conecteze, iar depozitele private și `git push` funcționează.
  1. [Înregistrați o GitHub App](https://github.com/settings/apps/new) cu adresa de callback `https://<your address>/github/signed-in` și permisiunea de depozit **Contents: Read and write**. Permiteți oricărui cont să o instaleze, lăsați activă expirarea token-urilor de utilizator și dezactivați webhook-ul.
  2. Puneți ID-ul ei de client în `GITHUB_APP_ID` și ultima parte a adresei ei publice în `GITHUB_APP_NAME`.
  3. Creați un secret de client pentru aplicație și adăugați-l la Worker în panoul de control Cloudflare ca secretul `GITHUB_APP_SECRET`. Nu îl puneți niciodată într-un fișier al depozitului.

## Folosiți alt server {#use-another-server}

Orice server de fișiere statice funcționează dacă trimite folderul `site` cu aceste antete. Sunt în fișierul `_headers`, pe care îl citește Cloudflare, dar nu și majoritatea celorlalte servere, așa că introduceți-le în configurația serverului. `/open/` și Git nu funcționează acolo, dacă nu rulați `server.js` într-un mod propriu.

| Pentru | Antet | De ce |
|---|---|---|
| Fiecare fișier | `Cross-Origin-Opener-Policy: same-origin` | Pagina partajează memorie cu workerii ei |
| Fiecare fișier | `Cross-Origin-Embedder-Policy: require-corp` | La fel |
| Fișiere `.wasm` | `Content-Type: application/wasm` | Browserul le compilează în timp ce sosesc |
| `parts` din folderul `v-...` | `Content-Encoding: zstd` | Aceste fișiere sunt deja comprimate. Serverul nu trebuie să le comprime din nou |
| `index.html` | `Cache-Control: no-cache` | Browserul cere de fiecare dată o versiune nouă |
| Folderul `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Fișierele lui nu se schimbă niciodată. O versiune nouă are un folder nou |

Un fișier lipsă trebuie să primească răspunsul 404, fără ultimul antet. Altfel browserul ar păstra acel răspuns.

## Verificați {#check-it}

Deschideți adresa în Chrome sau Edge. Dacă lipsesc cele două antete `Cross-Origin`, pagina o spune înainte de începerea descărcării mari. Apoi deschideți exemplul `Menu` și apăsați Ctrl+F5, ca în [Încercați un exemplu](web.md#try-a-sample). Aceasta testează și SDK-ul .NET, pe care browserul îl descarcă abia atunci.

## Actualizare {#update}

Preluați commit-urile noi ale depozitului în fork-ul dumneavoastră. Pe alt server, copiați mai întâi noul folder `v-...` și `index.html` la urmă, astfel încât nimeni să nu primească o pagină ale cărei fișiere nu sunt încă acolo. Lăsați vechiul folder un timp, pentru filele încă deschise.

## De ce răspundeți {#what-you-are-responsible-for}

Dumneavoastră rulați acest server, așa că jurnalele și nota de confidențialitate țin de dumneavoastră. Cu Git, codul și conectarea utilizatorilor trec prin el. [Pagina de confidențialitate](../privacy.md#opendevelop-in-the-browser) a acestui site se referă numai la ide.opendevelop.net. Browserele utilizatorilor contactează și nuget.org, sau sursele de pachete pe care le-au adăugat, când se restaurează pachetele.

Licențele a tot ce este în site sunt în folderul lui `licenses`. Lăsați acel folder la locul lui.

Această pagină urmează README-ul și fișierele depozitului. Nu am implementat eu însumi o copie.
