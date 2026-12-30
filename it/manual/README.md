# Manuale utente di OpenDevelop

Questo manuale è per chi usa OpenDevelop per scrivere programmi. Descrive la versione 6.0.0 su Windows, macOS e Ubuntu, i [sistemi supportati](installation.md#supported-systems). Le altre distribuzioni Linux sono supportate senza garanzie.

## Inizia da qui {#start-here}

1. [Installare OpenDevelop](installation.md): scaricalo, avvialo e scegli un .NET SDK.
2. [Il tuo primo progetto](first-project.md): crea, compila ed esegui un'app console.
3. [Progetti e soluzioni](projects.md): apri una soluzione, aggiungi file e riferimenti e scegli il progetto di avvio.

Le pagine seguenti sono raggruppate in base a ciò che ti serve: le esercitazioni insegnano con la pratica, le guide pratiche aiutano a svolgere un compito e le pagine di riferimento elencano informazioni da consultare.

## Esercitazioni {#tutorials}

- [Il tuo primo progetto](first-project.md): crea, compila ed esegui un'app console.
- [Più progetti in una soluzione](../../manual/several-projects.md): aggiungi una libreria di classi, crea un riferimento a essa ed esegui il programma.
- [Guide passo passo](walkthroughs.md): brevi guide per C#, programmi desktop, web e per dispositivi mobili, debug, Git, Chat e componenti aggiuntivi.

## Guide pratiche {#everyday-work}

### Preparazione {#setting-up-the-ide}

- [Installare OpenDevelop](installation.md): scaricalo, avvialo e scegli un .NET SDK.
- [OpenDevelop nel browser](../../manual/web.md): usa l'IDE in Chrome o Edge senza installarlo (anteprima) e scopri dove si trovano i tuoi file.
- [Mettere la versione web sul proprio server](../../manual/web-server.md): rendila disponibile a un tuo indirizzo.
- [Tipi di carattere, colori e temi](../../manual/appearance.md): il tema dell'IDE, il tipo di carattere dell'editor e i colori del codice.
- [Finestre, riquadri e layout](../../manual/windows.md): mostra e nascondi i riquadri, salva e applica i layout e scopri dove vengono memorizzati.
- [Componenti aggiuntivi](../../manual/addins.md): installa, aggiorna e rimuovi i componenti aggiuntivi con Gestione componenti aggiuntivi.
- [Componenti aggiuntivi extra (anteprima)](../../manual/extra-addins.md): i componenti aggiuntivi del repository opendevelop-addins.
- [IntelliSense per HTML](../../manual/html-intellisense.md): installa il server di linguaggio per i file HTML.
- [Evidenziazione e completamento per Dockerfile](../../manual/dockerfile.md): colora i Dockerfile e installa il loro server di linguaggio.

### Scrivere codice {#write-code}

- [Progetti e soluzioni](projects.md): apri una soluzione, aggiungi file e riferimenti e scegli il progetto di avvio.
- [Modificare il codice](../../manual/editor.md): completamento, navigazione, ricerca, refactoring e formattazione.
- [Segnalibri](../../manual/bookmarks.md): contrassegna le righe e passa dall'una all'altra.
- [Chat e completamento del codice con l'IA](../../manual/chat.md): lavora con un agente di programmazione che installi tu.
- [Tradurre file .resx](../../manual/translator.md): modifica e controlla le traduzioni.
- [Tradurre molti file insieme](../../manual/translation-projects.md): un solo elenco, con gli stessi termini, per tutti i file di un'app.
- [Ricerca](../../manual/search.md): trova testo nei file e leggi il riquadro Risultati della ricerca.
- [Pacchetti NuGet](../../manual/packages.md): aggiungi, rimuovi e ripristina i pacchetti di un progetto.
- [Modelli di testo (T4)](../../manual/text-templates.md): esegui modelli `.tt` che scrivono codice o testo.
- [Designer visuali](../../manual/designers.md): la visualizzazione di progettazione dei file XAML e dei form.
- [Progetti F#](../../manual/fsharp.md): che cosa funziona in F#, l'ordine dei file, gli script, i test e il debug.
- [Visual Basic e F# con WPF e Windows Forms](../../manual/vb-fsharp-desktop.md): i modelli, il designer e un limite della compilazione.
- [Progetti C++](../../manual/cpp-projects.md): che cosa installare su Windows e che cosa significano i messaggi di errore.

### Compilare, eseguire e testare {#build-run-and-test}

- [Compilazione](../../manual/building.md): comandi di compilazione, configurazioni, errori e pacchetti.
- [Errori e attività](../../manual/problems.md): i riquadri Elenco errori ed Elenco attività.
- [Debug](debugging.md): punti di interruzione, esecuzione passo passo, variabili e profili di avvio.
- [Unit test](../../manual/unit-testing.md): trova ed esegui i test e fanne il debug con il riquadro Unit test.
- [Progetti web](../../manual/web-projects.md): crea ed esegui progetti ASP.NET Core: API Web, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK ed emulatori](../../manual/android.md): Android SDK Manager e Gestione dispositivi.
- [App Android](../../manual/android-apps.md): compila un'app Android ed eseguila nell'emulatore, dalla riga di comando e con Debug.
- [App iOS](../../manual/ios-apps.md): compila un'app iOS ed eseguila nel simulatore, dalla riga di comando e con Debug.
- [Pubblicare un programma](../../manual/publishing.md): crea un'immagine disco, un pacchetto, un'app Android o una cartella per un server web.
- [Leggere un assembly senza il codice sorgente](../../manual/assemblies.md): apri un file .dll o .exe come progetto di sola lettura composto da file C#.
- [Usare OpenDevelop al posto di ILSpy](../../manual/ilspy.md): ricerca, Analizza, metadati, IL, confronto e file PDB.

### Altri strumenti {#other-tools}

- [Git](../../manual/git.md): vedi i file e le righe modificati, esegui il commit, confronta e leggi la cronologia.
- [GitHub](../../manual/github.md): accedi, clona un repository e aprilo.
- [Il terminale](../../manual/terminal.md): una riga di comando all'interno dell'IDE.
- [C# Interactive e F# Interactive](../../manual/interactive.md): esegui il codice mentre lo inserisci, senza un progetto.
- [Google Cloud](../../manual/google-cloud.md): vedi i servizi e i log di Cloud Run e distribuisci in Cloud Run con `gcloud` (componente aggiuntivo in anteprima).
- [AWS Lambda](../../manual/aws-lambda.md): vedi le funzioni e i log di Lambda e distribuisci in Lambda con `dotnet lambda` (componente aggiuntivo in anteprima).
- [Funzioni di Azure](../../manual/azure-functions.md): crea ed esegui in locale progetti di Funzioni di Azure con Core Tools (componente aggiuntivo in anteprima).

### Risolvere i problemi {#fix-problems}

- [Risoluzione dei problemi](troubleshooting.md): che cosa fare quando una compilazione, il designer, i test o l'editor non funzionano.

## Riferimento {#reference}

- [Tipi di progetto e linguaggi](../../manual/templates.md): la finestra Nuovo progetto e quale modello è adatto a ogni scopo.
- [Scorciatoie da tastiera](../../manual/shortcuts.md): le scorciatoie dei menu in un unico posto.
- [La finestra Opzioni](../../manual/options.md): a che cosa serve ogni pagina di Strumenti > Opzioni, con collegamenti alle pagine che le spiegano.
- [Pagina iniziale e menu Aiuto](start-page.md): riapri le soluzioni recenti, i collegamenti Web e la finestra Informazioni su.

## Approfondimenti {#explanation}

- [Il runtime .NET e il .NET SDK](../../manual/dotnet-sdks.md): quale .NET esegue l'IDE e quale compila i tuoi progetti.
- [Perché OpenDevelop chiede se consideri attendibile una cartella](../../manual/workspace-trust.md): che cosa blocca la modalità con restrizioni e perché.
- [Come il codice riceve i suoi colori](../../manual/coloring.md): la grammatica, il servizio di linguaggio e le relative impostazioni.

## Scrivere una pagina {#write-a-page}

Se una pagina manca o contiene errori, vedi [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Ottenere aiuto {#getting-help}

Domande, idee e segnalazioni di bug sono tutte benvenute come [issue di GitHub](https://github.com/lextudio/OpenDevelop/issues). Indica quale versione usi, da **Aiuto > Informazioni su**, e quale sistema operativo.

## Convenzioni {#conventions}

**Compila > Compila soluzione** significa: apri il menu **Compila** e scegli **Compila soluzione**. **Strumenti > Opzioni** apre la finestra delle opzioni; i nomi che seguono sono la categoria e la pagina in quella finestra.

Le scorciatoie sono scritte per Windows e Linux. Su macOS si usa Comando al posto di Ctrl, quindi Ctrl+S è anche Comando+S. macOS riserva per sé alcune scorciatoie. Puoi cambiare qualsiasi scorciatoia in **Strumenti > Opzioni > Generale > Tastiera**.
