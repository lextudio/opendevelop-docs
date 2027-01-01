# Modificare il codice

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Leggi e migliora il codice](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Completamento {#completion}

Nei file C# e Visual Basic, e negli altri linguaggi con supporto del linguaggio, mentre digiti si apre un elenco di suggerimenti. Continua a digitare per restringerlo, usa i tasti freccia per muoverti e premi Tab o Invio per inserire la voce selezionata.

![L'elenco dei suggerimenti dopo aver digitato plants. in un file C#](../../manual/images/completion.png)

- Ctrl+Spazio apre l'elenco a richiesta.
- Ctrl+Maiusc+Spazio mostra i parametri del metodo che stai chiamando.

**Strumenti > Opzioni > Editor di testo > Completamento del codice** stabilisce quando si apre l'elenco e quali tasti inseriscono una voce.

L'elenco fornisce anche altre informazioni, come nell'immagine:

- Accanto a un nome vedi i suoi parametri e, alla fine della riga, il suo tipo o spazio dei nomi. Le lettere che hai digitato sono in grassetto, e un membro obsoleto è barrato.
- I pulsanti sotto l'elenco mostrano solo alcuni tipi di voci, come metodi o tipi. Posiziona il puntatore su un pulsante per vederne il tipo.
- **Non importati** mostra o nasconde le voci il cui spazio dei nomi il tuo file non usa ancora. OpenDevelop ricorda questa scelta.
- Un tasto come `.` o `(` inserisce la voce solo dove il linguaggio lo consente. Dove digiti un nuovo nome, come il parametro di una lambda, la inseriscono solo Tab e Invio.
- Nei linguaggi con un server di linguaggio, Tab può sostituire l'intera parola in corrispondenza del cursore, se il server lo supporta.

Quanto vedi dipende dal linguaggio. L'immagine proviene da Windows. Non ho ancora provato i pulsanti e i tasti.

## Suggerimenti durante la lettura {#hints-while-you-read}

L'editor mostra di più di ciò che il linguaggio conosce. Funziona in C# e in qualsiasi linguaggio il cui server di linguaggio lo offra.

![Codice C# con suggerimenti inline, un simbolo evidenziato e indicatori di riduzione nel margine](../../manual/images/editor-language.png)

- I **suggerimenti inline** sono piccoli testi grigi nella riga. Indicano il parametro a cui va un valore (`scale:`, `label:`) e il tipo che `var` rappresenta (`: double`). Sono nell'immagine sopra.
- **Occorrenze evidenziate**: posiziona il cursore su un simbolo e gli altri suoi usi nel file ricevono uno sfondo.
- La **guida dei parametri** si apre quando digiti una virgola in una chiamata, e il parametro su cui ti trovi è in grassetto. Le note di rilascio dicono che si apre anche con `(` e con Ctrl+Maiusc+Spazio, e che elenca gli overload di un metodo.

  ![Guida dei parametri per Square.Area, con il secondo parametro in grassetto](../../manual/images/parameter-help.png)

- La **riduzione del codice** segue la struttura del codice, vedi [Riduzione del codice](#folding).

I suggerimenti inline si possono disattivare in **Strumenti > Opzioni > Editor di testo > Indicatori e righelli**, con **Mostra suggerimenti inline per parametri e tipi**. **Evidenzia simboli** nella stessa pagina disattiva le occorrenze.

## Lampadina {#light-bulb}

Quando OpenDevelop può correggere o migliorare il codice in corrispondenza del cursore, mostra una lampadina. Fai clic su di essa per vedere i suggerimenti. Provengono da Roslyn e dagli analizzatori del tuo progetto.

## Spostarsi nel codice {#moving-around}

| Vai a | Comando | Scorciatoia |
|---|---|---|
| Una riga, un tipo o un file | **Cerca > Vai a** | Ctrl+G |
| La definizione di un simbolo | **Cerca > Vai alla definizione** | F12, o Ctrl+clic |
| L'implementazione di un membro di interfaccia | **Cerca > Vai all'implementazione** | Ctrl+F12 |
| Il tipo di una variabile o di un membro | **Cerca > Vai alla definizione del tipo** | |
| Tutti gli usi di un simbolo | **Cerca > Trova riferimenti** | Maiusc+F12 |
| I punti che chiamano un metodo | **Cerca > Trova chiamanti** | |
| I metodi chiamati da un metodo | **Cerca > Trova funzioni chiamate** | |
| Tipi derivati e override | **Cerca > Trova simboli derivati** | F6 |
| Tipi e membri di base | **Cerca > Trova simboli di base** | Alt+Home |
| La parentesi graffa corrispondente | **Cerca > Vai alla parentesi graffa corrispondente** | Ctrl+] |
| La scheda successiva | **Finestra > Finestra successiva** | Ctrl+Tab |

**Cerca > Vai a** (Ctrl+G) elenca anche i simboli della soluzione, come tipi e metodi, un istante dopo che hai digitato. I chiamanti e i metodi chiamati vengono mostrati nel riquadro **Risultati della ricerca**. Vai all'implementazione e Vai alla definizione del tipo saltano direttamente al punto. Che cosa facciano quando i punti sono più di uno non è stato provato.

In una soluzione grande, **Trova riferimenti** può richiedere un minuto o più. La barra di stato mostra che è in esecuzione, e il pulsante **Annulla** lì presente lo interrompe.

### Quanto spesso viene usato qualcosa {#openlens}

In C# e Visual Basic, una riga sopra ogni tipo e membro indica quanto spesso viene usato, ad esempio "3 references". È OpenLens. Fai clic su di essa per l'elenco dei punti. Il conteggio arriva al massimo a "99+ references", come in Visual Studio. L'elenco li contiene comunque tutti, ma in una soluzione grande può richiedere un minuto o più per aprirsi; la barra di stato mostra che la ricerca è in corso.

Un segnalibro contrassegna una riga a cui vuoi tornare. Ctrl+K, Ctrl+K ne imposta o rimuove uno, e Ctrl+K, Ctrl+N e Ctrl+K, Ctrl+P passano al successivo e al precedente. Il riquadro **Segnalibri** li elenca tutti.

## Trascinamento della selezione {#drag-and-drop}

Puoi usare il mouse tra OpenDevelop e altri programmi:

- Rilascia un file sull'editor per aprirlo.
- Trascina il testo selezionato in un altro programma, o il testo di un altro programma nell'editor. Esc annulla il trascinamento.

Questo è stato provato su Windows, così come la copia di testo nel Blocco note e viceversa. Non l'ho provato su macOS e Linux.

## Inserimento e sovrascrittura {#insert-and-overwrite}

La barra di stato mostra **INS** quando la digitazione inserisce testo e **SSC** quando sovrascrive il testo dopo il cursore. Il tasto Ins passa dall'una all'altra modalità, come in Visual Studio. Le tastiere Mac non hanno il tasto Ins. Non l'ho ancora provato.

## Trova e sostituisci {#find-and-replace}

**Cerca > Cerca** (Ctrl+Maiusc+F) e **Cerca > Sostituisci** (Ctrl+H) cercano nella selezione, nel documento corrente, in tutti i documenti aperti, nel progetto o nella soluzione. Accettano testo normale, caratteri jolly ed espressioni regolari. **Trova tutto** elenca tutte le corrispondenze nel riquadro **Risultati della ricerca**. F3 va alla corrispondenza successiva.

## Rinomina {#rename}

Posiziona il cursore su un simbolo e scegli **Cerca > Rinomina**, oppure premi Ctrl+R, Ctrl+R. Il simbolo viene modificato ovunque nella soluzione, a differenza di trova e sostituisci, che confronta solo il testo.

Da OpenDevelop 6.0.2 digiti il nuovo nome in una casella sopra quello vecchio, nell'editor. Sotto la casella ci sono le opzioni **Rinomina overload** (mostrata per i membri, come i metodi), **Includi commenti** e **Includi stringhe**; all'inizio sono disattivate. Premi Invio per rinominare. Premi Esc o fai clic altrove per annullare. Se un nome non può essere usato, la casella diventa rossa, mostra il motivo e resta aperta. Le versioni precedenti chiedono il nuovo nome in una finestra di dialogo. Un nome di .NET o di un pacchetto, ad esempio `Console`, non può essere rinominato, e la barra di stato lo segnala.

## Formattazione {#formatting}

Il menu **Modifica > Formato** applica rientri, riformatta e commenta il codice, cambia maiuscole e minuscole, ordina le righe e converte tra tabulazioni e spazi. Anche il menu contestuale dell'editor ha comandi per commentare, applicare rientri e riformattare il codice.

**Riformatta** (Ctrl+K, Ctrl+D) funziona anche nei file di progetto e in altri file XML. Formatta la selezione, o l'intero file se non è selezionato nulla. Cambia solo gli spazi vuoti tra il markup. Un file che non è XML ben formato resta com'è, e il riquadro Errori ne spiega il motivo. Ho provato il caso dell'intero file dal menu contestuale in un file `.xml`, su macOS con Apple silicon, ma non una selezione, un file di progetto né la scorciatoia.

L'editor può farlo quando salvi. In **Strumenti > Opzioni > Editor di testo > Caratteristiche**, sotto **Salvataggio**, scegli **Formatta il documento con Salva e Salva tutto**. L'opzione accanto rimuove e ordina le direttive `using` al salvataggio. All'inizio sono entrambe disattivate. Ho provato la formattazione con **File > Salva** su un file C#; non ho provato l'opzione per `using`.

### EditorConfig {#editorconfig}

Se la cartella di un file, o una superiore, contiene un file `.editorconfig`, l'editor ne ricava queste impostazioni:

- lo stile di rientro, la dimensione del rientro e la larghezza delle tabulazioni;
- `insert_final_newline` e `trim_trailing_whitespace`, al salvataggio.

Un'impostazione nel file prevale sulla stessa impostazione in **Strumenti > Opzioni**. Dopo aver modificato un file `.editorconfig`, scegli **Modifica > Formato > EditorConfig: Ricarica**. **Modifica > Formato > EditorConfig: Mostra impostazioni effettive** mostra che cosa si applica al file aperto.

## File di grandi dimensioni {#large-files}

Un file con oltre 3.000.000 di caratteri si apre con l'avviso **File di grandi dimensioni**. Secondo l'avviso, la colorazione della sintassi, la ricerca, la modifica e il completamento con Ctrl+Spazio funzionano ancora, mentre la colorazione semantica, la diagnostica in tempo reale, OpenLens, i suggerimenti inline, la riduzione del codice e il completamento mentre digiti sono disattivati per quel file. Ho verificato solo che l'avviso compaia e che il file abbia la colorazione della sintassi.

## Soluzioni grandi {#large-solutions}

Dopo l'apertura di una soluzione con molti progetti, errori e conteggi dei riferimenti richiedono un po' di tempo per comparire, soprattutto su un computer lento. Il completamento non li attende: OpenDevelop sospende il conteggio mentre crea l'elenco. Gli sviluppatori l'hanno provato con la soluzione di OpenDevelop stesso su Ubuntu, su un computer con quattro processori: l'elenco di completamento è comparso dopo uno o due secondi mentre il conteggio proseguiva, e gli errori comparivano e scomparivano entro 20 secondi.

## Digitare in cinese, giapponese o coreano {#typing-chinese-japanese-or-korean}

Il testo che componi con un metodo di input su macOS o Linux è sottolineato finché non lo accetti. Un solo **Annulla** rimuove poi l'intero testo. Non l'ho provato.

## File non salvati {#unsaved-files}

Alla chiusura OpenDevelop chiede conferma per ogni file modificato, anche per uno che non appartiene a nessuna soluzione aperta. L'ho provato con due file di testo, tramite l'automazione dell'IDE su macOS: annullando l'IDE è rimasto aperto, e salvando sono stati scritti entrambi i file.

OpenDevelop copia inoltre il testo non salvato ogni pochi secondi. Dopo un arresto anomalo o un'interruzione di corrente, l'avvio successivo propone di ripristinarlo. A partire da OpenDevelop 6.0.2, **Ripristina** riapre anche la soluzione o la cartella e poi rimette il testo nei suoi file.

## Riduzione del codice {#folding}

Fai clic sull'indicatore a sinistra di un blocco per comprimerlo. Ctrl+M, Ctrl+M fa lo stesso per il blocco in corrispondenza del cursore, e Ctrl+M, Ctrl+L per tutti i blocchi. **Modifica > Riduzione del codice > Mostra solo le definizioni** comprime i corpi dei metodi.

## Modelli di codice {#code-templates}

Un modello di codice è una parola breve che sta per un pezzo di codice. Digita la parola e premi Tab per inserire il codice. Puoi modificare i modelli e aggiungerne di tuoi in **Strumenti > Opzioni > Codice > Modelli di codice**.

## Opzioni di visualizzazione {#display-options}

**Strumenti > Opzioni > Editor di testo** contiene le pagine dell'editor:

- **Generale**: numeri di riga, minimappa, ritorno a capo automatico, riduzione del codice e conteggi dei riferimenti sopra tipi e membri. La minimappa mostra l'intero file sul bordo destro, tra il testo e la barra di scorrimento verticale. È disattivata per impostazione predefinita.
- **Indicatori e righelli**: spazi, tabulazioni, riga corrente, righello di colonna, simboli evidenziati e suggerimenti inline.
- **Caratteristiche**: tabulazioni, rientro e rotellina del mouse.

Per tipi di carattere e colori, vedi [Tipi di carattere, colori e temi](appearance.md).

## Che cosa è stato provato {#what-was-tried}

In una versione di prova della 6.0.0 su macOS con Apple silicon, tramite l'automazione dell'IDE. Le verifiche sono in `tests/check-features.py`.

In un progetto console C#:

- i tre suggerimenti inline nell'immagine sopra, gli usi evidenziati di `area` e la riduzione delle due classi e di `Main`;
- la guida dei parametri dopo aver digitato una virgola (`double Square.Area(int scale, string label)`, con `string label` come parametro attivo) e dopo aver digitato `(` in una chiamata di un metodo con due overload, che li ha elencati entrambi;
- il simbolo `Square` in **Vai a**;
- **Vai all'implementazione** da `IShape.Area` a `Square.Area`, **Vai alla definizione del tipo** da una variabile alla sua classe e **Trova chiamanti** (un punto trovato);
- **Trova funzioni chiamate** su `Main`: due punti trovati, `Calc.Add` e il costruttore di `Calc`; `Console.WriteLine` non era elencato;
- all'inizio la minimappa era disattivata ed è comparsa dopo che l'ho attivata.

In un progetto console Visual Basic: il completamento dopo `name.` ha elencato 122 voci, tra cui `Chars`; la descrizione al passaggio del mouse su `name` diceva `(local variable) name As String`; la lampadina ha offerto 7 azioni su una riga, come **Estrai metodo**; e l'errore di compilazione `'Len' is not a member of 'String'` era segnalato anche nell'editor. In Visual Basic non sono comparsi suggerimenti inline né usi evidenziati.

Con il server di linguaggio HTML (`vscode-langservers-extracted`, vedi [IntelliSense per HTML](html-intellisense.md)): sono stati trovati i collegamenti `other.html` e `x.png`, la riduzione del codice ha funzionato, sono stati evidenziati entrambi i tag di un elemento, la descrizione al passaggio del mouse su `div` descriveva l'elemento, **Formatta documento** ha applicato i rientri con tabulazioni e l'elenco di completamento si è aperto dopo aver digitato `<`. Il server non offriva correzioni rapide: l'IDE ha risposto che non gestisce le code action.

Non provati: Ctrl+Maiusc+Spazio, la disattivazione dei suggerimenti inline e delle evidenziazioni, altri server di linguaggio, Windows e Linux. L'automazione non ha modo di premere quella scorciatoia né di cambiare quelle opzioni, e non ho navigato a mano nelle finestre. La lampadina non ha un riquadro.
