# Componenti aggiuntivi extra (anteprima)

Il repository [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) pubblica componenti aggiuntivi che non sono inclusi nel pacchetto di OpenDevelop. Installali da **Gestione componenti aggiuntivi** quando ti servono.

> **Meno stabili, meno supporto.** Questi componenti aggiuntivi sono meno stabili di quelli forniti con OpenDevelop. Ricevono anche meno supporto. Aspettati parti mancanti, etichette non tradotte e funzionalità che non funzionano su tutte le piattaforme. Segnala i problemi nelle [issue di OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Installarli {#install-them}

OpenDevelop 6.0 considera attendibile `lextudio/opendevelop-addins` senza configurazione. I suoi componenti aggiuntivi sono elencati in **Disponibili** in **Strumenti > Gestione componenti aggiuntivi**. Provengono dalle release GitHub di quel repository come file `.odaddin`.

1. Apri **Strumenti > Gestione componenti aggiuntivi**.
2. Seleziona un componente aggiuntivo in **Disponibili** e scegli **Installa**. Non compare alcuna finestra di conferma.
3. Riavvia OpenDevelop. Il componente aggiuntivo viene caricato dopo il riavvio.

Il gestore offre la release più recente del repository. Se ne mostra ancora una più vecchia, o non mostra un nuovo componente aggiuntivo, scegli **Aggiorna**: l'elenco può provenire da una visita precedente.

La release attuale è `v6.0.2` e funziona con OpenDevelop 6.0.0 e versioni successive. Aggiunge nove componenti aggiuntivi: Python, PowerShell, il debugger di Firefox, il designer .NET MAUI, Aspire, Azure Functions, AWS Lambda, Google Cloud e Copilot CLI for Chat. Gli altri componenti aggiuntivi sono gli stessi della `v6.0.1`. Le note di rilascio della [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) e della [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) elencano le modifiche e i problemi noti.

Un componente aggiuntivo che non supporta il tuo sistema non viene installato. Su macOS, **C++ Binding** mostra "Cpp Binding cannot be installed here: it supports only windows, and this is macos." Nemmeno **File Type Registerer** viene installato su macOS.

I 29 componenti aggiuntivi di `v6.0.2` sono insieme un download di circa 330 MB. Il designer per Uno e WinUI ne occupa 117 MB, il designer .NET MAUI 87 MB e Stride Game Studio 70 MB.

## I componenti aggiuntivi {#the-addins}

Ho installato 14 componenti aggiuntivi di `v6.0.1` in OpenDevelop 6.0.1 su macOS (Apple silicon): tutti tranne Profiler, Code Coverage, Container Manager, File Type Registerer, Stride Game Studio e C++ Binding. Si sono caricati tutti. Dove l'ultima colonna nomina `v6.0.1`, l'ho visto lì. Il resto proviene da build di prova e release candidate precedenti, su macOS se non è indicato un altro sistema. Su Windows, gli sviluppatori hanno installato tre componenti aggiuntivi della release `v6.0.0-rc12` con Gestione componenti aggiuntivi, in una versione di prova avanzata della 6.0.0: C++ Binding, Reporting e Workflow Designer. Tutti e tre si sono caricati. Vi si sono caricate anche build leggermente più vecchie degli altri. Su Ubuntu gli sviluppatori hanno installato Workflow Designer e Code Coverage con Gestione componenti aggiuntivi: hanno usato Workflow Designer, con le sue finestre di dialogo sopra una finestra mobile, mentre Code Coverage è stato solo caricato.

| Componente aggiuntivo | Che cosa fa | Dove si trova | Che cosa si è visto |
|---|---|---|---|
| [Python](python.md) | Completamento, esecuzione, debug e test per Python | Aprire un file `.py` | I colori e il messaggio su ty |
| [PowerShell](powershell.md) | Completamento, esecuzione e debug di script | Aprire un file `.ps1` | Il completamento funziona |
| [Debugger di Firefox](web-projects.md#debug-in-firefox) | Esegue il debug di pagine in Firefox | Una configurazione `launch.json` di tipo `firefox` | Viene offerto per una cartella |
| [Designer .NET MAUI](maui-designer.md) | Progetta pagine MAUI | Aprire un file `.xaml` di MAUI | Funziona, con lacune |
| [Copilot CLI for Chat](chat.md#github-copilot) | Aggiunge GitHub Copilot a Chat | **Visualizza > Chat** | È elencato come agente |
| HTTP Client | Invia richieste dai file `.http` | **Strumenti > HTTP Client** | Funziona |
| Resource Editor | Modifica i file `.resx` | Apri un file `.resx` | Funziona |
| Toolkit per espressioni regolari | Prova le espressioni regolari | **Strumenti > Toolkit per espressioni regolari** | Funziona |
| [Hex Editor](#hex-editor) | Mostra i file binari in esadecimale | **Apri con...** su un file in **Progetti** | Funziona |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Progetta attività di Windows Workflow Foundation (CoreWF) | Apri un file `.xaml` di workflow | Funziona |
| MewUI Designer | Progetta finestre Aprillz.MewUI | Apri un file `.mxaml` | Funziona |
| [GTK Designer](#gtk-designer) | Progetta finestre per GTK 4 | Apri un file `.ui` per GTK 4 | Funziona su Windows; `v6.0.1` anche su macOS |
| [Uno and WinUI Designer](#uno-and-winui-designer) | Progetta XAML per Uno Platform e WinUI | Apri un file `.xaml` di un progetto di questo tipo | Nuovo in `v6.0.1` |
| Class Diagram | Disegna i tipi di un progetto | **Diagramma delle classi** nel menu contestuale del progetto | Funziona, con lacune |
| Profiler | Registra profili di CPU e allocazioni | **Analisi > Profiler** | Funziona, con lacune |
| Code Coverage | Mostra quale codice è stato eseguito dai test | **Analisi > Test > Esegui tutti i test con code coverage** | Funziona, con lacune |
| Container Manager | Elenca contenitori e immagini | **Visualizza > Contenitori** | In parte |
| [Google Cloud](google-cloud.md) | Mostra `gcloud`, i servizi e i log di Cloud Run, e distribuisce su Cloud Run | **Strumenti > Google Cloud...** | Si apre |
| [AWS Lambda](aws-lambda.md) | Mostra `aws`, le funzioni Lambda e i log, e distribuisce su Lambda | **Strumenti > AWS Lambda...** | Si apre |
| [Azure Functions](azure-functions.md) | Crea ed esegue in locale progetti Azure Functions | **Strumenti > Azure Functions...** | Si apre |
| [Aspire](aspire.md) | Crea app Aspire, esegue l'AppHost e collega il debugger | **Strumenti > Aspire...** | Funziona, con lacune |
| Database Explorer | Esplora le connessioni ai database | **Visualizza > Esplora database** | Il riquadro si apre |
| Code Quality | Mostra matrici delle dipendenze tra assembly | **Analisi > Analizza qualità del codice** | Si apre |
| Icon Editor | Modifica i file `.ico` | Apri un file `.ico` | Funziona su Windows; `v6.0.1` mostra un'icona anche su macOS |
| AddIn Scout | Esplora l'albero dei componenti aggiuntivi caricati | **Strumenti > AddIn Scout** | Funziona in `v6.0.1` |
| File Type Registerer | Registra i tipi di file di OpenDevelop | **Strumenti > Opzioni > Generale > Associazioni dei formati di file** | Solo Windows |
| [Reporting](#report-designer) | Progetta report | Apri un file `.srd` | Funziona su Windows, con lacune; `v6.0.1` ne apre uno su macOS |
| [Stride Game Studio](#stride-game-studio) | Ospita gli editor di asset e scene di Stride | Apri il file `.sdpkg` di un gioco Stride | Funziona, con lacune |
| [C++ Binding](cpp-projects.md) | Apre e compila progetti C++ | Apri un file `.vcxproj` | Funziona su Windows, con lacune. Solo Windows |

Per i nove componenti aggiuntivi nuovi della `v6.0.2`, gli sviluppatori li hanno installati tutti e nove con Gestione componenti aggiuntivi in OpenDevelop 6.0.2 su Ubuntu (ARM64). Tutti sono stati elencati e caricati. L'ultima colonna dice che cosa si è visto. Le pagine dei componenti aggiuntivi dicono di più.

## Note per componente aggiuntivo {#notes-per-addin}

### HTTP Client {#http-client}

I file `.http` hanno la colorazione della sintassi. Posiziona il cursore su una richiesta e scegli **Strumenti > HTTP Client > Send HTTP Request**, o lo stesso comando nel menu del pulsante destro. La risposta si apre in un nuovo documento con la riga di stato, le intestazioni e il corpo.

Tutti i comandi di questo componente aggiuntivo sono in **Strumenti > HTTP Client**.

Funziona bene con un progetto ASP.NET Core. Il modello `webapi` crea `Api.http` con una richiesta `GET {{Api_HostAddress}}/weatherforecast/`:

1. Esegui il progetto con **Esegui progetto senza debugger**. La finestra Output mostra l'indirizzo, come `Now listening on: http://localhost:5104`. `@Api_HostAddress` in cima ad `Api.http` ha lo stesso indirizzo.
2. Posiziona il cursore sulla riga `GET` e inviala. La risposta mostra `HTTP/1.1 200 OK` e le previsioni in JSON.

Il documento della risposta si apre senza modifiche, quindi **Salva tutto** e le compilazioni non ti chiedono di salvarlo.

Una richiesta che non riesce mostra una finestra di errore con il motivo, come "Request failed: Connection refused (127.0.0.1:18766)". Scegli **Continua** per chiuderla.

### Resource Editor {#resource-editor}

Mostra **Nome**, **Tipo**, **Contenuto** e **Commento** di ogni risorsa, con una casella **Filtro**.

### Hex Editor {#hex-editor}

Un file binario si apre nell'editor di testo. Per vederlo in esadecimale, fai clic destro su di esso nel riquadro **Progetti**, scegli **Apri con...** e poi **Hex editor**.

L'editor esadecimale mostra l'offset, i byte e il testo, 16 byte per riga, con etichette di colonna da `0` a `F`. Quando l'editor è stretto, una barra di scorrimento orizzontale sposta i byte e il testo, e la colonna dell'offset resta al suo posto.

La colonna del testo mostra un carattere per ogni byte: i caratteri ASCII stampabili così come sono, e un punto per qualsiasi altro byte.

Trascina sui byte in una delle due colonne per selezionarli. La selezione è evidenziata in quella colonna e delineata nell'altra. Un clic su un byte vi posiziona il cursore, e un riquadro tratteggiato contrassegna lo stesso byte nell'altra colonna. Entrambe le cose funzionano quando la vista è scorsa. La copia di byte non è stata provata.

### Workflow Designer e MewUI Designer {#workflow-designer-and-mewui-designer}

Entrambi si aprono con una vista di **progettazione** e una vista del codice affiancate, e una casella degli strumenti.

- **Workflow Designer:** crea un workflow da uno dei suoi modelli, oppure apri un file `.xaml` che ne contiene uno. In un progetto console la casella degli strumenti di `v6.0.1` elenca 43 attività, e la riga di stato riporta il numero di attività del workflow.
- **MewUI Designer:** l'anteprima disegna la finestra.

Con `v6.0.1` su macOS, ho aggiunto un workflow dal modello a un progetto console, ho aggiunto un'attività **WriteLine** e l'ho eseguito fino alla fine. Ho anche aperto un file `.mxaml`.

**Trovare un difetto in un workflow.** Seleziona un'attività e scegli il pulsante **Punto di interruzione** sopra il design (Ctrl+E, B), poi **Esegui**. I pulsanti accanto proseguono:

| Pulsante | Che cosa fa | Tasti |
|---|---|---|
| **Continua** | Prosegue fino al punto di interruzione successivo | Ctrl+E, D |
| **Esegui istruzione** | Passa all'attività successiva, anche a una interna | Ctrl+E, S |
| **Esegui istruzione/routine** | Passa all'attività successiva allo stesso livello ed esegue quelle interne senza fermarsi | |
| **Esci da istruzione/routine** | Prosegue finché non si esce dall'attività che contiene quella corrente | |

Un punto di interruzione ferma l'esecuzione prima che la sua attività venga eseguita, e resta sull'attività quando modifichi il workflow. Vengono mostrati anche i passaggi di un flowchart non collegati. Gli sviluppatori hanno provato un punto di interruzione ed **Esegui istruzione/routine** con la release `v6.0.0-rc12` su Windows. Gli altri pulsanti e il resto di questo paragrafo seguono le note della release e il codice sorgente.

La progettazione mostra l'attività in cui un'esecuzione si ferma.

Il motore che esegue il workflow proviene da [Rehosted Workflow Designer](/it/openavalon/showcase#rehosted-workflow-designer) di Andrei Oros.

### GTK Designer {#gtk-designer}

Aggiunge una scheda **Progettazione** ai file `.ui` creati per GTK 4. I file per GTK 3 si aprono solo nell'editor di testo. GTK 4 deve essere installato sul computer.

Un oggetto che rinomini nel designer riceve il nuovo nome anche nel codice, e **Annulla** ripristina entrambi. Gli sviluppatori hanno aperto una finestra con il designer su Windows. Io non l'ho provato.

Mentre trascini un controllo all'interno di un box, una linea mostra dove andrà. Serve OpenDevelop 6.0.1.

### Designer per Uno e WinUI {#uno-and-winui-designer}

È il designer XAML per i progetti Uno Platform su Windows, macOS e Linux, e per i progetti WinUI su Windows, con Hot Reload. Compila il progetto prima di aprirne lo XAML. L'anteprima di un progetto WinUI è sempre chiara. In **Strumenti > Opzioni**, mantieni l'host Surface, che è quello predefinito: l'host Microsoft WinUI non fa parte del componente aggiuntivo. Ho installato questo componente aggiuntivo, ma non ci ho aperto alcun progetto.

### Report designer {#report-designer}

Il componente aggiuntivo **Reporting** progetta report, che sono file `.srd`. Scegli **File > Nuovo > File** e cerca `report` per crearne uno vuoto. Un report ha tre schede: il design, il suo XML in **XmlView** e un'anteprima in **WpfPreview**.

Si lavora con il mouse:

- **Aggiungere un elemento:** trascinalo dal riquadro **Casella degli strumenti** su una sezione, oppure selezionalo lì e disegnalo. Ci sono `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` e `Image`.
- **Modificarlo:** spostalo, anche in un'altra sezione, o trascina le sue maniglie. Disegna un riquadro intorno a più elementi per selezionarli. Il riquadro **Proprietà** mostra ciò che hanno in comune.
- **Altri comandi:** fai clic con il pulsante destro su un elemento per **Taglia**, **Copia**, **Incolla**, **Elimina** e **Visualizza codice**. Su un punto vuoto di una sezione c'è solo **Incolla**. Le sezioni stesse non si possono eliminare.

Un report di SharpDevelop 4 conserva ciò che questo designer non conosce quando lo salvi.

**Gruppi e ordinamento** si modificano in **Proprietà** o in una finestra di dialogo. L'anteprima mostra righe di esempio, non i dati del tuo database, ed esporta in PDF.

Che cosa non funziona come potresti aspettarti:

- `sum()` nel piè di pagina somma tutte le righe del report, non quelle della pagina, come in SharpDevelop 4.
- Un elemento con un testo di più di 200 caratteri potrebbe non essere eliminabile.
- **File > Apri** tramite i tasti, Ctrl+O, non fa nulla mentre il design ha lo stato attivo. Fai prima clic su un altro riquadro.

Con `v6.0.1` su macOS, ho aperto nel designer un report creato dal modello. Non l'ho modificato.

Gli sviluppatori hanno provato il resto su Windows con proprie build di OpenDevelop e del componente aggiuntivo. Con la release `v6.0.0-rc12` hanno spostato un elemento, salvato il report e aperto il menu del pulsante destro. Gli ultimi due punti dell'elenco sono stati osservati con quella release.

### Stride Game Studio {#stride-game-studio}

Gli sviluppatori di OpenDevelop hanno aperto scene con la release `v6.0.0-rc9` su macOS. Può essere aperto un solo gioco Stride alla volta.

Un gioco creato con una versione precedente di Stride richiede un aggiornamento, ad esempio dalla 4.3 alla 4.4. OpenDevelop chiede prima conferma ed elenca che cosa cambia:

- **Ignora** non modifica nulla. Il gioco non si apre.
- **Upgrade** modifica il progetto e apre il gioco. Il file di progetto originale viene conservato in una cartella `.stride-backup-` seguita dall'ora, accanto al gioco.

Un aggiornamento può rovinare degli asset, quindi esegui il commit o copia il gioco prima. Riavvia OpenDevelop dopo **Ignora**: nella release `v6.0.0-rc9`, fino ad allora non si apre alcun gioco Stride, anche se il messaggio dice che puoi chiudere il file e riaprirlo.

Ho provato entrambe le risposte con un piccolo gioco senza asset, in una versione di prova di OpenDevelop 6.0.0 su macOS con Apple silicon.

### Class Diagram {#class-diagram}

Scegli **Diagramma delle classi** nel menu contestuale di un progetto nel riquadro **Progetti**. Crea `<project>.cd` e disegna i tipi del progetto. La riga di stato conta i tipi e le loro relazioni.

Le proprietà che un `record` dichiara nel suo costruttore primario non vengono mostrate. Compaiono solo le proprietà nel corpo del record.

### Profiler {#profiler}

**Analisi > Profiler > Profila il progetto corrente (CPU)** avvia il progetto di avvio e mostra una piccola finestra, "Collecting samples...". Usa il programma, poi scegli **Arresta e mostra il report**. Il report si apre come `cpu.nettrace`, con una sequenza temporale e un **Albero delle chiamate**. I suoi file vengono conservati nella cartella `.od/profiling` della soluzione.

Per un progetto ASP.NET Core la maggior parte dell'albero delle chiamate riguardava il processo `dotnet run` (`Microsoft.DotNet.Cli...`), non l'applicazione web. Il profiler non è stato provato con un progetto console o desktop.

### Code Coverage {#code-coverage}

**Analisi > Test > Esegui tutti i test con code coverage** compila i test, li esegue con AltCover e apre il riquadro **Code coverage**.

Con un progetto xUnit creato dal modello `xunit`, il riquadro elencava gli assembly del framework di test (`xunit.core`, `Microsoft.TestPlatform...`) e non riportava nessuna parte del loro codice come visitata. Il modello non ha un progetto sotto test. La copertura di un progetto separato sotto test non è stata provata.

### Container Manager {#container-manager}

Il riquadro **Contenitori** ha trovato lo strumento da riga di comando `container` di Apple e ne ha mostrato la versione e un conteggio, come "1 containers (1 running), 8 images". L'elenco vero e proprio è rimasto vuoto. **Strumenti > Container Manager** non è stato provato.

Il componente aggiuntivo colora anche i Dockerfile. Vedi [Evidenziazione e completamento per Dockerfile](dockerfile.md).

**Fare il debug di un progetto .NET in un contenitore.** Non l'ho provato. Il progetto deve avere come destinazione .NET 10 o successivo.

- **Add Container Launch Profile** nel menu contestuale di un progetto scrive un profilo di avvio con `"commandName": "Docker"`. Con quel profilo, F5 esegue il debug del progetto in un nuovo contenitore Linux, e Ctrl+F5 lo esegue lì. Il contenitore viene rimosso quando il programma termina.
- **Attach Debugger** nell'elenco dei contenitori collega il debugger a un programma .NET in un contenitore in esecuzione.
- [Hot Reload](debugging.md#change-code-while-it-runs) di C# funziona in un contenitore. Con F5 non serve nient'altro. Con **Attach Debugger**, il contenitore deve essere stato avviato con `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` e deve eseguire la stessa build presente nella cartella di output del progetto. In caso contrario, l'output di **Debug** contiene una riga che inizia con "No Hot Reload:" e ne spiega il motivo, e puoi fare il debug senza.
- Subito dopo l'apertura di un progetto, i suoi riferimenti sono ancora in fase di caricamento. OpenDevelop può allora chiederti di applicare di nuovo la modifica tra un momento.

Hot Reload è stato testato con un'app console .NET 10 in `container` di Apple su macOS con Apple silicon. Progetti web, Docker, Podman, Windows e Linux non sono stati testati.

### Database Explorer {#database-explorer-and-chat}

Il riquadro mostra **Aggiungi connessione...** e un nodo **Database**. Gli sviluppatori hanno creato una connessione a SQLite su Linux e macOS. Io non ne ho provata nessuna.

[Chat](chat.md) fa parte di OpenDevelop e non è un componente aggiuntivo da installare.

### Code Quality {#code-quality}

Apre il **Code Quality Analyzer** con una scheda **Matrice delle dipendenze**, i pulsanti **Aggiungi assembly** e **Aggiungi assembly del progetto corrente**, e "Please select an assembly". Il caricamento di un assembly non è stato provato.

### Toolkit per espressioni regolari {#regular-expressions-toolkit}

Si apre come scheda di documento. Digita un modello in **Regex** e del testo nella casella sottostante, poi scegli **Trova**. Le corrispondenze sono elencate con **Valore**, **Indice**, **Fine**, **Lunghezza** e **Gruppi**. È stato provato solo **Trova**.

### AddIn Scout {#addin-scout}

La scheda si apre con l'elenco dei componenti aggiuntivi e dei loro percorsi a sinistra e i dettagli a destra.

### Icon Editor {#addins-that-did-not-work}

Mostra le immagini di un'icona in tutte le dimensioni e profondità di colore. Gli sviluppatori l'hanno provato su Windows, e io ho aperto un'icona con `v6.0.1` su macOS.

### Regole StyleCop {#stylecop}

Il componente aggiuntivo Source Analysis, che verificava il codice con StyleCop, non viene più rilasciato. Se lo hai, rimuovilo in **Gestione componenti aggiuntivi**. Non serve: [aggiungi il pacchetto NuGet](packages.md#add-a-package) `StyleCop.Analyzers` al tuo progetto C#. Quando compili, il compilatore segnala le regole come avvisi con numeri come SA1300. Ho provato la versione 1.2.0-beta.556 del pacchetto con un piccolo progetto console su macOS e `dotnet build`, non nell'IDE.

## Rimuovere un componente aggiuntivo {#remove-an-addin}

Selezionalo in **Installati** e scegli **Disinstalla** o **Disabilita**, poi riavvia. Vedi [Componenti aggiuntivi](addins.md).
