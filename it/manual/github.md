# GitHub

OpenDevelop può mostrare i tuoi repository su GitHub, e clonarne e aprirne uno. Questa pagina riguarda la versione desktop. La [versione web](web.md#git) gestisce l'accesso in modo diverso.

Non serve un account GitHub per usare OpenDevelop, e non ti chiede mai di accedere di propria iniziativa.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Lavora con GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Che cosa aggiunge l'accesso {#what-a-sign-in-adds}

| Per fare questo | Senza accesso | Con accesso |
|---|---|---|
| Creare, modificare, compilare e fare il debug di progetti | Sì | Sì |
| Clonare repository pubblici | Sì | Sì |
| Vedere e cercare i tuoi repository | No | Sì |
| Clonare repository privati | Se Git può accedere | Sì |
| Eseguire il push delle modifiche su GitHub | Se Git può accedere | Se Git può accedere |

L'accesso serve per l'elenco e per la clonazione. Quando in seguito esegui pull o push, `git` usa il proprio accesso, come in un terminale.

## Clonare e aprire un repository {#clone-and-open-a-repository}

Serve `git` sul computer.

1. Scegli **File > Apri repository GitHub**, oppure il pulsante nella Pagina iniziale.
2. Seleziona uno dei tuoi repository. **Cerca repository** e l'elenco dei proprietari abbreviano l'elenco. Per qualsiasi altro repository, inserisci `owner/name` o il suo indirizzo su github.com in **Repository**.
3. Se vuoi, scegli un altro **Branch** o un'altra **Cartella**.
4. Scegli **Clona**.

**Annulla** interrompe una clonazione in corso e ne rimuove la nuova cartella.

OpenDevelop recupera anche i sottomoduli. Poi apre la soluzione, oppure un progetto o il `README.md`. Se il repository è già nella cartella, il pulsante è **Apri**.

Una cartella nuova per OpenDevelop può chiedere prima la tua [attendibilità](workspace-trust.md).

## Accedere {#sign-in}

1. Scegli **Accedi** all'estremità destra della riga dei menu. Una tabella mostra che cosa aggiunge l'accesso.
2. Scegli **Accedi** lì. OpenDevelop mostra un codice.
3. Scegli **Copia codice e apri GitHub**. Si apre il browser.
4. Inserisci il codice su GitHub e autorizza l'app **OpenDevelop Desktop**. Può solo leggere i tuoi repository. La versione web usa un'altra app.

La tua immagine e il tuo nome sostituiscono poi **Accedi**. Inserisci solo un codice mostrato da OpenDevelop, mai uno che ti manda qualcuno.

OpenDevelop non riceve mai la tua password. Conserva l'accesso nell'archivio dei segreti del sistema, quindi resti connesso dopo un riavvio:

| Sistema | Archivio |
|---|---|
| Windows | Gestione credenziali |
| macOS | Portachiavi |
| Linux | Il portachiavi del tuo desktop, tramite il programma `secret-tool`. Senza quel programma, l'accesso termina con la chiusura di OpenDevelop |

## Se manca un repository privato {#if-a-private-repository-is-missing}

OpenDevelop vede solo i repository privati a cui hai dato accesso all'app:

1. Fai clic sul tuo nome nella riga dei menu e scegli **Gestisci accesso ai repository**.
2. Su GitHub, scegli l'account o l'organizzazione, poi i repository. Un'organizzazione potrebbe doverlo approvare.
3. Torna ad **Apri repository GitHub** e scegli **Aggiorna**.

## Uscire {#sign-out}

Fai clic sul tuo nome e scegli **Esci**. Questo elimina l'accesso dal computer. Per revocare anche l'autorizzazione, rimuovi **OpenDevelop Desktop** nelle [impostazioni su GitHub](https://github.com/settings/apps/authorizations).

Questa pagina è stata scritta a partire dal codice sorgente. Nessuno ha ancora effettuato l'accesso con un account reale nella versione desktop, e nemmeno io ho provato gli altri passaggi.
