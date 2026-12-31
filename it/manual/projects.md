# Progetti e soluzioni

Una **soluzione** raggruppa i progetti correlati e un **progetto** produce un programma o una libreria. Il riquadro **Progetti** mostra entrambi come albero: la soluzione, i suoi progetti e i file e le dipendenze di ogni progetto. Se il riquadro non è visibile, aprilo dal menu **Visualizza**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Apri un progetto che hai già](walkthroughs/open-existing-project.md), [Lavora con più progetti](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Aprire una soluzione {#open-a-solution}

Scegli **File > Apri > Progetto/soluzione** (Ctrl+Maiusc+O) e seleziona un file di soluzione (`.sln` o `.slnx`) o un file di progetto. Un file di progetto si apre in una soluzione propria. Per crearne uno nuovo, vedi [Il tuo primo progetto](first-project.md).

### Quando OpenDevelop è già aperto {#choose-a-window}

Dalla versione 6.0.1: se avvii di nuovo OpenDevelop con file da aprire, per esempio con un file manager o dalla riga di comando, chiede **In quale finestra aprire** i file. Scegli una delle finestre aperte o **Nuova finestra** e fai clic su **OK**. **Annulla** non apre nulla. Una soluzione, un progetto o una cartella si apre sempre in una finestra propria.

## I progetti devono essere in stile SDK {#sdk-style}

OpenDevelop supporta solo i progetti in stile SDK. Il file di un progetto di questo tipo indica un SDK, di solito nella prima riga:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Un vecchio file di progetto ha un `ToolsVersion`, importa direttamente file come `Microsoft.CSharp.targets` ed elenca ogni file di origine. Spesso accanto si trova un `packages.config`. Un progetto di questo tipo non è supportato, anche se in parte sembra funzionare. Convertilo prima:

- **Con uno strumento:** in Visual Studio su Windows, chiedi all'agente di modernizzazione di GitHub Copilot di convertire i tuoi progetti allo stile SDK. L'agente trasforma anche `packages.config` in riferimenti a pacchetti. Vedi [Conversione allo stile SDK](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) nella documentazione di Microsoft. Il più vecchio .NET Upgrade Assistant è deprecato.
- **A mano:** crea un nuovo progetto dello stesso tipo e aggiungi i tuoi file di origine, i pacchetti e i riferimenti. Microsoft descrive [il file di progetto](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Non ho provato lo strumento.

I progetti C++ (`.vcxproj`) sono l'eccezione. Richiedono un componente aggiuntivo e funzionano solo su Windows: vedi [Progetti C++](cpp-projects.md).

## Aprire una cartella {#open-a-folder}

**File > Apri > Apri cartella** apre una cartella che non ha bisogno di una soluzione. Il riquadro **Progetti** mostra quindi una **Visualizzazione cartella** dei suoi file, senza `node_modules`, e lo indica nel titolo. Il pulsante **Passa tra le soluzioni e le visualizzazioni disponibili** del riquadro passa dalla cartella alle soluzioni che contiene e viceversa.

Visualizzazione cartella segue i file e le cartelle che altri programmi creano, rinominano o eliminano, quindi non ti serve **Aggiorna**. L'ho verificato su macOS con Apple silicon, non su Windows o Linux.

## App C# basate su file {#file-based-apps}

Un singolo file `.cs` con direttive `#:`, che `dotnet run` esegue senza progetto, funziona nell'IDE. Apri la sua cartella, poi il file: l'editor lo analizza come un programma di questo tipo. **Compila > Compila app basata su file** lo compila, e **Compila > Converti app basata su file in progetto** scrive un progetto in una cartella accanto al file e conserva il file.

Il file non ha bisogno di direttive: funziona anche un file `.cs` con istruzioni di primo livello o un metodo statico `Main`, a meno che la sua cartella o una cartella superiore non contenga un progetto C# (`.csproj` o `.shproj`). In tal caso il file appartiene a quel progetto.

| Per fare questo | Comando |
|---|---|
| Eseguire il debug del file, con punti di interruzione | F5, oppure **Esegui debug app basata su file** nel menu di scelta rapida dell'editor |
| Eseguirlo nel riquadro **Terminale** | Ctrl+F5 (Alt+F5 su macOS), oppure **Esegui app basata su file** nel menu di scelta rapida dell'editor |

I due comandi del menu di scelta rapida funzionano anche senza una cartella aperta o mentre è aperta una soluzione. Con una soluzione aperta, F5 avvia la soluzione.

In una cartella aperta, F5 e Ctrl+F5 avviano il file dell'editor attivo. Se quel file non può essere eseguito da solo, cercano un altro programma nella cartella, ad esempio l'unico file `.cs` di questo tipo al primo livello. Se ce n'è più di uno, OpenDevelop ti chiede di aprire quello da eseguire.

Per passare al programma argomenti o variabili di ambiente, scegli **Debug > Impostazioni di avvio dell'app basata su file**. Il comando apre un file accanto al programma, ad esempio `hello.run.json` per `hello.cs`. Imposta lì `commandLineArgs`. F5 e Ctrl+F5 ne tengono conto.

L'ho provato con un piccolo programma in una versione di test della 6.0.0 su macOS con Apple silicon: punto di interruzione, variabili e output hanno funzionato. Ho provato gli argomenti tramite l'automazione dell'IDE. Non ho provato Windows e Linux.

## Progetti Node {#node-projects}

OpenDevelop ha anche i progetti Node (`.nodeproj`). In una cartella con un `package.json`, **Passa tra le soluzioni e le visualizzazioni disponibili** propone di crearne uno.

Un nuovo progetto si carica su macOS. Non ho verificato Windows e Linux.

## Aggiungere elementi a un progetto {#add-to-a-project}

Il menu **Progetto** e il menu di scelta rapida del riquadro **Progetti** hanno in comune i comandi **Aggiungi**:

| Per fare questo | Comando |
|---|---|
| Creare un progetto nella soluzione | **Aggiungi > Nuovo progetto** |
| Creare un file da un modello, ad esempio una classe | **Aggiungi > Nuovo elemento** |
| Creare un file o una cartella vuoti | **Aggiungi > Nuovo file**, **Aggiungi > Nuova cartella** |
| Usare un file o una cartella già esistenti | **Aggiungi > Aggiungi file esistente**, **Aggiungi > Aggiungi cartella esistente** |

Alcuni comandi compaiono solo dove hanno senso. **Aggiungi > Nuovo progetto**, ad esempio, è disponibile su una soluzione.

Dalla 6.0.1, **Aggiungi > Nuovo elemento** contiene i modelli **Finestra WPF**, **Controllo utente WPF**, **Pagina WPF** e **Dizionario risorse WPF**, oltre a **Windows Form** e **Controllo utente Windows Forms**, in C# e Visual Basic. Compaiono all’inizio dell’elenco, e solo in un progetto che usa WPF o Windows Forms (`UseWPF` o `UseWindowsForms`). Un nuovo file C# riceve lo spazio dei nomi radice del progetto, seguito dai nomi delle sue cartelle.

Una nuova cartella compare subito nel riquadro e ne digiti il nome nella sua riga, come quando [rinomini](#rename) qualcosa.

### Trascinare, copiare e spostare file {#drop-and-paste}

Puoi portare file in un progetto con il mouse o con gli Appunti:

- **Da Esplora file o dal Finder:** trascina file o cartelle su un progetto, una cartella o un file nel riquadro **Progetti**, oppure copiali lì e incollali nel riquadro. OpenDevelop li copia nel progetto.
- **All'interno del riquadro:** trascina un file in un'altra cartella per spostarlo. Tieni premuto Ctrl per copiarlo. Un file che trascini in un altro progetto viene copiato.
- **Con la tastiera:** Ctrl+X, Ctrl+C e Ctrl+V funzionano nel riquadro.

Quando trascini un file su un altro file del progetto, OpenDevelop chiede dove metterlo. **Sotto quel file** lo fa appartenere a quel file, come `Form1.Designer.cs` appartiene a `Form1.cs`. **Nella sua cartella** lo mette accanto al file.

Un file con lo stesso nome viene sostituito solo dopo una richiesta di conferma. Quando sposti, rinomini, copi, escludi, includi o elimini un form o una finestra, i relativi file del designer e di risorse lo seguono.

Il riquadro mostra anche ogni file di un progetto, ad esempio pagine Razor, fogli di stile e immagini.

Questa sezione si basa sul codice sorgente e sulle note sulla versione. Non l'ho provata.

Il riquadro segue i file che un altro programma crea o elimina in una cartella del progetto. Puoi anche fare clic con il pulsante destro nel riquadro e scegliere **Aggiorna** per ricaricare l'albero dal disco.

### Impostare come viene compilato un file {#file-properties}

Seleziona un file nel riquadro **Progetti**. Il riquadro **Proprietà** contiene queste impostazioni del file:

- **Azione di compilazione** indica che cosa fa la compilazione con il file, ad esempio `Compile`, `Content`, `Resource` o `None`. L'elenco contiene le azioni del progetto.
- **Copia nella directory di output** indica se il file viene copiato accanto al programma.
- **Strumento personalizzato** e **Spazio dei nomi dello strumento personalizzato** indicano lo strumento che genera codice dal file, come per i [modelli di testo](text-templates.md).

Una modifica viene scritta subito nel file di progetto. Questo non vale per i progetti C++. Non l'ho ancora provato.

## Vedere i tipi e i membri di un file {#types-in-a-file}

Puoi espandere un file C# di un progetto nel riquadro **Progetti**. Sotto il file si trovano i suoi tipi e, sotto un tipo, i suoi membri.

- Fai doppio clic su un tipo o un membro per aprire il file su quella riga. Un solo clic lo seleziona soltanto.
- Fai doppio clic sul file stesso per aprirlo, come prima.
- Anche Invio apre il file selezionato. Non ho ancora provato questo tasto.

L'elenco segue l'editor: quando modifichi il codice, si aggiorna un istante dopo che smetti di digitare. Non è necessario salvare il file.

Il codice che `#if` esclude nella configurazione corrente del progetto non è nell'elenco. Un file con sole istruzioni di primo livello non ha tipi da mostrare. I file associati, come `Form1.Designer.cs`, restano sotto il file principale, sopra i tipi.

L'ho provato con classi, record, enumerazioni e interfacce in una versione di test della 6.0.0 su macOS con Apple silicon, tramite l'automazione dell'IDE. Gli sviluppatori di OpenDevelop l'hanno provato su Windows. Per un assembly compilato, vedi [Trovare un tipo o un membro](assemblies.md#find-a-type).

## Eliminare file {#delete}

Fai clic con il pulsante destro su un file o una cartella nel riquadro **Progetti** e scegli **Elimina**. La prima volta OpenDevelop chiede anche dove mettere i file eliminati: **Sposta nel Cestino** o **Elimina definitivamente**. **Annulla** non elimina nulla e la domanda ricompare la volta successiva. Su macOS e Linux si tratta del Cestino del sistema.

OpenDevelop conserva la tua risposta. Per cambiarla, usa **Usa Cestino quando elimini i file** in **Strumenti > Opzioni > Generale > Carica/Salva**. Se il Cestino non accetta un file, il file resta dove si trova.

In Visualizzazione cartella, **Rinomina** ed **Elimina** funzionano per i file. Il menu di una cartella non li contiene.

Il tasto Canc fa lo stesso per gli elementi selezionati, anche per più file insieme. Su un Mac è il tasto con la dicitura «delete». Una cartella resta nel riquadro quando ne viene eliminato l'ultimo file.

**Mostra tutti i file**, nella barra degli strumenti del riquadro, mostra anche i file che non appartengono al progetto. Per aggiungerne uno, fai clic con il pulsante destro sul file e scegli **Includi nel progetto**. Ho provato il pulsante, e il comando del tasto Canc con l'ultimo file di una cartella, in una versione di test della 6.0.0 su macOS tramite l'automazione dell'IDE. Non ho provato il tasto stesso, più file insieme o **Includi nel progetto**.

Ho provato **Elimina** nel menu su macOS con Apple silicon, non su Windows o Linux.

## Rimuovere un file mancante {#missing-files}

Un progetto può indicare un file che non è più sul disco. Per toglierlo dal progetto, fai clic con il pulsante destro sul file nel riquadro **Progetti** e scegli **Rimuovi** o **Rimuovi dal progetto**. Ho provato **Rimuovi** su macOS.

## Riferimenti e pacchetti {#references-and-packages}

**Progetto > Aggiungi riferimento** aggiunge un altro progetto o un assembly al progetto selezionato. **Progetto > Gestisci pacchetti** installa i pacchetti NuGet; vedi [Compilazione](building.md#packages).

## Il progetto di avvio {#the-startup-project}

L'esecuzione e il debug avviano il **progetto di avvio**. Per cambiarlo, fai clic con il pulsante destro su un progetto e scegli **Imposta come progetto di avvio**. Quando una soluzione contiene più di un programma, fai clic con il pulsante destro sulla soluzione e scegli **Configura progetti di avvio**.

F5 (debug) e Ctrl+F5 (esecuzione senza il debugger) avviano sempre il progetto di avvio, indipendentemente da ciò che è selezionato nel riquadro **Progetti**.

Su Windows, Ctrl+F5 tiene aperta la finestra di un programma console finché non premi un tasto. Non l'ho provato. In macOS e Linux il programma viene eseguito nel riquadro **Terminale**, a meno che non disattivi **Esegui i programmi console nella finestra Terminale, che ne riceve l'input** in **Strumenti > Opzioni > Debug**.

F5 esegue il debug di ogni progetto impostato su **Avvia**, non solo del primo. **Arresta** li termina tutti e **Riavvia** li compila e li avvia tutti di nuovo. Vedi [Eseguire il debug di più programmi](debugging.md#debug-several-programs). In un'esecuzione il debug riguarda una sola pagina web e una sola app Android; le altre pagine si aprono nel tuo browser abituale e un'altra app Android viene eseguita senza il debugger. L'output Debug indica la pagina di cui non viene eseguito il debug.

Ho provato F5 e **Arresta** con due progetti console su macOS con Apple silicon, e F5 e Ctrl+F5 con un file o la soluzione selezionati su Windows, con versioni di test della 6.0.0. Non ho provato **Riavvia**, le pagine web o le app Android.

I comandi **Esegui progetto** ed **Esegui progetto senza debugger** dello stesso menu avviano un solo progetto, qualunque sia il progetto di avvio.

## Dockerfile e Containerfile {#dockerfile-and-containerfile}

Un file chiamato `Dockerfile` o `Containerfile` è uno dei file di un progetto. Altri file senza estensione, come `README` e `Makefile`, non lo sono.

Un `Dockerfile` che ho scritto nella cartella di un progetto console al di fuori dell'IDE è comparso da solo.

## Progetti condivisi {#shared-projects}

Un progetto condiviso (`.shproj`) contiene file di origine che altri progetti compilano come propri. Non ha un output proprio. OpenDevelop lo carica: compare nel riquadro **Progetti** con i suoi file, e un progetto che importa il suo file `.projitems` li compila. L'ho provato con un progetto console su macOS; i file erano stati scritti a mano, non creati nell'IDE.

## Modificare il file di progetto {#edit-the-project-file}

Fai clic con il pulsante destro su un progetto e scegli **Modifica file di progetto** per modificare il suo `.csproj` nell'editor. **Progetto > Opzioni progetto** mostra le impostazioni del progetto in una finestra; vedi [Opzioni di un progetto](building.md#project-options). Scegli **Proprietà** per vedere le proprietà dell'elemento selezionato.

Quando modifichi un file importato da un progetto, come `Directory.Build.props`, `Directory.Build.targets` o `Directory.Packages.props`, dalla versione 6.0.1 la modifica ha effetto senza riavviare. Questo vale anche per un nuovo file con questi nomi e per una modifica fatta da Git o da un altro editor. OpenDevelop controlla questi file quando torni alla sua finestra, quando ne salvi uno e dopo un comando Git nell'IDE. Per le modifiche dall'esterno, **Controlla modifiche esterne ai file** in **Strumenti > Opzioni > Generale > Carica/Salva** deve essere attivo, come lo è per impostazione predefinita.

## Trovare i file sul disco {#find-the-files-on-disk}

Fai clic con il pulsante destro su un progetto o un file per questi comandi:

- **Apri cartella in Esplora file** mostra la cartella nel file manager. Da 6.0.1, su macOS si chiama **Apri cartella nel Finder** e su Linux **Apri cartella nel gestore file**.
- **Apri cartella di output** mostra dove la compilazione scrive il programma.
- **Apri nel terminale** avvia un terminale in quella cartella.

I primi due comandi usano il file manager del sistema. Non li ho provati su macOS e Linux.

## Rinominare {#rename}

Fai clic con il pulsante destro su un file, una cartella, un progetto o una cartella di soluzione nel riquadro **Progetti** e scegli **Rinomina**. F2 fa lo stesso per l'elemento selezionato, e puoi rinominare anche la soluzione. In questo caso anche il suo file di impostazioni riceve il nuovo nome.

Digiti il nuovo nome nella riga dell'albero:

- Il nome corrente è selezionato; per un file, solo la parte prima del primo punto.
- Invio accetta il nuovo nome, e così anche un clic altrove. Esc mantiene quello vecchio.
- Un nome non valido viene contrassegnato mentre digiti, con il motivo sotto. In questo caso Invio non fa nulla. Se lasci la riga, resta il vecchio nome e la barra di stato indica perché.

Non ho ancora provato a digitare lì.

Un file aperto nell'editor resta aperto con il nuovo nome, con le modifiche che non hai salvato. Un nuovo nome già usato da un altro file non cambia nulla.

Solo il file riceve il nuovo nome. Per rinominare una classe in tutti i file che la usano, vedi [l'editor](editor.md#rename).

Con versioni di test della 6.0.0 ho rinominato una soluzione, un file, un file aperto con modifiche non salvate e una cartella su macOS con Apple silicon, tramite l'automazione dell'IDE. Non ho provato Linux.
