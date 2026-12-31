# Estendibilità

Documentazione ed esempi per `OpenDevelop.Extensibility`, l'API per scrivere componenti aggiuntivi per [OpenDevelop](https://github.com/lextudio/OpenDevelop).

L'API è interamente asincrona e per impostazione predefinita un'estensione viene eseguita in un processo proprio, quindi non può far arrestare né bloccare l'IDE. Il suo design segue il modello VisualStudio.Extensibility di Microsoft, ma è un'API separata: [Se arrivi da Visual Studio](from-visual-studio.md) spiega le differenze.

L'API è disponibile a partire da OpenDevelop 6.0.0. Quella versione depreca inoltre l'API dell'albero dei componenti aggiuntivi ereditata da SharpDevelop (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` e altri). Se hai un componente aggiuntivo di questo tipo, leggi [Migrare dall'API dell'albero dei componenti aggiuntivi](from-addin-tree.md).

## Guide {#guides}

### Esercitazione {#tutorial}

- [Per iniziare](getting-started.md): crea, esegui e fai il debug della tua prima estensione.

### Guide pratiche {#how-to-guides}

- [Comandi](commands.md): menu, barre degli strumenti, scorciatoie e contesto.
- [La soluzione e i suoi progetti](projects.md): leggere e modificare la soluzione, compilare ed eseguire.
- [Editor e documenti](editor.md): leggere e modificare il testo.
- [Finestre degli strumenti e finestre di dialogo](tool-windows.md): mostrare una tua interfaccia utente.
- [Impostazioni](settings.md): opzioni che OpenDevelop memorizza e mostra per te.
- [Creazione dei pacchetti e pubblicazione](publishing.md): rilasciare un pacchetto `.odaddin`.
- [Migrare dall'API dell'albero dei componenti aggiuntivi](from-addin-tree.md): adattare un componente aggiuntivo esistente di SharpDevelop o OpenDevelop.
- [Se arrivi da Visual Studio](from-visual-studio.md): nomi e differenze.

### Spiegazioni {#explanation}

- [Come funzionano le estensioni](concepts.md): contributi, processi, istantanee e vincoli.

### Riferimento {#reference}

Il [riferimento API](../../extensibility/reference/README.md) elenca tutti i tipi pubblici. Copre anche aree che non hanno ancora una guida, come server di linguaggio, visualizzatori del debugger, margini dell'editor, code lens, editor personalizzati e query sui progetti.

## Esempi {#samples}

| Esempio | Mostra |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Un comando nel menu Strumenti, una richiesta all'utente e un'impostazione |
| [InsertGuid](../../extensibility/samples/InsertGuid) | La modifica del documento attivo, una scorciatoia e un vincolo di abilitazione |
| [WordCount](../../extensibility/samples/WordCount) | Una finestra degli strumenti con un contesto dati e un pulsante |

Compilali rispetto a un OpenDevelop installato con il .NET 11 SDK:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Se OpenDevelop non si trova nella posizione predefinita, imposta prima `OPENDEVELOP_APP_PATH` sul suo eseguibile.
