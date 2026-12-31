# Evidenziazione e completamento per Dockerfile

Fa parte del componente aggiuntivo Container Manager, uno dei [componenti aggiuntivi extra](extra-addins.md), e richiede OpenDevelop 6.0.0 o successivo.

OpenDevelop colora i Dockerfile con il solo componente aggiuntivo. Completamento, descrizioni al passaggio del mouse, problemi, formattazione e struttura richiedono un server di linguaggio, che OpenDevelop non installa. Docker non serve.

## Quali file {#which-files}

Il componente aggiuntivo riconosce questi nomi, con qualsiasi combinazione di maiuscole e minuscole:

- `Dockerfile` e `Dockerfile.*`
- `Containerfile` e `Containerfile.*`
- `*.dockerfile` e `*.containerfile`

Un file la cui estensione appartiene a un altro linguaggio resta a quel linguaggio. `Dockerfile.cs` è un file C#.

## Che cosa offre il server di linguaggio {#what-the-language-server-gives-you}

Con il server di linguaggio, un Dockerfile ha quanto segue:

- Problemi, nell'**Elenco errori** e come sottolineature ondulate. Scompaiono quando il testo viene corretto.
- Completamento, su richiesta e mentre digiti.
- Descrizioni al passaggio del mouse.
- Vai alla definizione. Su `COPY --from=build`, va allo stage chiamato `build`.
- Formattazione, che fa rientrare le righe di continuazione.
- Colorazione semantica.
- Il riquadro **Struttura**.
- Rinomina. Posiziona il cursore sul nome di uno stage e premi Ctrl+R, oppure usa il menu **Cerca**. La dichiarazione e i suoi usi, come `COPY --from=...`, cambiano insieme. Il nuovo nome può contenere `-` o `.` solo se li contiene il vecchio nome.
- Correzioni rapide. La lampadina accanto al cursore offre le correzioni del server, ad esempio cambiare `from` in maiuscolo.

Trova riferimenti non è disponibile, perché questo server non lo offre.

## Installare il server di linguaggio {#install-the-language-server}

Servono due cose:

1. [Node.js](https://nodejs.org).
2. Il pacchetto npm `dockerfile-language-server-nodejs`, il cui comando è `docker-langserver`. È il [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server), con licenza MIT.

Installa Node.js, poi esegui:

```bash
npm install --global dockerfile-language-server-nodejs
```

Dopo di che, apri di nuovo un Dockerfile qualsiasi. Non è necessario riavviare OpenDevelop.

## Dove cerca OpenDevelop {#where-opendevelop-looks}

OpenDevelop cerca il server in quest'ordine e si ferma al primo posto che lo ha:

1. La variabile di ambiente `OD_DOCKERFILE_LSP_BIN`, che contiene il percorso completo del server. Quando è impostata, non viene cercato nient'altro.
2. Il `PATH`.
3. Su macOS e Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` e le versioni di `nvm`. Su Windows: `%APPDATA%\npm` e `Program Files\nodejs`.

OpenDevelop esegue il server con il `node` che trova accanto. Così `nvm` funziona, e non devi avviare OpenDevelop da un terminale.

## Se non viene trovato {#if-it-is-not-found}

Aprendo un Dockerfile, in tal caso, viene aggiunto all'**Elenco errori** un messaggio, non un errore. La sua origine è **Container Manager** e dice se manca Node.js o il pacchetto npm. La colorazione funziona comunque.

Scegli **Apri collegamento della Guida** nel menu contestuale del messaggio per arrivare a questa pagina. Installa ciò che manca, come sopra, e apri di nuovo un Dockerfile.

## Che cosa è stato provato {#what-was-tried}

Su macOS con Apple silicon, con `dockerfile-language-server-nodejs` 0.15.0 trovato nel `PATH`, nell'IDE: problemi, completamento, descrizioni al passaggio del mouse, Vai alla definizione, formattazione, colorazione semantica e il riquadro **Struttura** hanno funzionato, anche in un file chiamato `Dockerfile.dev`. La lampadina ha applicato una correzione nell'editor. Uno stage è stato rinominato nella sua dichiarazione e nel suo uso. Quella rinomina è passata per il servizio di linguaggio; la finestra di dialogo di rinomina non è stata provata. Il messaggio per un server mancante, il suo collegamento e l'individuazione del server senza riavvio sono stati provati con un sostituto del server.

Su Linux sono stati superati solo i test della ricerca del server, in un contenitore. L'IDE non vi è stato provato. Su Windows gli sviluppatori hanno visto i colori, ma nessuno ha provato il server di linguaggio.
