---
description: Leverera webbversionen av OpenDevelop från en egen adress. Hur du distribuerar den till Cloudflare, vad en annan server måste skicka och hur du uppdaterar.
---

# Lägg webbversionen på din egen server

[ide.opendevelop.net](web.md) får en ny version när vi publicerar en. För att själv bestämma när den ändras levererar du webbversionen från din egen adress. Den är en mapp med färdiga filer, i lagringsplatsen [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). Utvecklingsmiljön körs i besökarens webbläsare, så servern behöver varken .NET eller någon databas. Endast [Git](web.md#git) kräver ett litet program på servern, som är färdigt för Cloudflare.

## Välj adressen först {#choose-the-address-first}

- Ta ett eget värdnamn, till exempel `ide.example.com`, med filerna i dess rot. Programmen som dina användare kör har samma adress som utvecklingsmiljön, så lägg inte någon annan webbplats där.
- Välj det slutliga namnet innan andra använder det. Webbläsare behåller dina användares projekt och inställningar för en adress, så de flyttas inte till en annan.
- Den behöver HTTPS med ett certifikat som webbläsarna litar på. Endast `http://localhost`, för ett prov på din egen dator, fungerar utan det.

## Distribuera till Cloudflare {#deploy-to-cloudflare}

1. Skapa en fork av lagringsplatsen.
2. I `wrangler.jsonc` ändrar du `routes` till din adress, eller tar bort den för att använda adressen som Cloudflare ger dig.
3. I Cloudflares instrumentpanel skapar du en Worker från din lagringsplats, med namnet `opendevelop-web`, inget byggkommando och distributionskommandot `npx wrangler deploy`.

Varje push distribuerar sedan mappen `site`. Du kan även distribuera från en dator med Node.js 22 eller senare:

```bash
npm install
npx wrangler login
npm run deploy
```

Stäng av sådant som ändrar filer på vägen, till exempel Rocket Loader och Email Address Obfuscation.

### Git och inloggningen hos GitHub {#github-app}

`server.js` i lagringsplatsen skickar Gits förfrågningar vidare till GitHub och besvarar de adresser som börjar med `/open/`. I `wrangler.jsonc` namnger `GITHUB_APP_ID` och `GITHUB_APP_NAME` appen för ide.opendevelop.net, som inte fungerar för din adress. Välj ett av följande:

- **Ingen inloggning:** ta bort de två värdena. Då kan alla som kan öppna din webbplats klona publika lagringsplatser genom den. Privata lagringsplatser och `git push` fungerar inte.
- **En egen app:** alla måste logga in, och privata lagringsplatser och `git push` fungerar.
  1. [Registrera en GitHub App](https://github.com/settings/apps/new) med återanropsadressen `https://<your address>/github/signed-in` och lagringsplatsbehörigheten **Contents: Read and write**. Låt vilket konto som helst installera den, låt utgångstiden för användartokens vara på och stäng av webhooken.
  2. Sätt in dess klient-ID i `GITHUB_APP_ID` och den sista delen av dess publika adress i `GITHUB_APP_NAME`.
  3. Skapa en klienthemlighet för appen och lägg till den i Workern i Cloudflares instrumentpanel som hemligheten `GITHUB_APP_SECRET`. Lägg den aldrig i en fil i lagringsplatsen.

## Använd en annan server {#use-another-server}

Vilken server för statiska filer som helst fungerar om den skickar mappen `site` med dessa huvuden. De finns i filen `_headers`, som Cloudflare läser och de flesta andra servrar inte gör, så ange dem i din servers konfiguration. `/open/` och Git fungerar inte där, om du inte kör `server.js` på något eget sätt.

| För | Huvud | Varför |
|---|---|---|
| Varje fil | `Cross-Origin-Opener-Policy: same-origin` | Sidan delar minne med sina workers |
| Varje fil | `Cross-Origin-Embedder-Policy: require-corp` | Detsamma |
| `.wasm`-filer | `Content-Type: application/wasm` | Webbläsaren kompilerar dem medan de anländer |
| `parts` i mappen `v-...` | `Content-Encoding: zstd` | Dessa filer är redan komprimerade. Servern får inte komprimera dem igen |
| `index.html` | `Cache-Control: no-cache` | Webbläsaren frågar efter en ny version varje gång |
| Mappen `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Dess filer ändras aldrig. En ny version har en ny mapp |

En saknad fil måste få svaret 404, utan det sista huvudet. Annars skulle webbläsaren behålla det svaret.

## Kontrollera den {#check-it}

Öppna din adress i Chrome eller Edge. Om de två `Cross-Origin`-huvudena saknas säger sidan det innan den stora nedladdningen börjar. Öppna sedan exemplet `Menu` och tryck på Ctrl+F5, som i [Prova ett exempel](web.md#try-a-sample). Detta testar även .NET SDK, som webbläsaren laddar ned först då.

## Uppdatera {#update}

Hämta lagringsplatsens nya commits till din fork. På en annan server kopierar du den nya mappen `v-...` först och `index.html` sist, så att ingen får en sida vars filer inte finns på plats ännu. Låt den gamla mappen ligga kvar ett tag, för de flikar som fortfarande är öppna.

## Vad du ansvarar för {#what-you-are-responsible-for}

Du driver den här servern, så dess loggar och dess integritetsmeddelande är din sak. Med Git passerar dina användares kod och inloggning genom den. Den här webbplatsens [integritetssida](../privacy.md#opendevelop-in-the-browser) handlar endast om ide.opendevelop.net. Dina användares webbläsare kontaktar även nuget.org, eller de paketkällor som de har lagt till, när paket återställs.

Licenserna för allt i webbplatsen finns i dess mapp `licenses`. Låt den mappen ligga kvar.

Den här sidan följer README-filen och filerna i lagringsplatsen. Jag har inte själv distribuerat någon kopia.
