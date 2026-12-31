---
description: Esegui il debug di un programma .NET in OpenDevelop. Punti di interruzione, esecuzione passo passo, variabili, espressioni di controllo, collegamento a un processo e profili di avvio, con le scorciatoie.
---

# Debug

Questa pagina usa un piccolo programma. Per seguire i passaggi, crea un'app console come in [Il tuo primo progetto](first-project.md) e sostituisci il contenuto di `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Impara C#](walkthroughs/learn-csharp.md), [Il tuo primo programma console](walkthroughs/first-console-program.md), [Scrivi un programma TypeScript](walkthroughs/first-node-program.md), [Debug avanzato](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Fermarsi su una riga {#stop-at-a-line}

1. Fai clic nel margine a sinistra di `total += i;`, oppure porta il cursore sulla riga e premi F9. Un segno rosso indica il punto di interruzione.
2. Premi F5. Il programma si avvia e si ferma prima di eseguire quella riga.
3. Guarda il riquadro **Variabili locali**: `total` è 0 e `i` è 1.
   ![Il programma è fermo al punto di interruzione e il riquadro mostra le variabili](../../manual/images/debugging.png)

4. Premi F10 per eseguire la riga. `total` diventa 1.
5. Premi F5 per continuare finché il punto di interruzione non viene raggiunto di nuovo, oppure Maiusc+F5 per terminare il programma.

## Comandi {#commands}

| Per fare questo | Comando | Scorciatoia |
|---|---|---|
| Avviare nel debugger | **Debug > Esegui** | F5 |
| Avviare senza il debugger | **Debug > Esegui senza debugger** | Ctrl+F5 (Alt+F5 su macOS) |
| Impostare o rimuovere un punto di interruzione | **Debug > Attiva/disattiva punto di interruzione** | F9 |
| Eseguire la riga | **Debug > Esegui istruzione/routine** | F10 |
| Entrare nel metodo che la riga chiama | **Debug > Esegui istruzione** | F11 |
| Completare il metodo e fermarsi nel chiamante | **Debug > Esci da istruzione/routine** | Maiusc+F11 |
| Eseguire fino al punto di interruzione successivo | **Debug > Continua il debug** | F5 |
| Fermare un programma in esecuzione nel punto in cui si trova | **Debug > Interrompi** | |
| Terminare il programma | **Debug > Arresta processo** | Maiusc+F5 |
| Terminare il debug e lasciare il programma in esecuzione | **Debug > Scollega** | |

Mentre il programma è fermo, il menu di scelta rapida dell'editor contiene anche **Esegui fino al cursore** e **Imposta istruzione corrente**.

Dalla versione 6.0.1, Ctrl+F10 (Cmd+F10 su macOS) esegue fino alla riga del cursore durante il debug. Inoltre, dalla 6.0.1, i documenti in finestre proprie e i gruppi di schede restano dove sono quando il debug inizia o termina, e la tastiera torna al documento.

## Punti di interruzione con altre funzioni {#breakpoints-that-do-more}

Fai clic con il pulsante destro su un punto di interruzione per cambiare quando si ferma:

- **Condizionale**: solo se un'espressione è vera, ad esempio `i == 2`.
- **Numero di passaggi**: solo quando la riga è stata raggiunta un certo numero di volte. Scrivi `5`, `>=5`, oppure `%3` per una volta ogni tre.
- **Log**: non si ferma, ma scrive un messaggio nell'output.

Il riquadro **Punti di interruzione** elenca tutti i punti di interruzione. Lì puoi disabilitarne uno senza perderlo.

## Esaminare il programma {#look-at-the-program}

Questi riquadri si trovano nel menu **Visualizza > Debug**:

| Riquadro | Che cosa mostra |
|---|---|
| **Variabili locali** | Le variabili del metodo corrente |
| **Espressioni di controllo** | Le espressioni che inserisci |
| **Stack di chiamate** | Le chiamate che hanno portato alla riga corrente; fai doppio clic su una chiamata per raggiungerla |
| **Thread** | I thread del programma |
| **Console** | Valuta un'espressione che digiti |
| **Moduli caricati** | Gli assembly caricati |

## Scegliere che cosa avvia F5 {#choose-what-f5-starts}

F5 avvia il progetto di avvio, che imposti con **Progetto > Imposta come progetto di avvio**. L'elenco sulla barra degli strumenti Debug contiene i profili del suo file `Properties/launchSettings.json`, che impostano argomenti, variabili di ambiente e URL. Per un progetto destinato a più piattaforme, l'elenco determina anche quale viene eseguita.

Puoi eseguire il debug di una cartella che [apri senza una soluzione](projects.md#open-a-folder) tramite il suo file `.vscode/launch.json`. Ho provato una configurazione `node`: il pulsante **Esegui** della barra degli strumenti ha avviato il programma con i suoi `args`, e il programma si è fermato a un punto di interruzione. È necessario Node.js. Altri tipi di configurazione non sono stati provati.

## Eseguire il debug di un programma già in esecuzione {#debug-something-that-already-runs}

**Debug > Collega al processo** collega il debugger a un programma .NET in esecuzione. **Debug > Debug di un eseguibile** avvia un programma che non fa parte della soluzione. Puoi collegarti a un processo anche mentre stai già eseguendo il debug di un programma.

Per terminare il debug, scegli uno di questi comandi:

| Comando | Un programma a cui ti sei collegato | Un programma avviato da OpenDevelop |
|---|---|---|
| **Debug > Arresta processo** | Resta in esecuzione | Termina |
| **Debug > Scollega** | Resta in esecuzione | Resta in esecuzione |

Entrambi agiscono su tutti i programmi di cui esegui il debug. Un programma collegato resta in esecuzione anche quando chiudi OpenDevelop. Ho provato i due comandi su macOS con app console, non su Windows o Linux, e non ho provato a chiudere OpenDevelop.

**Debug > Ricollega al processo** si collega di nuovo all'ultimo programma, anche se nel frattempo è stato riavviato. L'ho provato con un'app console su macOS.

## Eseguire il debug di più programmi {#debug-several-programs}

Il debugger può gestire più programmi alla volta, ad esempio più [progetti di avvio](projects.md#the-startup-project), i servizi di un'app [Aspire](aspire.md) o un processo a cui ti colleghi durante il debug. Quando un programma si ferma, anche gli altri vengono messi in pausa e **Continua** li fa proseguire tutti. Per lasciare gli altri in esecuzione, deseleziona **Interrompi tutti i programmi quando uno di essi si arresta** in **Strumenti > Opzioni > Debug**. Non ho provato questa pausa.

I riquadri del debugger, **Continua** e i comandi di esecuzione passo passo seguono un solo programma. Per sceglierlo, usa l'elenco dei processi sulla barra degli strumenti Debug, oppure fai doppio clic sul programma nella finestra **Processi**. Se un altro programma si ferma mentre ne esamini uno già fermo, l'IDE lo mostra dopo che hai continuato.

**Arresta** termina il debug di tutti i programmi. Quelli a cui ti sei collegato restano in esecuzione.

Ho provato due progetti di avvio e due servizi di un'app Aspire su macOS con Apple silicon, tramite l'automazione dell'IDE: entrambi i programmi erano nell'elenco, ognuno poteva essere scelto e **Arresta** li ha terminati. Mi sono anche collegato a un secondo programma: **Arresta** ha terminato quello avviato e quello collegato è rimasto in esecuzione. Non ho provato il caso in cui un altro programma si ferma mentre ne esamini uno.

## Entrare in un pacchetto {#step-into-a-package}

Il debugger può aprire il codice sorgente di un pacchetto NuGet tramite SourceLink, se il pacchetto registra dove si trova il codice. Il codice sorgente viene scaricato quando entri nel pacchetto con il debugger o selezioni uno dei suoi frame. Non l'ho provato.

## Eseguire il debug di codice senza sorgente {#decompiled-code}

Puoi eseguire il debug di una libreria senza il suo codice sorgente. OpenDevelop la decompila in C#.

1. Metti in pausa il programma, ad esempio a un punto di interruzione.
2. La finestra **Stack di chiamate** omette i frame delle librerie. Fai clic con il pulsante destro al suo interno e scegli **Mostra codice esterno**. Il frame decompilato in cui il programma si è fermato è sempre nell'elenco.
3. Fai doppio clic su un frame della libreria. Il file decompilato si apre sull'istruzione in esecuzione.
4. Imposta punti di interruzione in quel file, esamina le variabili locali o procedi passo passo.

La scheda ha un lucchetto e **[decompiled]** dopo il nome, e la libreria compare nel riquadro **Progetti**. Puoi leggere il codice ma non modificarlo. I punti di interruzione vengono raggiunti anche quando avvii di nuovo il programma. Se il debugger trova i simboli e il codice sorgente originali della libreria, mostra quelli e non decompila.

Puoi anche fare clic con il pulsante destro su una libreria nella finestra **Moduli caricati** e scegliere **Apri codice decompilato**. Vedi [Leggere un assembly senza il codice sorgente](assemblies.md).

**Esegui istruzione** entra nel codice di una libreria solo quando **Usa 'Just My Code' per il debug passo passo** è disattivata in **Strumenti > Opzioni > Debug**. Per impostazione predefinita è attiva, e allora **Esegui istruzione** resta nel tuo codice. Con l'opzione disattivata, il debugger si ferma anche in piccole funzioni di supporto di .NET; **Esci da istruzione/routine** ti riporta indietro.

Una libreria grande richiede tempo al primo utilizzo: per la libreria principale di .NET sono serviti da 20 a 25 secondi sul mio computer e più di due minuti in una macchina virtuale lenta. La barra di stato mostra l'avanzamento e **Annulla** interrompe l'operazione. In questo caso il codice non è disponibile finché non avvii di nuovo il debug.

Se non si apre alcun codice:

- **Decompila il codice senza simboli durante il debug** potrebbe essere disattivata in **Strumenti > Opzioni > Decompilatore**. In questo caso la barra di stato lo segnala.
- Alcune librerie non hanno una voce nella directory di debug e OpenDevelop non può crearne i simboli. Il riquadro **Output** lo segnala.

L'ho provato su macOS e Linux, e gli sviluppatori l'hanno provato su Windows, con librerie di .NET e Newtonsoft.Json.

## Eseguire il debug di C# e C++ insieme {#native-code}

Su Windows x64, una sola sessione di debug può comprendere un programma C# e le librerie C++ che chiama.

1. Compila la libreria C++ con le informazioni di debug e conserva il suo file `.pdb`.
2. Apri le opzioni del progetto C# con **Progetto > Opzioni progetto**. Nella pagina **Debug**, seleziona **Esegui il debug anche del codice nativo (C++, in Windows x64)**. Per impostazione predefinita è disattivata.
3. Imposta punti di interruzione nei file `.cs` e `.cpp` e premi F5.

La finestra **Stack di chiamate** mostra quindi le chiamate di entrambi i linguaggi in un unico elenco. Le variabili locali e i parametri delle funzioni C++ vengono mostrati con le loro strutture, e **Esegui istruzione**, **Esegui istruzione/routine** ed **Esci da istruzione/routine** passano da C# a C++ e viceversa.

L'opzione corrisponde alla proprietà `EnableUnmanagedDebugging` del progetto. Per attivarla solo per un profilo di avvio, scrivi questo in `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Che cosa non fa:

- Funziona solo su Windows x64. Sugli altri sistemi il debug riguarda solo il codice C#.
- È destinata ai programmi che avvii con F5, non a **Collega al processo**.
- Puoi vedere i valori delle variabili C++, ma non modificarli. Un'espressione di controllo può indicare solo variabili, membri ed elementi, ad esempio `a.b->c[1]`.
- Un punto di interruzione nel codice C++ non può avere una condizione.
- Hot Reload è disattivato. L'output **Debug** lo segnala.
- Il programma termina quando interrompi il debug. Non puoi scollegarti dal programma.
- Il codice C++ senza simboli non ha un sorgente in cui fermarsi.

Le librerie C++/CLI, compilate con `/clr`, non richiedono l'opzione: il debug del loro codice gestito avviene come per C#.

Gli sviluppatori l'hanno provato nell'IDE su Windows x64, con una versione di test della 6.0.0 e il debugger incluso. Io non l'ho provato.

Per aprire e compilare in OpenDevelop anche la libreria C++, vedi [Progetti C++](cpp-projects.md).

## Modificare il codice durante l'esecuzione {#change-code-while-it-runs}

**Debug > Avvia Hot Reload** avvia il programma con Hot Reload, se il tipo di progetto lo supporta. Modifica il codice, poi scegli **Debug > Applica modifiche Hot Reload**. In **Strumenti > Opzioni > Debug > Generale** puoi impostare l'applicazione delle modifiche a ogni salvataggio. Hot Reload è disattivato quando [esegui il debug anche del codice C++](#native-code).

Hot Reload per C# funziona anche dopo **Debug > Collega al processo**, se il programma è stato avviato con la variabile di ambiente `DOTNET_MODIFIABLE_ASSEMBLIES=debug` ed è la build che si trova nella cartella di output del progetto. L'ho provato su macOS con un'app console: è stata applicata una modifica non salvata. Non è stato eseguito su Linux. Quando il programma non può accettare modifiche, ad esempio perché la variabile manca, l'output **Debug** contiene una riga che inizia con «No Hot Reload:» e indica il motivo. Per i contenitori, vedi [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Altre finestre e altri comandi {#more-debugger-windows}

Ho provato questa parte con una versione di test della 6.0.0 su macOS con Apple silicon, con una piccola app console, tramite l'automazione dell'IDE. Ciò che non ho provato è indicato. I test del progetto per queste funzionalità vengono eseguiti su Windows e macOS. Su Linux viene controllato solo il debug di base.

**Altre finestre.** **Auto**, **Stack in parallelo**, **Memoria**, **Registri** e **Disassembly** sono nuove. **Controllo immediato** (Maiusc+F9) valuta un'espressione e la segue mentre procedi passo passo. Nella finestra **Thread** puoi bloccare i thread, passare dall'uno all'altro e contrassegnare quelli che vuoi ritrovare; non ho provato i contrassegni.

- **Attività** elenca le attività non terminate del programma: i metodi `async` in attesa di un `await` e le attività eseguite da un thread. L'elenco nella parte superiore di **Stack in parallelo** passa dai thread alle attività e viceversa.
- **Espressioni di controllo in parallelo** mostra i valori delle tue espressioni in ogni chiamata del metodo corrente, su tutti i thread.
- **Esplora analisi dello stack** accetta un'analisi dello stack che incolli, ad esempio da un log. Fai doppio clic su una riga per raggiungere il suo codice nella soluzione aperta. Un percorso di un altro computer viene associato in base al nome del file.
- **Struttura ad albero visuale attiva** ed **Esplora proprietà attive** mostrano gli elementi di un programma WPF in esecuzione e le loro proprietà. Avvia il programma con Hot Reload. **Seleziona elemento** ti permette di fare clic su un elemento del programma per trovarlo nell'albero, dove puoi modificare un valore locale. Mentre il programma è in pausa, le due finestre non mostrano nulla di nuovo. Non le ho provate.

  Da 6.0.1, quando punti sul badge di Hot Reload nella barra del titolo del programma in esecuzione, compaiono due pulsanti corrispondenti. **Struttura ad albero visuale attiva** porta in primo piano l'IDE con quella finestra, e **Seleziona elemento** avvia o termina la selezione di un elemento.

La finestra **Registri** contiene anche i registri vettoriali e i registri di controllo a virgola mobile: da `V0` a `V31` su ARM64 e da `XMM0` a `XMM15` su x64. Un programma x86 a 32 bit non ne ha. Compaiono solo mentre è selezionato il primo frame dello stack delle chiamate. La descrizione comando di un registro vettoriale lo interpreta come valori double, float e interi. Ho visto i registri da `V0` a `V31` su macOS con Apple silicon; x64 non è stato provato.

**Programmi console nel terminale.** Un programma console di cui esegui il debug viene eseguito nel riquadro **Terminale**, dove puoi digitarne l'input. Il riquadro resta in primo piano durante il debug e dopo la fine del programma. Per avere invece l'output del programma nell'output **Debug**, disattiva **Esegui i programmi console nella finestra Terminale, che ne riceve l'input** in **Strumenti > Opzioni > Debug**. Se non è stato possibile avviare il programma, passa in primo piano l'output **Debug**, con il motivo. Non ho provato un programma che non può essere avviato.

In macOS e Linux anche un programma console avviato senza il debugger (Ctrl+F5, su macOS Alt+F5) viene eseguito nel riquadro **Terminale**, in base alla stessa opzione. In Windows mantiene una propria finestra della console. **Arresta processo** (Maiusc+F5) non è disponibile per un programma di questo tipo: premi Ctrl+C nella sua scheda o chiudi la scheda.

**Modificare un valore.** Nella finestra **Variabili locali**, assegna un nuovo valore a una variabile locale. Lì puoi anche modificare i membri e gli elementi di matrice di un valore espanso. La modifica in **Espressioni di controllo**, in **Controllo immediato** e nella descrizione comando non è stata provata.

**Trovare un valore.** **Variabili locali**, **Auto** e **Espressioni di controllo** hanno una barra di ricerca che cerca un nome, un valore o un tipo, anche all'interno dei valori espansi. Resta nascosta finché non ti serve: premi Ctrl+F (Cmd+F su macOS) nel riquadro, oppure fai clic con il pulsante destro accanto alle righe e scegli **Trova** nel menu. Esc la chiude e mostra di nuovo tutti i valori. **Mostra valori in esadecimale**, nel menu di scelta rapida di un valore, cambia la visualizzazione di tutti i numeri.

**Raccolte.** Il visualizzatore di un elenco o di una matrice mostra una riga per ogni elemento e una colonna per ciascuno dei suoi membri. Puoi filtrare e ordinare le righe ed esportarle in un file CSV. Non l'ho provato.

**Punti di interruzione con altre funzioni.** Fai clic con il pulsante destro su un punto di interruzione per renderlo **Temporaneo**, in modo che venga rimosso dopo aver fermato il programma, per limitarlo a un thread o a un processo con **Filtro**, oppure per farlo dipendere da un altro punto di interruzione con **Attendi**. Assegna **Etichette** ai punti di interruzione per raggrupparli nella finestra **Punti di interruzione**. La casella di controllo di un gruppo attiva o disattiva tutti i suoi punti di interruzione. **Esporta punti di interruzione** e **Importa punti di interruzione** li salvano in un file e li rileggono. Non ho provato **Filtro** e **Attendi**.

**Spostarsi nel programma.** **Forza esecuzione fino al cursore** arriva alla riga del cursore e ignora i punti di interruzione lungo il percorso. **Mostra istruzione successiva** torna all'istruzione che verrà eseguita dopo, quando hai guardato altro codice. La barra degli strumenti **Debug** elenca i thread e gli stack frame mentre il programma è in pausa. Di questi tre ho provato solo il primo.

**Una seconda istanza.** **Debug > Avvia nuova istanza**, nel menu di scelta rapida di un progetto, lo avvia di nuovo accanto ai programmi di cui stai già eseguendo il debug.

**Generatori di codice sorgente.** Un progetto di generatore o analizzatore con un profilo di avvio `DebugRoslynComponent` si avvia con F5 e i suoi punti di interruzione vengono raggiunti. Non l'ho provato.

**Punti di interruzione ed esecuzione passo passo.** Un punto di interruzione di funzione ferma il programma in un metodo in base al nome: **Debug > Nuovo punto di interruzione di funzione**. Un punto di snapshot registra le variabili senza fermare il programma, nella finestra **Snapshot**. **Debug > Esegui istruzione specifica** elenca le chiamate della riga e scegli tu quella in cui entrare. **Run to Click** mostra una freccia accanto a una riga mentre il programma è in pausa, e un clic esegue il programma fino a quel punto. L'opzione che tiene sospesi gli altri thread durante l'esecuzione passo passo non è stata provata.

**Nell'editor.** Mentre il programma è in pausa, i valori delle variabili compaiono in piccoli fumetti colorati dopo le righe che le usano: grigio-blu per un valore, arancione per un valore cambiato dall'ultimo arresto e verde chiaro per il tempo richiesto da un passaggio. Un valore che non entra nella larghezza dell'editor viene abbreviato o omesso, quindi un editor più largo mostra di più. Per disattivare i valori, deseleziona **Mostra i valori delle variabili alla fine delle righe durante il debug** in **Strumenti > Opzioni > Debug**.

I PerfTips mostrano quanto tempo ha richiesto un passaggio, e un suggerimento dati può essere fissato alla sua riga. Le stringhe JSON hanno un visualizzatore che le mostra come albero. Quelli per HTML e immagini non sono stati provati.

**Eccezioni.** Quando un'eccezione ferma il programma, una scheda sotto la riga ne mostra il tipo e il messaggio, al posto di una finestra di richiesta.

**Librerie.** Il debugger cerca i simboli originali di una libreria nelle tue cartelle dei simboli e, se attivi questa funzione, nei server di simboli. Mostra il codice sorgente originale prima di ricorrere alla [decompilazione](#decompiled-code). L'ho provato con Newtonsoft.Json. Viene mostrato anche il codice sorgente incorporato in un PDB; questo non è stato provato.

**Dump di memoria.** **Debug > Debug di un dump di memoria** apre un file di dump, così puoi leggerne i thread, gli stack e le variabili. Il dump deve provenire dallo stesso sistema operativo e dalla stessa architettura dell'IDE. Ho aperto un dump scritto dal runtime .NET quando un programma si è arrestato in modo anomalo (`DOTNET_DbgEnableMiniDump=1`) e uno che ho salvato a un punto di interruzione con **Debug > Salva dump con nome**.

**Just My Code.** All'inizio l'opzione in **Strumenti > Opzioni > Debug** è attiva. Con l'opzione disattivata, **Esegui istruzione** entra [nelle librerie](#decompiled-code).

## Se un punto di interruzione non viene raggiunto {#if-a-breakpoint-is-not-hit}

- Compila la configurazione Debug. Il codice Release è ottimizzato, quindi una riga potrebbe non esistere più separatamente.
- Compila di nuovo se il codice è cambiato dopo l'ultima compilazione.
