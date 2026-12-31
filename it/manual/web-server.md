---
description: Pubblica la versione web di OpenDevelop da un indirizzo tuo. Come distribuirla su Cloudflare, che cosa deve inviare un altro server e come aggiornarla.
---

# Mettere la versione web sul proprio server

[ide.opendevelop.net](web.md) riceve una nuova versione quando ne pubblichiamo una. Per decidere tu quando cambia, pubblica la versione web dal tuo indirizzo. È una cartella di file già pronti, nel repository [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). L'IDE viene eseguito nel browser del visitatore, quindi il server non richiede .NET né database. Solo [Git](web.md#git) richiede un piccolo programma sul server, già pronto per Cloudflare.

## Scegliere prima l'indirizzo {#choose-the-address-first}

- Usa un nome host dedicato, come `ide.example.com`, con i file nella sua radice. I programmi che i tuoi utenti eseguono hanno lo stesso indirizzo dell'IDE, quindi non metterci un altro sito.
- Scegli il nome definitivo prima che altri lo usino. I browser conservano i progetti e le impostazioni dei tuoi utenti per un solo indirizzo, quindi non si trasferiscono in un altro.
- Serve HTTPS con un certificato attendibile per i browser. Solo `http://localhost`, per una prova sul tuo computer, funziona senza.

## Distribuire su Cloudflare {#deploy-to-cloudflare}

1. Crea un fork del repository.
2. In `wrangler.jsonc`, cambia `routes` con il tuo indirizzo, oppure toglilo per usare l'indirizzo che ti dà Cloudflare.
3. Nella dashboard di Cloudflare, crea un Worker dal tuo repository, con il nome `opendevelop-web`, nessun comando di compilazione e il comando di distribuzione `npx wrangler deploy`.

Ogni push distribuisce quindi la cartella `site`. Puoi anche distribuire da un computer con Node.js 22 o successivo:

```bash
npm install
npx wrangler login
npm run deploy
```

Disattiva ciò che modifica i file durante il trasferimento, come Rocket Loader ed Email Address Obfuscation.

### Git e l'accesso a GitHub {#github-app}

`server.js` nel repository inoltra le richieste di Git a GitHub e risponde agli indirizzi che iniziano con `/open/`. In `wrangler.jsonc`, `GITHUB_APP_ID` e `GITHUB_APP_NAME` indicano l'app di ide.opendevelop.net, che non funziona per il tuo indirizzo. Scegli una possibilità:

- **Nessun accesso:** togli i due valori. Allora chiunque possa aprire il tuo sito può clonare repository pubblici attraverso di esso. I repository privati e `git push` non funzionano.
- **Un'app tua:** tutti devono accedere, e i repository privati e `git push` funzionano.
  1. [Registra una GitHub App](https://github.com/settings/apps/new) con l'indirizzo di callback `https://<your address>/github/signed-in` e l'autorizzazione sui repository **Contents: Read and write**. Consenti a qualsiasi account di installarla, mantieni la scadenza dei token utente e disattiva il webhook.
  2. Inserisci il suo ID client in `GITHUB_APP_ID` e l'ultima parte del suo indirizzo pubblico in `GITHUB_APP_NAME`.
  3. Crea un client secret per l'app e aggiungilo al Worker nella dashboard di Cloudflare come segreto `GITHUB_APP_SECRET`. Non metterlo mai in un file del repository.

## Usare un altro server {#use-another-server}

Qualsiasi server di file statici funziona se invia la cartella `site` con queste intestazioni. Sono nel file `_headers`, che Cloudflare legge e la maggior parte degli altri server no, quindi inseriscile nella configurazione del tuo server. Lì `/open/` e Git non funzionano, a meno che tu non esegua `server.js` in un modo tuo.

| Per | Intestazione | Perché |
|---|---|---|
| Ogni file | `Cross-Origin-Opener-Policy: same-origin` | La pagina condivide memoria con i suoi worker |
| Ogni file | `Cross-Origin-Embedder-Policy: require-corp` | Lo stesso |
| File `.wasm` | `Content-Type: application/wasm` | Il browser li compila mentre arrivano |
| `parts` nella cartella `v-...` | `Content-Encoding: zstd` | Questi file sono già compressi. Il server non deve comprimerli di nuovo |
| `index.html` | `Cache-Control: no-cache` | Il browser chiede ogni volta se c'è una nuova versione |
| La cartella `v-...` | `Cache-Control: public, max-age=31536000, immutable` | I suoi file non cambiano mai. Una nuova versione ha una nuova cartella |

Un file mancante deve ricevere la risposta 404, senza l'ultima intestazione. Altrimenti il browser conserverebbe quella risposta.

## Verificare {#check-it}

Apri il tuo indirizzo in Chrome o Edge. Se mancano le due intestazioni `Cross-Origin`, la pagina lo dice prima di iniziare il grande download. Poi apri l'esempio `Menu` e premi Ctrl+F5, come in [Provare un esempio](web.md#try-a-sample). Questo verifica anche il .NET SDK, che il browser scarica solo in quel momento.

## Aggiornare {#update}

Porta i nuovi commit del repository nel tuo fork. Su un altro server, copia prima la nuova cartella `v-...` e `index.html` per ultimo, in modo che nessuno riceva una pagina i cui file non sono ancora presenti. Lascia per un po' la vecchia cartella, per le schede ancora aperte.

## Di che cosa sei responsabile {#what-you-are-responsible-for}

Sei tu a gestire questo server, quindi i suoi log e la sua informativa sulla privacy sono affari tuoi. Con Git, il codice e l'accesso dei tuoi utenti passano attraverso di esso. La [pagina sulla privacy](../privacy.md#opendevelop-in-the-browser) di questo sito riguarda solo ide.opendevelop.net. I browser dei tuoi utenti contattano anche nuget.org, o le origini dei pacchetti che hanno aggiunto, quando i pacchetti vengono ripristinati.

Le licenze di tutto ciò che è nel sito sono nella sua cartella `licenses`. Lascia quella cartella al suo posto.

Questa pagina segue il README e i file del repository. Non ne ho distribuito una copia io stesso.
