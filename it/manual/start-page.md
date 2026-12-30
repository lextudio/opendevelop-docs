# Pagina iniziale e menu Aiuto

La **Pagina iniziale** si apre quando OpenDevelop si avvia senza una soluzione o un file da aprire. Elenca le soluzioni che hai aperto in precedenza. Il menu **Aiuto** contiene i collegamenti alle pagine web del progetto, il controllo degli aggiornamenti e la finestra Informazioni su.

Queste parti sono state provate con versioni di test della 6.0.0 su Windows e su macOS (Apple silicon).

## La pagina iniziale {#the-start-page}

![La pagina iniziale con quattro soluzioni recenti](../../manual/images/start-page.png)

La pagina è una scheda nell'area dei documenti, con queste parti:

- Un banner con il logo, il nome del prodotto, le parole **The .NET Workbench** e, a destra, la versione.
- La casella **Scegli progetto**. Elenca le tue soluzioni recenti. Ogni voce mostra il nome, la data dell'ultima modifica e il percorso. Le soluzioni che non esistono più sul disco vengono omesse.
- I pulsanti **Apri soluzione**, **Nuova soluzione** e **Apri repository GitHub...** sotto l'elenco. Se hai eseguito l'accesso a [GitHub](../../manual/github.md), accanto compare il tuo nome.
- La sezione **Impara**. Mostra le prime [guide passo passo](walkthroughs.md) che non hai completato, tante quante ne entrano nella finestra. Scegline una per aprirne i passaggi nel riquadro **Guide passo passo**, oppure **Tutte le guide** per l'elenco completo. **Nascondi** rimuove la sezione. Per ripristinarla, scegli **Aiuto > Guide passo passo** e seleziona **Mostra nella pagina iniziale** in fondo al riquadro.
- In fondo, l'avviso di copyright e l'indicazione che OpenDevelop è concesso con la licenza MIT.

### Aprire di nuovo la pagina {#open-the-page-again}

Scegli **Visualizza > Mostra pagina iniziale**. All'avvio la pagina si apre solo quando non viene caricato altro. Secondo il codice del programma, una soluzione o un file che passi dalla riga di comando conta come caricato, e in quel caso la pagina iniziale non compare; non l'ho provato. Non ho trovato un'impostazione che disattivi la pagina.

### Aprire una soluzione recente {#open-a-recent-solution}

Fai clic sul nome della soluzione, oppure seleziona la sua voce e premi Invio. La soluzione si apre e la pagina iniziale si chiude da sola. Se non hai ancora indicato la cartella come attendibile, OpenDevelop chiede prima se [consideri attendibili i suoi autori](../../manual/workspace-trust.md).

Un clic con il pulsante destro su una voce apre un menu con due comandi:

- **Apri la cartella del file in Esplora file** mostra la cartella della soluzione nel file manager del sistema.
- **Rimuovi dall'elenco dei progetti recenti** toglie la voce dall'elenco. I file della soluzione restano.

### Non provato {#not-tried}

**Apri la cartella del file in Esplora file**, la pagina dopo l'accesso a GitHub e la pagina su Linux.

## Il menu Aiuto {#the-help-menu}

Il menu contiene queste voci:

| Voce | Che cosa fa |
|---|---|
| Aiuto contestuale (F1) | Disattivata durante la prova, in cui non era aperto nulla. Non provata in altri casi. |
| Argomenti d'aiuto (Alt+F1) | Apre `https://github.com/lextudio/OpenDevelop/blob/master/README.md` nel browser, secondo la definizione del menu. Non ho fatto clic su questa voce. |
| Guide passo passo | Apre il riquadro con tutte le [guide passo passo](walkthroughs.md). |
| Web | Un elenco di collegamenti, vedi sotto. |
| Controlla aggiornamenti… | Cerca una versione più recente. Vedi [Installazione](installation.md#updates). |
| Informazioni su… | Apre la finestra Informazioni su. |

OpenDevelop non ha un proprio visualizzatore della guida: la voce **Argomenti d'aiuto** apre una pagina web.

### Il sottomenu Web {#the-web-submenu}

I collegamenti sono OpenDevelop su GitHub, Documentazione, Download, Segnala un problema, Contribuire, Avvisi di terze parti e Sostieni OpenDevelop, e poi i progetti su cui si basa OpenDevelop: AvalonEdit, AvalonDock, ILSpy, LibreWPF e SharpDbg. Le voci e i loro indirizzi web provengono dalla definizione del menu. Non li ho aperti.

### La finestra Informazioni su {#the-about-window}

**Aiuto > Informazioni su…** apre **Informazioni su OpenDevelop**. La scheda **Informazioni su** spiega che cos'è OpenDevelop ed elenca la versione, la versione di .NET, il sistema operativo, le impostazioni cultura, se il processo è a 32 o 64 bit e la memoria usata. La scheda **Informazioni sulla versione** non è stata aperta. Sotto le schede, la finestra mostra la versione e il copyright. Cita i dati di questa finestra quando segnali un problema; vedi [Risoluzione dei problemi](troubleshooting.md).
