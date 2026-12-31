# Scorciatoie da tastiera

Dalla 6.0.1, si sceglie uno schema di tasti in **Strumenti > Opzioni > Generale > Tastiera**, in **Schema**:

- **Visual Studio** è lo schema predefinito, anche dopo un aggiornamento. I suoi tasti sono nelle prime tabelle, a partire da [File](#files).
- **[SharpDevelop](#sharpdevelop)** ha i tasti della 6.0.0. Sceglierlo per riaverli.
- **[Rider](#rider)** ha i tasti di quel programma.

Le scelte rapide modificate personalmente restano. È possibile modificare qualsiasi scelta rapida nella stessa pagina e salvare i propri tasti come schema personale.

Una virgola indica un tasto dopo l'altro, un punto e virgola separa due tasti che fanno la stessa cosa e `/` separa i comandi di una riga. Un trattino indica che non c'è alcun tasto. Le tastiere e gli ambienti desktop possono intercettare alcuni tasti: vedere [macOS](#macos), [Linux](#linux) e [Windows](#windows).

## File {#files}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Creare un file | **File > Nuovo > File** | Ctrl+N | Cmd+N |
| Creare una soluzione | **File > Nuovo > Soluzione** | Ctrl+Maiusc+N | Cmd+Maiusc+N |
| Aggiungere un nuovo elemento a un progetto | **Aggiungi > Nuovo elemento** | Ctrl+Maiusc+A | Cmd+Maiusc+A |
| Aggiungere a un progetto un file esistente | **Aggiungi > Elemento esistente** | Alt+Maiusc+A | Cmd+Option+A |
| Aprire un file | **File > Apri > File** | Ctrl+O | Cmd+O |
| Aprire un progetto o una soluzione | **File > Apri > Progetto/soluzione** | Ctrl+Maiusc+O | Cmd+Maiusc+O |
| Salvare | **File > Salva** | Ctrl+S | Cmd+S |
| Salvare tutto | **File > Salva tutto** | Ctrl+Maiusc+S | Cmd+Maiusc+S |
| Chiudere il file | **File > Chiudi > File** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| Chiudere la soluzione | **File > Chiudi > Soluzione** | Ctrl+Maiusc+F4 | Cmd+Maiusc+F4 |
| Ricaricare il file dal disco | **File > Ricarica file** | – | – |
| Stampare | **File > Stampa** | Ctrl+P | Cmd+P |

## Modifica {#editing}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Annullare, ripristinare | **Modifica > Annulla**, **Modifica > Ripristina** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Tagliare, copiare, incollare | **Modifica > Taglia**, **Copia**, **Incolla** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Incollare dalla cronologia degli Appunti | **Modifica > Inserisci > Incolla dalla cronologia degli Appunti** | Ctrl+Maiusc+V | Cmd+Maiusc+V |
| Inserire un nuovo GUID | **Modifica > Inserisci > Inserisci nuovo GUID** | Ctrl+Maiusc+G | Cmd+Maiusc+G |
| Selezionare tutto | **Modifica > Seleziona tutto** | Ctrl+A | Cmd+A |
| Eliminare la riga | **Elimina la riga** | Ctrl+Maiusc+L | Cmd+Maiusc+L |
| Racchiudere la selezione con codice | **Modifica > Formato > Racchiudi con** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| Commentare la selezione | **Modifica > Formato > Commenta area** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Applicare il rientro | **Modifica > Formato > Applica rientro** | Ctrl+I | Cmd+I |
| Riformattare | **Modifica > Formato > Riformatta** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| Rimuovere e ordinare le direttive using | **Rimuovi e ordina le direttive using** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Mostrare le correzioni rapide | La lampadina | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Comprimere o espandere il blocco in corrispondenza del cursore | **Modifica > Riduzione del codice > Comprimi/espandi blocco** | Ctrl+M, Ctrl+M | Cmd+Maiusc+M |
| Comprimere o espandere tutti i blocchi | **Modifica > Riduzione del codice > Comprimi/espandi tutti i blocchi** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| Comprimere i corpi dei metodi | **Modifica > Riduzione del codice > Mostra solo le definizioni** | Ctrl+M, Ctrl+O | Cmd+Maiusc+P |

## Ricerca e spostamento {#search-and-navigation}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Trovare | **Cerca > Trova** | Ctrl+Maiusc+F | Cmd+Maiusc+F |
| Trovare la corrispondenza successiva | **Cerca > Trova successivo** | F3 | F3 |
| Sostituire | **Cerca > Sostituisci** | Ctrl+H; Ctrl+Maiusc+H | Cmd+Maiusc+H |
| Andare a una riga, un tipo o un file | **Cerca > Vai a** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Andare alla definizione | **Cerca > Vai alla definizione** | F12 | F12 |
| Andare alla definizione del tipo | **Vai alla definizione del tipo** | – | – |
| Trovare tutti gli usi | **Cerca > Trova riferimenti** | Maiusc+F12 | Maiusc+F12 |
| Trovare i chiamanti | **Trova chiamanti** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Andare all'implementazione | **Cerca > Vai all'implementazione** | Ctrl+F12 | Cmd+F12 |
| Trovare i simboli derivati | **Cerca > Trova simboli derivati** | F6 | F6 |
| Trovare i simboli di base | **Cerca > Trova simboli di base** | Alt+Home | Option+Home |
| Andare alla parentesi graffa corrispondente | **Cerca > Vai alla parentesi graffa corrispondente** | Ctrl+] | Cmd+] |
| Andare indietro, andare avanti | **Vai al precedente**, **Vai al successivo** | Ctrl+- / Ctrl+Maiusc+- | Cmd+- / Cmd+Maiusc+- |
| Rinominare un simbolo | **Cerca > Rinomina** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Impostare o rimuovere un segnalibro | **Cerca > Attiva/disattiva segnalibro** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Andare al segnalibro successivo o precedente | **Cerca > Segnalibro successivo**, **Segnalibro precedente** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Rimuovere tutti i segnalibri | **Cerca > Elimina tutti i segnalibri** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Compilazione e debug {#building-and-debugging}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilare la soluzione | **Compila > Compila soluzione** | Ctrl+Maiusc+B | Cmd+Maiusc+B |
| Ricompilare la soluzione | **Compila > Ricompila soluzione** | Alt+F8 | Option+F8 |
| Compilare o ricompilare il progetto selezionato | I comandi per il progetto nel menu **Compila** | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Arrestare una compilazione in corso | **Compila > Annulla compilazione** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Eseguire, o continuare dopo un'interruzione | **Debug > Esegui**, **Continua il debug** | F5 / F5 | F5 / F5 |
| Eseguire senza il debugger | **Debug > Esegui senza debugger** | Ctrl+F5 | Option+F5 |
| Eseguire l'ultima compilazione | **Debug > Esegui l'ultima compilazione** | Ctrl+Maiusc+F5 | Cmd+Maiusc+F5 |
| Arrestare il programma | **Debug > Arresta processo** | Maiusc+F5 | Maiusc+F5 |
| Sospendere il programma | **Debug > Interrompi** | Ctrl+Alt+Break | Cmd+Option+Break |
| Collegarsi a un programma in esecuzione | **Debug > Collega al processo** | Ctrl+Alt+P | Cmd+Option+P |
| Applicare le modifiche al codice al programma in esecuzione | **Applica modifiche Hot Reload** | Alt+F10 | Option+F10 |
| Eseguire passo passo: istruzione/routine, istruzione, uscita | **Debug > Esegui istruzione/routine**, **Esegui istruzione**, **Esci da istruzione/routine** | F10 / F11 / Maiusc+F11 | F10 / F11 / Maiusc+F11 |
| Entrare in una sola chiamata della riga | **Esegui istruzione specifica** | Maiusc+Alt+F11 | Maiusc+Option+F11 |
| Impostare o rimuovere un punto di interruzione | **Debug > Attiva/disattiva punto di interruzione** | F9 | F9 |
| Eseguire fino alla riga del cursore durante il debug (dalla 6.0.1) | **Esegui fino al cursore** | Ctrl+F10 | Cmd+F10 |
| Eseguire fino alla riga del cursore ignorando i punti di interruzione | **Forza esecuzione fino al cursore** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Eseguire come successiva l'istruzione di un'altra riga | **Imposta istruzione corrente** | Ctrl+Maiusc+F10 | Cmd+Maiusc+F10 |
| Tornare alla riga che verrà eseguita successivamente | **Mostra istruzione successiva** | Alt+Num * | Option+Num * |
| Esaminare un valore mentre il programma è fermo | **Controllo immediato** | Maiusc+F9 | Maiusc+F9 |
| Inviare codice a [C# o F# Interactive](interactive.md) | **Modifica > Invia a C# Interactive**, **Invia a F# Interactive** | Alt+Enter | Option+Enter |
| Controllare un'espressione | **Debug > Aggiungi espressione di controllo** | Ctrl+F7 | Cmd+F7 |

Dalla versione 6.0.1, Maiusc+F10 o il tasto menu apre il menu contestuale nel riquadro **Progetti** e nei riquadri del debugger. Nell'editor, il menu si apre nella posizione del cursore.

## Finestre e riquadri {#windows-and-pads}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrare il riquadro Proprietà | **Visualizza > Proprietà** | F4 | F4 |
| Mostrare il riquadro Progetti | **Visualizza > Progetti** | Ctrl+Alt+L | Cmd+Option+L |
| Mostrare il riquadro Strumenti | **Visualizza > Strumenti** | Ctrl+Alt+X | Cmd+Option+X |
| Mostrare il riquadro Output | **Visualizza > Output** | Ctrl+Alt+O | Cmd+Option+O |
| Mostrare il riquadro Struttura | **Visualizza > Struttura** | Ctrl+Alt+T | Cmd+Option+T |
| Mostrare l'Elenco errori | **Visualizza > Elenco errori** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| Mostrare l'Elenco attività | **Visualizza > Elenco attività** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Mostrare il riquadro Risultati della ricerca | **Visualizza > Strumenti > Risultati della ricerca** | – | – |
| Mostrare il riquadro Segnalibri | **Visualizza > Strumenti > Segnalibri** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Mostrare il riquadro Unit test | **Visualizza > Strumenti > Unit test** | – | – |
| Mostrare il riquadro Modifiche Git | **Visualizza > Modifiche Git** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Aprire Git Workbench | **Git Workbench** | – | – |
| Mostrare i riquadri del debugger: Punti di interruzione, Stack di chiamate, Thread | **Visualizza > Debug** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| Mostrare i riquadri del debugger: Moduli caricati, Registri, Disassembly | **Visualizza > Debug** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| Mostrare i riquadri del debugger: Processi, Console | **Visualizza > Debug** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| Mostrare il terminale | **Visualizza > Terminale** | `` Ctrl+` `` | `` Control+` `` |
| Avviare un altro terminale | **Visualizza > Nuovo terminale** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Andare alla scheda successiva o precedente | **Finestra > Finestra successiva**, **Finestra precedente** | Ctrl+Tab; Ctrl+F6 / Ctrl+Maiusc+Tab; Ctrl+Maiusc+F6 | Control+Tab; Cmd+F6 / Control+Maiusc+Tab; Cmd+Maiusc+F6 |
| Mantenere aperta una scheda di anteprima | **Finestra > Mantieni scheda aperta** | Ctrl+Alt+Home | Cmd+Option+Home |
| Schermo intero | **Schermo intero** | Alt+Maiusc+Enter | Option+Maiusc+Enter |
| Mostrare il codice di una finestra di progettazione Windows Forms | **Visualizza codice** | F7 | F7 |
| Aprire le opzioni | **Strumenti > Opzioni** | – | – |
| Aiuto contestuale | **Aiuto > Aiuto contestuale** | F1 | F1 |
| Argomenti della guida | **Aiuto > Argomenti d'aiuto** | Alt+F1 | Option+F1 |

## Schema SharpDevelop {#sharpdevelop}

Questi sono i tasti della 6.0.0.

### File {#sd-files}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Creare un file | **File > Nuovo > File** | Ctrl+N | Cmd+N |
| Creare una soluzione | **File > Nuovo > Soluzione** | Ctrl+Maiusc+N | Cmd+Maiusc+N |
| Aprire un file | **File > Apri > File** | Ctrl+O | Cmd+O |
| Aprire un progetto o una soluzione | **File > Apri > Progetto/soluzione** | Ctrl+Maiusc+O | Cmd+Maiusc+O |
| Salvare | **File > Salva** | Ctrl+S | Cmd+S |
| Salvare tutto | **File > Salva tutto** | Ctrl+Maiusc+S | Cmd+Maiusc+S |
| Chiudere il file | **File > Chiudi > File** | Ctrl+F4 | Cmd+F4 |
| Chiudere la soluzione | **File > Chiudi > Soluzione** | Ctrl+Maiusc+F4 | Cmd+Maiusc+F4 |
| Ricaricare il file dal disco | **File > Ricarica file** | Ctrl+Maiusc+U | Cmd+Maiusc+U |
| Stampare | **File > Stampa** | Ctrl+P | Cmd+P |

### Modifica del testo {#sd-editing}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Annullare, ripristinare | **Modifica > Annulla**, **Modifica > Ripristina** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Tagliare, copiare, incollare | **Modifica > Taglia**, **Copia**, **Incolla** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Incollare dalla cronologia degli Appunti | **Modifica > Inserisci > Incolla dalla cronologia degli Appunti** | Ctrl+Maiusc+V | Cmd+Maiusc+V |
| Inserire un nuovo GUID | **Modifica > Inserisci > Inserisci nuovo GUID** | Ctrl+Maiusc+G | Cmd+Maiusc+G |
| Selezionare tutto | **Modifica > Seleziona tutto** | Ctrl+A | Cmd+A |
| Eliminare la riga | **Elimina la riga** | Ctrl+D | Cmd+D |
| Racchiudere la selezione con codice | **Modifica > Formato > Racchiudi con** | Ctrl+J | Cmd+J |
| Commentare la selezione | **Modifica > Formato > Commenta area** | Ctrl+/ | Cmd+/ |
| Applicare il rientro | **Modifica > Formato > Applica rientro** | Ctrl+I | Cmd+I |
| Riformattare | **Modifica > Formato > Riformatta** | Ctrl+Maiusc+I | Cmd+Maiusc+I |
| Mostrare le correzioni rapide | La lampadina | Ctrl+T | Cmd+T |
| Comprimere o espandere il blocco in corrispondenza del cursore | **Modifica > Riduzione del codice > Comprimi/espandi blocco** | Ctrl+Maiusc+M | Cmd+Maiusc+M |
| Comprimere o espandere tutti i blocchi | **Modifica > Riduzione del codice > Comprimi/espandi tutti i blocchi** | Ctrl+Maiusc+L | Cmd+Maiusc+L |
| Comprimere i corpi dei metodi | **Modifica > Riduzione del codice > Mostra solo le definizioni** | Ctrl+Maiusc+P | Cmd+Maiusc+P |

### Ricerca e navigazione {#sd-search-and-navigation}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Trovare | **Cerca > Trova** | Ctrl+Maiusc+F | Cmd+Maiusc+F |
| Trovare la corrispondenza successiva | **Cerca > Trova successivo** | F3 | F3 |
| Sostituire | **Cerca > Sostituisci** | Ctrl+H | Control+H |
| Andare a una riga, un tipo o un file | **Cerca > Vai a** | Ctrl+G | Cmd+G |
| Andare alla definizione | **Cerca > Vai alla definizione** | Ctrl+Enter | Cmd+Enter |
| Trovare tutti gli usi | **Cerca > Trova riferimenti** | F12 | F12 |
| Andare all'implementazione | **Cerca > Vai all'implementazione** | Ctrl+F12 | Cmd+F12 |
| Trovare i simboli derivati | **Cerca > Trova simboli derivati** | F6 | F6 |
| Trovare i simboli di base | **Cerca > Trova simboli di base** | Maiusc+F6; Ctrl+F6 | Maiusc+F6; Cmd+F6 |
| Andare alla parentesi graffa corrispondente | **Cerca > Vai alla parentesi graffa corrispondente** | Ctrl+B | Cmd+B |
| Rinominare un simbolo | **Cerca > Rinomina** | Ctrl+R | Cmd+R |
| Impostare o rimuovere un segnalibro | **Cerca > Attiva/disattiva segnalibro** | Ctrl+M | Control+M |
| Andare al segnalibro successivo o precedente | **Cerca > Segnalibro successivo**, **Segnalibro precedente** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Compilazione e debug {#sd-building-and-debugging}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilare la soluzione | **Compila > Compila soluzione** | F8 | F8 |
| Ricompilare la soluzione | **Compila > Ricompila soluzione** | Alt+F8 | Option+F8 |
| Compilare o ricompilare il progetto selezionato | I comandi per il progetto nel menu **Compila** | F9 / Alt+F9 | F9 / Option+F9 |
| Arrestare una compilazione in corso | **Compila > Annulla compilazione** | Pause | Pause |
| Eseguire, o continuare dopo un'interruzione | **Debug > Esegui**, **Continua il debug** | F5 / F5 | F5 / F5 |
| Eseguire senza il debugger | **Debug > Esegui senza debugger** | Ctrl+F5 | Control+F5 |
| Eseguire l'ultima compilazione | **Debug > Esegui l'ultima compilazione** | Ctrl+Maiusc+F5 | Cmd+Maiusc+F5 |
| Arrestare il programma | **Debug > Arresta processo** | Maiusc+F5 | Maiusc+F5 |
| Eseguire passo passo: istruzione/routine, istruzione, uscita | **Debug > Esegui istruzione/routine**, **Esegui istruzione**, **Esci da istruzione/routine** | F10 / F11 / Maiusc+F11 | F10 / F11 / Maiusc+F11 |
| Entrare in una sola chiamata della riga | **Esegui istruzione specifica** | Maiusc+Alt+F11 | Maiusc+Option+F11 |
| Impostare o rimuovere un punto di interruzione | **Debug > Attiva/disattiva punto di interruzione** | F7 | F7 |
| Eseguire fino alla riga del cursore durante il debug (dalla 6.0.1) | **Esegui fino al cursore** | Ctrl+F10 | Cmd+F10 |
| Eseguire fino alla riga del cursore ignorando i punti di interruzione | **Forza esecuzione fino al cursore** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Esaminare un valore mentre il programma è fermo | **Controllo immediato** | Maiusc+F9 | Maiusc+F9 |
| Inviare codice a [C# o F# Interactive](interactive.md) | **Modifica > Invia a C# Interactive**, **Invia a F# Interactive** | Alt+Enter | Option+Enter |
| Controllare un'espressione | **Debug > Aggiungi espressione di controllo** | Ctrl+F7 | Cmd+F7 |

### Finestre e riquadri {#sd-windows-and-pads}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrare il riquadro Proprietà | **Visualizza > Proprietà** | F4 | F4 |
| Mostrare il terminale | **Visualizza > Terminale** | `` Ctrl+` `` | `` Control+` `` |
| Avviare un altro terminale | **Visualizza > Nuovo terminale** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Andare alla scheda successiva o precedente | **Finestra > Finestra successiva**, **Finestra precedente** | Ctrl+Tab / Ctrl+Maiusc+Tab | Control+Tab / Control+Maiusc+Tab |
| Mantenere aperta una scheda di anteprima | **Finestra > Mantieni scheda aperta** | Ctrl+Alt+Home | Cmd+Option+Home |
| Aiuto contestuale | **Aiuto > Aiuto contestuale** | F1 | F1 |
| Argomenti della guida | **Aiuto > Argomenti d'aiuto** | Alt+F1 | Option+F1 |

## Schema Rider {#rider}

Sono elencati solo i comandi che hanno un tasto in questo schema.

### File {#rider-files}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Creare un file | **File > Nuovo > File** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Aprire un file | **File > Apri > File** | Ctrl+O | Cmd+O |
| Aprire un progetto o una soluzione | **File > Apri > Progetto/soluzione** | Ctrl+Maiusc+O | Cmd+Maiusc+O |
| Salvare | **File > Salva** | Ctrl+S | Cmd+S |
| Salvare tutto | **File > Salva tutto** | Ctrl+Maiusc+S | Cmd+Maiusc+S |
| Chiudere il file | **File > Chiudi > File** | Ctrl+F4 | Cmd+F4 |
| Chiudere la soluzione | **File > Chiudi > Soluzione** | Ctrl+Maiusc+F4 | Cmd+Maiusc+F4 |
| Stampare | **File > Stampa** | Ctrl+P | Cmd+P |

### Modifica del testo {#rider-editing}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Annullare, ripristinare | **Modifica > Annulla**, **Modifica > Ripristina** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Tagliare, copiare, incollare | **Modifica > Taglia**, **Copia**, **Incolla** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Incollare dalla cronologia degli Appunti | **Modifica > Inserisci > Incolla dalla cronologia degli Appunti** | Ctrl+Maiusc+V | Cmd+Maiusc+V |
| Inserire un nuovo GUID | **Modifica > Inserisci > Inserisci nuovo GUID** | Ctrl+Maiusc+G | Cmd+Maiusc+G |
| Selezionare tutto | **Modifica > Seleziona tutto** | Ctrl+A | Cmd+A |
| Racchiudere la selezione con codice | **Modifica > Formato > Racchiudi con** | Ctrl+Alt+T | Cmd+Option+T |
| Commentare la selezione | **Modifica > Formato > Commenta area** | Ctrl+/ | Cmd+/ |
| Applicare il rientro | **Modifica > Formato > Applica rientro** | Ctrl+Alt+I | Cmd+Option+I |
| Riformattare | **Modifica > Formato > Riformatta** | Ctrl+Alt+L | Cmd+Option+L |
| Mostrare le correzioni rapide | La lampadina | Alt+Enter | Option+Enter |
| Comprimere o espandere il blocco in corrispondenza del cursore | **Modifica > Riduzione del codice > Comprimi/espandi blocco** | Ctrl+. | Cmd+. |
| Comprimere o espandere tutti i blocchi | **Modifica > Riduzione del codice > Comprimi/espandi tutti i blocchi** | Ctrl+Maiusc+Num - | Cmd+Maiusc+Num - |
| Comprimere i corpi dei metodi | **Modifica > Riduzione del codice > Mostra solo le definizioni** | Ctrl+Maiusc+P | Cmd+Maiusc+P |

### Ricerca e navigazione {#rider-search-and-navigation}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Trovare | **Cerca > Trova** | Ctrl+Maiusc+F | Cmd+Maiusc+F |
| Trovare la corrispondenza successiva | **Cerca > Trova successivo** | F3 | F3 |
| Sostituire | **Cerca > Sostituisci** | Ctrl+R; Ctrl+Maiusc+R | Cmd+R; Cmd+Maiusc+R |
| Andare a una riga, un tipo o un file | **Cerca > Vai a** | Ctrl+G; Ctrl+N; Ctrl+Maiusc+N | Cmd+G; Cmd+N; Cmd+Maiusc+N |
| Andare alla definizione | **Cerca > Vai alla definizione** | Ctrl+B | Cmd+B |
| Andare alla definizione del tipo | **Vai alla definizione del tipo** | Ctrl+Maiusc+B | Cmd+Maiusc+B |
| Trovare tutti gli usi | **Cerca > Trova riferimenti** | Alt+F7 | Option+F7 |
| Andare all'implementazione | **Cerca > Vai all'implementazione** | Ctrl+Alt+B | Cmd+Option+B |
| Trovare i simboli derivati | **Cerca > Trova simboli derivati** | F6 | F6 |
| Trovare i simboli di base | **Cerca > Trova simboli di base** | Ctrl+U | Cmd+U |
| Andare alla parentesi graffa corrispondente | **Cerca > Vai alla parentesi graffa corrispondente** | Ctrl+Maiusc+M | Cmd+Maiusc+M |
| Andare indietro, andare avanti | **Vai al precedente**, **Vai al successivo** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Rinominare un simbolo | **Cerca > Rinomina** | Maiusc+F6 | Maiusc+F6 |
| Impostare o rimuovere un segnalibro | **Cerca > Attiva/disattiva segnalibro** | F11 | F11 |

### Compilazione e debug {#rider-building-and-debugging}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilare la soluzione | **Compila > Compila soluzione** | Ctrl+F9 | Cmd+F9 |
| Arrestare una compilazione in corso | **Compila > Annulla compilazione** | Pause | Pause |
| Eseguire, o continuare dopo un'interruzione | **Debug > Esegui**, **Continua il debug** | Maiusc+F9 / F9 | Maiusc+F9 / F9 |
| Eseguire senza il debugger | **Debug > Esegui senza debugger** | Maiusc+F10 | Maiusc+F10 |
| Eseguire l'ultima compilazione | **Debug > Esegui l'ultima compilazione** | Ctrl+Maiusc+F5 | Cmd+Maiusc+F5 |
| Arrestare il programma | **Debug > Arresta processo** | Ctrl+F2 | Cmd+F2 |
| Collegarsi a un programma in esecuzione | **Debug > Collega al processo** | Ctrl+Alt+F5 | – |
| Eseguire passo passo: istruzione/routine, istruzione, uscita | **Debug > Esegui istruzione/routine**, **Esegui istruzione**, **Esci da istruzione/routine** | F8 / F7 / Maiusc+F8 | F8 / F7 / Maiusc+F8 |
| Entrare in una sola chiamata della riga | **Esegui istruzione specifica** | Maiusc+F7 | Maiusc+F7 |
| Impostare o rimuovere un punto di interruzione | **Debug > Attiva/disattiva punto di interruzione** | Ctrl+F8 | Cmd+F8 |
| Eseguire fino alla riga del cursore durante il debug (dalla 6.0.1) | **Esegui fino al cursore** | Alt+F9 | Option+F9 |
| Eseguire fino alla riga del cursore ignorando i punti di interruzione | **Forza esecuzione fino al cursore** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Esaminare un valore mentre il programma è fermo | **Controllo immediato** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Inviare codice a [C# o F# Interactive](interactive.md) | **Modifica > Invia a C# Interactive**, **Invia a F# Interactive** | Ctrl+\\ | Cmd+\\ |
| Controllare un'espressione | **Debug > Aggiungi espressione di controllo** | Ctrl+F7 | Cmd+F7 |

### Finestre e riquadri {#rider-windows-and-pads}

| Per fare questo | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrare il riquadro Proprietà | **Visualizza > Proprietà** | F4 | F4 |
| Mostrare il riquadro Progetti | **Visualizza > Progetti** | Alt+1 | Cmd+1 |
| Mostrare il riquadro Output | **Visualizza > Output** | Alt+4 | Cmd+4 |
| Mostrare il riquadro Struttura | **Visualizza > Struttura** | Alt+7 | Cmd+7 |
| Mostrare l'Elenco errori | **Visualizza > Elenco errori** | Alt+6 | Cmd+6 |
| Mostrare il riquadro Risultati della ricerca | **Visualizza > Strumenti > Risultati della ricerca** | Alt+3 | Cmd+3 |
| Mostrare il riquadro Segnalibri | **Visualizza > Strumenti > Segnalibri** | Maiusc+F11 | Maiusc+F11 |
| Mostrare il riquadro Unit test | **Visualizza > Strumenti > Unit test** | Alt+Maiusc+8 | Cmd+Maiusc+8 |
| Mostrare il riquadro Modifiche Git | **Visualizza > Modifiche Git** | Alt+0 | Cmd+0 |
| Aprire Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| Mostrare i riquadri del debugger: Punti di interruzione, Stack di chiamate, Thread | **Visualizza > Debug** | Ctrl+Maiusc+F8 / – / – | Cmd+Maiusc+F8 / – / – |
| Mostrare il terminale | **Visualizza > Terminale** | Alt+F12 | Option+F12 |
| Avviare un altro terminale | **Visualizza > Nuovo terminale** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Andare alla scheda successiva o precedente | **Finestra > Finestra successiva**, **Finestra precedente** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Maiusc+Tab | Option+Right; Control+Tab / Option+Left; Control+Maiusc+Tab |
| Mantenere aperta una scheda di anteprima | **Finestra > Mantieni scheda aperta** | Ctrl+Alt+Home | Cmd+Option+Home |
| Aprire le opzioni | **Strumenti > Opzioni** | Ctrl+Alt+S | Cmd+Option+S |
| Aiuto contestuale | **Aiuto > Aiuto contestuale** | F1 | F1 |
| Argomenti della guida | **Aiuto > Argomenti d'aiuto** | Alt+F1 | Option+F1 |

## macOS {#macos}

Nelle tabelle, la colonna macOS indica i tasti con i nomi usati su un Mac. Il tasto Control funziona dove funziona Command, perciò un tasto la cui combinazione con Command è riservata a macOS è scritto con Control.

- I tasti F controllano il Mac finché non tieni premuto Fn o non attivi **Usa i tasti F1, F2, ecc. come tasti funzione standard** nelle impostazioni della tastiera di macOS.
- macOS mostra la scrivania con F11. Cambia quel tasto nelle impostazioni della tastiera o assegna un altro tasto al comando.
- La tastiera di un Mac non ha i tasti Pausa e Interr.

## Linux {#linux}

Linux ha gli stessi tasti di Windows. L’ambiente desktop può intercettare un tasto prima che OpenDevelop lo riceva. Per esempio, su Ubuntu Ctrl+Alt+T apre un terminale, Ctrl+Alt+L può bloccare lo schermo, Ctrl+Alt+F10 non arriva, Ctrl+Alt+Left e Ctrl+Alt+Right possono cambiare area di lavoro, e Alt+F7, Alt+F8 e Alt+F10 spostano, ridimensionano e ingrandiscono le finestre. Assegna un altro tasto al comando in **Strumenti > Opzioni > Generale > Tastiera**, oppure cambia il tasto del desktop.

## Windows {#windows}

AltGr con una lettera digita sempre il relativo carattere. Per una scorciatoia con Ctrl+Alt usa il tasto Alt di sinistra.
