# Tipi di progetto e linguaggi

**File > Nuovo > Soluzione** apre la finestra Nuovo progetto. I suoi modelli vengono dal .NET SDK selezionato in **Strumenti > Opzioni > Generale > .NET SDK**, quindi l'elenco è quello che `dotnet new list` mostra per quell'SDK. Compaiono anche i modelli che aggiungi con `dotnet new install`.

La finestra ha due passaggi: prima scegli un modello, poi assegni il nome e configuri il progetto. Questa pagina descrive la finestra di OpenDevelop 6.0 su macOS. Le versioni precedenti avevano una sola pagina.

## Passaggio 1: scegliere un modello {#step-1-choose-a-template}

![Il primo passaggio della finestra Nuovo progetto, con la ricerca ristretta a Console App](../../manual/images/new-project.png)

Ogni modello è elencato con la sua icona, la descrizione e una riga con linguaggi e tag, come `C# · F# · VB · Common · Console`. La riga sotto l'elenco dice quanti modelli sono mostrati.

- **Casella di ricerca.** Digita parte di un nome, un nome breve, una descrizione o un tag, come `console` o `blazor`. La casella mostra la scorciatoia Ctrl+E, che non ho provato. Con `console` la riga diceva "1 of 238 template(s) match." Quando l'IDE usa un'altra lingua, i modelli dell'SDK hanno nomi in quella lingua se l'SDK li ha. La casella allora non trova il nome inglese, ma ancora il nome breve, come `console`, `classlib`, `xunit` o `webapi`.
- **Lato sinistro.** **Tipo di progetto** restringe l'elenco a un gruppo: **Console**, **Desktop**, **Web**, **Dispositivi mobili**, **Libreria**, **Test**, **Cloud e servizi**, **AI** o **Altro**. **Piattaforma** lo restringe ai modelli per **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** o **Tizen**. **Tutti i tipi di progetto** mostra tutto; nella build usata per questa pagina erano 55 voci. Dopo che hai creato un progetto, una voce **Recenti** in alto elenca i modelli che hai usato. La finestra ricorda anche l'ultimo gruppo scelto.
- **Casella del linguaggio.** La casella accanto al campo di ricerca filtra per linguaggio. All'inizio è su **Tutti i linguaggi**. Non ho potuto verificare quali scelte offre, perché lo strumento di test non riesce a leggere il suo elenco aperto.

Seleziona un modello e scegli **Avanti**.

## Passaggio 2: configurare il progetto {#step-2-set-up-the-project}

![Il secondo passaggio della finestra Nuovo progetto per Console App](../../manual/images/new-project-configure.png)

Il titolo indica il modello e il suo linguaggio, ad esempio "Configura il nuovo progetto: Console App (C#)".

1. Inserisci il **Nome progetto** e controlla la **Posizione**, soprattutto la prima volta. Il **Nome soluzione** segue il nome del progetto se non lo cambi. La riga in basso, **Crea in**, mostra la cartella che verrà creata.
2. Lascia selezionata **Crea cartella per questa soluzione** per mettere il file di soluzione in una cartella propria.
3. **Linguaggio** mostra il linguaggio del modello, con la versione di .NET, come `C# (.NET 10)`.
4. Se necessario, imposta le **Opzioni del modello**. Sono le opzioni del modello stesso. Console App, ad esempio, offre **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** ed **Enable native AOT publish**. **Opzioni aggiuntive del modello (avanzate)** accetta qualsiasi altra opzione come la digiteresti dopo `dotnet new`.
5. Scegli **Crea**. Con il nome del progetto vuoto il pulsante è disabilitato. **Indietro** torna al primo passaggio.

Quando ho scelto **Crea**, OpenDevelop ha scritto `HelloWorld.slnx` e la cartella del progetto. Prima di aprire la soluzione ha chiesto se considero attendibile la cartella; vedi [Il tuo primo progetto](first-project.md#open-a-project-you-already-have).

## Progetti non .NET {#folder-projects}

Dalla versione 6.0.1, Nuovo progetto può creare anche un progetto che una soluzione non può contenere, per esempio uno di Lazarus. OpenDevelop non ha un modello di questo tipo; proviene da un'estensione oppure è stato aggiunto da voi con `dotnet new install`.

Con un modello di questo tipo, OpenDevelop non scrive alcuna soluzione e nasconde i campi della soluzione. Il nuovo progetto si apre come cartella, come con [Aprire una cartella](projects.md#open-a-folder). Lasciate selezionata **Crea cartella per il progetto** per mettere il progetto in una cartella con il suo nome; altrimenti i file finiscono direttamente nel percorso scelto. Questi modelli non sono elencati quando si aggiunge un progetto a una soluzione aperta.

Se scrivete un modello di questo tipo, assegnategli il tag `"opens": "folder"` nel suo `template.json`.

## Quale modello per quale lavoro {#which-template-for-which-job}

| Vuoi | Cerca |
|---|---|
| Un programma da riga di comando | **Console App** |
| Una libreria per condividere codice | **Class Library** |
| Un'app desktop per Windows | **WPF Application** o **Windows Forms App**; vedi [Framework dell'interfaccia utente](../ui-framework/README.md) |
| Un'app WPF per Windows, macOS e Linux | **WPF Application (OpenAvalon)**. Provata su macOS: si compila, si avvia con F5 e si apre nel designer |
| Un sito web o un servizio | Modelli **ASP.NET Core**, **Blazor Web App**, **Web API**, **Worker Service** |
| Test | Progetti di test **xUnit**, **MSTest** o **NUnit**; vedi [Unit test](unit-testing.md) |
| Un'app per telefono o multipiattaforma | **.NET MAUI**, **Avalonia**, **Uno Platform** |

Da 6.0.1, su macOS e Linux i modelli di WPF e Windows Forms di Microsoft si trovano in fondo all'elenco, sono contrassegnati **Solo Windows** e indicano il modello OpenAvalon che funziona ovunque. Quando crei lì un progetto di questo tipo, OpenDevelop chiede se aggiungere `EnableWindowsTargeting`, di cui il progetto ha bisogno per essere compilato fuori da Windows. **Annulla** torna alla finestra.

I designer per WPF e Windows Forms sono descritti in [Designer visuali](designers.md).
