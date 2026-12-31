# Compilazione

## Comandi di compilazione {#build-commands}

| Per fare questo | Comando | Scorciatoia |
|---|---|---|
| Compilare ciò che è cambiato | **Compila > Compila soluzione** | Ctrl+Maiusc+B (Cmd+Maiusc+B su macOS) |
| Compilare di nuovo tutto | **Compila > Ricompila soluzione** | Alt+F8 (Option+F8 su macOS) |
| Eliminare l'output della compilazione | **Compila > Pulisci soluzione** | |
| Arrestare una compilazione in corso | **Compila > Annulla compilazione** | |

**Annulla compilazione** termina `dotnet build` e tutto ciò che ha avviato. Non ho provato il comando per questa pagina.

Quando è selezionato un progetto, il menu **Compila** ha anche comandi per quel solo progetto: Ctrl+B (Cmd+B su macOS) lo compila e Alt+F9 (Option+F9 su macOS) lo ricompila.

La compilazione usa MSBuild del .NET SDK selezionato in **Strumenti > Opzioni > Generale > .NET SDK**. Se un progetto ha come destinazione una versione di .NET che questo SDK non supporta, selezionane un altro. Su Windows puoi compilare invece con l'MSBuild di Visual Studio, vedi [Build Tools su Windows](installation.md#build-tools).

## Configurazioni {#configurations}

Di norma una soluzione ha una configurazione Debug, la più adatta per trovare gli errori, e una configurazione Release, ottimizzata. Scegline una in **Compila > Imposta configurazione**, e la piattaforma in **Compila > Imposta piattaforma**. Per aggiungerle o modificarle, scegli **Compila > Modifica configurazioni/piattaforme**.

## Errori e output {#errors-and-output}

Il riquadro **Elenco errori** elenca errori, avvisi e messaggi. Fai doppio clic su una voce per andare al codice. Il riquadro **Output** contiene il testo completo della compilazione; scegli la categoria **Build** se mostra altro. Se un riquadro non è visibile, aprilo con **Visualizza > Elenco errori** o **Visualizza > Output**.

![Il riquadro Elenco errori mostra un errore in Program.cs](../../manual/images/error-list.png)

## Pacchetti {#packages}

**Progetto > Gestisci pacchetti** trova, installa, aggiorna e rimuove i pacchetti NuGet. Mostra anche quali pacchetti sono deprecati o hanno vulnerabilità note. **Progetto > Ripristina pacchetti** scarica i pacchetti a cui il progetto fa già riferimento; lo fa anche una compilazione quando serve.

La provenienza dei pacchetti si imposta in **Strumenti > Opzioni > Gestione pacchetti > Origini pacchetti**. Per i passaggi vedi [Pacchetti NuGet](packages.md).

## Opzioni di compilazione {#build-options}

**Strumenti > Opzioni > Generale > Progetti e soluzioni** imposta

- quanti progetti vengono compilati contemporaneamente;
- quanti dettagli scrive la compilazione nel riquadro **Output**;
- che cosa viene compilato prima dell'avvio di un programma;
- se una compilazione si arresta dopo il primo progetto che non riesce.

Una soluzione può contenere progetti che OpenDevelop non è riuscito a caricare. La fine dell'output di compilazione li nomina, perché non sono stati compilati.

### Opzioni di un progetto {#project-options}

Le opzioni di un singolo progetto sono in **Progetto > Opzioni progetto**. Due delle sue pagine:

- **Compilazione**, per C# e F#: le opzioni del compilatore, come i simboli condizionali e l'ottimizzazione. Per F#, anche le chiamate in coda, la versione del linguaggio, i tipi riferimento nullable e altri flag.
- **Informazioni sull'assembly**, per C#: il titolo, l'azienda, il copyright, le versioni e gli altri dettagli del file del programma. Se il progetto conserva questi valori nel codice sorgente, la pagina lo dice e non modifica nulla.

Tutte le pagine mostrano i valori che la compilazione usa davvero, compresi quelli di `Directory.Build.props`. Il salvataggio scrive solo ciò che hai modificato. Non ho ancora provato queste pagine.

## Se una compilazione non si avvia {#if-a-build-does-not-start}

Una soluzione in Modalità con restrizioni non può essere compilata. Scegli **Strumenti > Attendibilità area di lavoro** se vuoi considerare attendibile la sua cartella.
