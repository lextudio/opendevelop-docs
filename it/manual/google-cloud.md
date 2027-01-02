# Google Cloud

Il componente aggiuntivo Google Cloud mostra lo stato dello strumento da riga di comando di Google Cloud (`gcloud`), elenca i tuoi servizi Cloud Run e i relativi log e distribuisce un progetto su Cloud Run. È un front-end per `gcloud`: non lo contiene, e non chiede né memorizza mai una password o un token.

> **Nuovo e in anteprima.** Il componente aggiuntivo fa parte della release `v6.0.2` di [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funziona con OpenDevelop 6.0.0 e versioni successive. Installalo da **Gestione componenti aggiuntivi**, come descritto in [Componenti aggiuntivi extra](extra-addins.md).

## Che cosa serve prima di tutto {#what-you-need-first}

- La [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). Il componente aggiuntivo cerca `gcloud` in `PATH` e nelle cartelle di installazione abituali.
- Un progetto Google Cloud con la fatturazione attivata, per elencare o distribuire i servizi. Cloud Run è un servizio a pagamento, anche quando l'uso resta entro la quota gratuita.
- Per la distribuzione, la **Cloud Run Admin API** abilitata in quel progetto e un progetto aperto in una cartella attendibile.

## Indicare a OpenDevelop dove si trova gcloud {#tell-opendevelop-where-gcloud-is}

Se `gcloud` è installato in un posto in cui il componente aggiuntivo non cerca, sceglilo in **Strumenti > Opzioni > Strumenti > Google Cloud**. La pagina mostra che cosa trova la ricerca automatica. Lascia la casella vuota per usarlo. Un file che scegli viene usato in via esclusiva: se non esiste, la finestra Google Cloud lo dice invece di usare un altro `gcloud`.

## Esaminare i servizi {#look-at-your-services}

Con OpenDevelop 6.0.2 e versioni precedenti, la finestra può mostrare un vecchio suggerimento quando la apri per la prima volta. OpenDevelop 6.0.3 corregge questo problema.

1. Scegli **Strumenti > Google Cloud**. La finestra mostra la versione di `gcloud`, l'account, il progetto, la regione e se esistono le Application Default Credentials.
2. Se non c'è alcun account, scegli **Accedi (gcloud)**. Esegue `gcloud auth login` nel riquadro **Terminale**, e tu accedi nel browser come richiede `gcloud`.
3. L'elenco mostra i servizi Cloud Run del progetto. Selezionane uno per vederne l'URL, la disponibilità e l'ultima revisione, e usa **Log** per stampare le ultime righe del log nella finestra **Output**, oppure **Copia URL**.

Quando `gcloud` segnala un errore, come un'autorizzazione mancante o un'API non abilitata, la finestra mostra il suo messaggio in basso.

## Distribuire un progetto {#deploy-a-project}

Seleziona un progetto nel riquadro **Progetti** e scegli **Strumenti > Distribuisci su Cloud Run**. Il componente aggiuntivo chiede il nome del servizio e una regione, mostra il comando `gcloud run deploy` esatto e lo esegue nel riquadro **Terminale** dopo la tua conferma. Rispondi lì alle domande di `gcloud`, ad esempio se consentire richieste non autenticate. Il componente aggiuntivo non vede il risultato: scegli poi **Aggiorna** nella finestra Google Cloud.

C'è anche un modello di progetto **Cloud Run Web** per un'API minima ASP.NET Core in ascolto sulla porta fornita da Cloud Run.

## Che cosa è stato provato {#what-was-tried}

La finestra, l'elenco dei servizi, i log e la riga di errore sono stati provati in OpenDevelop 6.0 su macOS con un sostituto di `gcloud` che dà risposte fisse. L'interpretazione dell'output reale di `gcloud` 596.0.0 è stata verificata con un vero `gcloud`, con accesso a un progetto, e un vero servizio Cloud Run è stato elencato e ne sono stati letti i log con gli stessi comandi. **Distribuisci su Cloud Run** non è stato eseguito dall'IDE su Google Cloud. Windows e Linux non sono stati provati.
