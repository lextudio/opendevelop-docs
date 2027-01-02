# Aspire

[Aspire](https://aspire.dev/) avvia un insieme di servizi da un unico progetto C#, l'**AppHost**. Il componente aggiuntivo Aspire crea app di questo tipo e le esegue da OpenDevelop, con il tuo strumento da riga di comando `aspire`.

> **Nuovo e in anteprima.** Il componente aggiuntivo fa parte della release `v6.0.2` di [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funziona con OpenDevelop 6.0.0 e versioni successive. Installalo da **Gestione componenti aggiuntivi**, come descritto in [Componenti aggiuntivi extra](extra-addins.md).

## Che cosa serve {#what-you-need}

- La **CLI di Aspire**. Vedi [come installarla](https://aspire.dev/get-started/install-cli/). Ho usato la versione 17.0.2.
- Il .NET SDK.
- Docker o Podman solo per le risorse eseguite in contenitori, come una cache Redis.

OpenDevelop cerca `aspire` nel percorso di **Strumenti > Opzioni > Strumenti > Aspire**, poi nella variabile `OD_ASPIRE`, poi in `PATH` e nelle cartelle di installazione abituali. La CLI usa il .NET SDK che hai scelto in **Strumenti > Opzioni > .NET SDK**. In una cartella che non consideri attendibile, **Aggiungi supporto Aspire**, **Esegui** e **Aggiungi un'integrazione** non vengono eseguiti.

## Iniziare con Aspire {#start-with-aspire}

**Una nuova app.** Scegli **File > Nuova app Aspire**, oppure il pulsante equivalente nella finestra Aspire. Indica una cartella e un nome. OpenDevelop crea la soluzione iniziale di Aspire (un AppHost, le impostazioni predefinite dei servizi, un front-end web e un'API), la apre e imposta l'AppHost come progetto di avvio. La prima volta scarica anche i modelli.

**Una soluzione esistente.** Scegli **Aggiungi supporto Aspire** nel menu contestuale della soluzione, o di un progetto web, e seleziona i progetti che Aspire deve avviare. Un nuovo progetto AppHost viene aggiunto alla soluzione e diventa il progetto di avvio. Se la soluzione ha già un AppHost, i progetti vengono aggiunti a quello. I tuoi progetti di servizio non vengono modificati. Per collegare un servizio a un altro, usa tu stesso `WithReference` nel codice sorgente dell'AppHost.

## Eseguire con F5 {#run-with-f5}

Con l'AppHost come progetto di avvio, **F5** avvia dall'IDE l'AppHost e i suoi servizi .NET, senza il comando `aspire`. I contenitori e gli altri programmi vengono comunque avviati da Aspire.

- Il debugger si collega, fin dall'avvio del programma, a ogni servizio che ha un punto di interruzione o che usa una libreria che ne ha uno. Fa il debug dell'AppHost se l'AppHost ha un punto di interruzione. Senza punti di interruzione non viene fatto il debug di nulla, e la finestra Aspire lo dice.
- Per fare il debug di un solo progetto, fai clic con il pulsante destro su di esso nella finestra Aspire e scegli **Fai il debug di questo progetto con F5**.
- Quando si fa il debug di più programmi, vedi [Fare il debug di più programmi](debugging.md#debug-several-programs).
- **Ctrl+F5** esegue tutto senza il debugger. **Shift+F5** arresta l'AppHost e tutti i servizi.
- Un servizio esterno alla soluzione, o un singolo file C#, viene eseguito ma non se ne fa il debug.
- Il browser non si apre da solo. Usa **Apri il dashboard di Aspire** nella finestra Aspire.
- L'output dell'AppHost è nel riquadro Output, categoria **Aspire**. Se fai il debug dell'AppHost, lo contiene anche l'output di Debug, insieme al token di accesso del dashboard. Rimuovi il token prima di condividere quell'output.

## La finestra Aspire {#the-aspire-window}

Aprila con **Strumenti > Aspire**. La riga sotto la barra degli strumenti mostra la versione della CLI, l'AppHost e se è in esecuzione.

| Pulsante o voce di menu | Che cosa fa |
|---|---|
| **Esegui** | Esegue `aspire run` nel Terminale. L'elenco mostra poi le risorse con il loro stato, integrità ed endpoint. |
| **Arresta** | Arresta l'AppHost e le sue risorse. |
| **Collega il debugger** | Si collega al progetto .NET selezionato. Da quel momento i punti di interruzione funzionano, non dall'avvio del programma. |
| **Segui i log della risorsa selezionata** | Apre una scheda del Terminale con i log. |
| **Aggiungi un'integrazione** | Esegue `aspire add` nel Terminale. |
| **Controlla l'ambiente** | Esegue `aspire doctor` e mostra il risultato in un messaggio. |
| **Apri il dashboard di Aspire** | Apre il dashboard nel browser. |

Il menu contestuale di una risorsa permette anche di aprirla nel browser e di avviarla, arrestarla, riavviarla o ricompilarla.

## Il certificato di sviluppo HTTPS {#the-https-development-certificate}

**Esegui** non modifica mai ciò di cui il computer si fida. Se il Terminale dice che il certificato di sviluppo HTTPS non è attendibile e vuoi renderlo attendibile, esegui tu stesso questo comando. Il sistema ti chiede la password.

```bash
aspire certs trust
```

## Segreti {#secrets}

Il comando `aspire describe` stampa l'intero ambiente di ogni risorsa, segreti compresi. Leggi il suo output prima di copiarlo in una segnalazione di bug.

## Che cosa è stato provato {#what-was-tried}

Su macOS con Apple silicon, una versione di prova della 6.0.0 e Aspire CLI 17.0.2, senza un runtime per contenitori, tramite l'automazione dell'IDE. Le verifiche sono in `tests/check-aspire.py`.

- **Aggiungi supporto Aspire** su una soluzione con due progetti web, **Esegui**, il collegamento del debugger e l'arresto a un punto di interruzione, e **Arresta**.
- **File > Nuova app Aspire**, eseguito come comando e non con un clic del mouse.
- **Follow Logs** e **Aggiungi un'integrazione** hanno aperto le loro schede del Terminale. Non ho letto i log né aggiunto un'integrazione.

Con una versione di prova successiva è stato provato anche F5 con un punto di interruzione in ciascuno di due servizi: di entrambi è stato fatto il debug e si sono fermati alla loro riga, e **Arresta** li ha terminati. Il resto di [Eseguire con F5](#run-with-f5) non è stato provato.

Non provati: il pulsante per una nuova app, il menu di un singolo progetto, i pulsanti del dashboard e degli endpoint, il risultato di **Controlla l'ambiente**, l'avvio e l'arresto di singole risorse, la pagina delle opzioni, le risorse in contenitori, Windows e Linux.
