# Privacy

Questa pagina riguarda il sito web [opendevelop.net](https://opendevelop.net), gestito da LeXtudio Inc. Non riguarda il programma OpenDevelop che installi. Ultima modifica il 26 dicembre 2026.

## Google Analytics, solo se accetti {#google-analytics-only-if-you-accept}

Vorremmo sapere quali pagine vengono lette, per poterle migliorare. Il sito usa a questo scopo Google Analytics, tramite Google Tag Manager, ma solo dopo che scegli **Accetta**. Prima di allora, e se scegli **Rifiuta**, il tuo browser non contatta Google per questo sito e il sito non imposta cookie.

Se accetti:

- Google riceve le pagine che apri, fin dove scorri e i link e i download che scegli, con il tipo di browser e dispositivo, la posizione approssimativa e il tuo indirizzo IP.
- Il tuo browser memorizza i cookie `_ga` e `_ga_4NTTFFSEWG` per un massimo di due anni. Permettono di riconoscere le visite dello stesso browser.
- Google può trattare i dati negli Stati Uniti e in altri paesi. Vedi [come Google usa questi dati](https://policies.google.com/technologies/partner-sites).

Vediamo statistiche, non il tuo nome.

## Modificare la scelta {#change-your-choice}

Puoi cambiare la tua scelta in qualsiasi momento: <CookieSettings />. Se scegli **Rifiuta** dopo aver accettato, il sito interrompe Google Analytics ed elimina i suoi cookie.

Il tuo browser ricorda la scelta nella sua archiviazione locale. Non ci viene inviata. Se elimini i dati di questo sito nel browser, il sito chiede di nuovo.

## Cloudflare {#cloudflare}

Cloudflare distribuisce questo sito. Come ogni server web, riceve il tuo indirizzo IP e l'indirizzo della pagina che richiedi. Vedi l'[informativa sulla privacy di Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop nel browser {#opendevelop-in-the-browser}

La versione web viene eseguita nel tuo browser all'indirizzo [ide.opendevelop.net](https://ide.opendevelop.net/). L'IDE funziona nel tuo browser e non ci invia il tuo codice. Solo quando usi Git con GitHub, ciò che cloni e di cui esegui il push passa attraverso il nostro server. Questa sezione riguarda solo quell'indirizzo. Se usi la versione web sul [server di qualcun altro](manual/web-server.md), chiedi a chi lo gestisce.

- I tuoi file, le tue impostazioni e i pacchetti che ripristini restano in questo browser, nell'archiviazione che conserva per quell'indirizzo. Se apri una cartella del tuo computer, OpenDevelop legge e modifica i file al suo interno, dopo che il browser te lo ha chiesto.
- Finché un documento ha modifiche non salvate, il browser conserva una copia del suo testo nella stessa archiviazione, con i nomi della soluzione e dei file aperti e la posizione del cursore. La copia viene eliminata quando salvi o chiudi il documento. Il testo che non è stato possibile recuperare dopo un arresto anomalo resta finché non lo elimini.
- Cloudflare distribuisce la pagina, come fa per questo sito.
- Quando cloni, esegui il pull o il push, il tuo browser invia le richieste di Git a ide.opendevelop.net, e un piccolo programma lì, eseguito su Cloudflare, le inoltra a GitHub. GitHub non risponde direttamente a pagine di altri siti. I nomi dei repository, il loro contenuto e il tuo accesso passano attraverso quel programma. Il programma stesso non ha codice che li memorizzi o li registri. Viene però eseguito su Cloudflare, che può conservare log delle richieste, con il tuo indirizzo IP e i nomi dei repository: vedi l'[informativa sulla privacy di Cloudflare](https://www.cloudflare.com/privacypolicy/). Puoi leggere [il suo codice](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Accedi sulla pagina di GitHub stessa, con la GitHub App **OpenDevelop Web**, quindi non riceviamo mai la tua password. GitHub dà alla pagina una chiave valida al massimo otto ore. Resta solo nella memoria della pagina e scompare quando la chiudi o la ricarichi. Nelle tue impostazioni su GitHub puoi revocare l'autorizzazione in qualsiasi momento. Vedi l'[informativa sulla privacy di GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Dopo l'accesso, il tuo browser riceve il tuo nome, la tua immagine e l'elenco dei tuoi repository direttamente da GitHub.
- Senza Git non serve accedere e nulla di tutto questo avviene.
- Quando ripristini o cerchi pacchetti, il tuo browser contatta nuget.org e qualsiasi altra origine di pacchetti che hai aggiunto. Ricevono il tuo indirizzo IP e i nomi dei pacchetti. Per nuget.org, vedi l'[informativa sulla privacy di Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839).
- Un programma che esegui può contattare altri server di sua iniziativa.
- Nella versione web non c'è Google Analytics. Se lo hai accettato su opendevelop.net, il tuo browser invia i due cookie anche a ide.opendevelop.net; lì non li usiamo.

Per eliminare tutto, elimina i dati di ide.opendevelop.net nel browser. I file nelle cartelle del tuo computer restano.

## Domande {#questions}

Apri un'issue in [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Le issue sono pubbliche, quindi non scrivervi dati personali.
