# Python

Il componente aggiuntivo Python aggiunge completamento, controlli, esecuzione, debug e test per file e progetti Python.

> **Nuovo e in anteprima.** Il componente aggiuntivo fa parte della release `v6.0.2` di [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funziona con OpenDevelop 6.0.0 e versioni successive. Installalo da **Gestione componenti aggiuntivi**, come descritto in [Componenti aggiuntivi extra](extra-addins.md).

## Che cosa serve {#what-you-need}

Il componente aggiuntivo non contiene Python né i suoi strumenti. Installali tu:

- **Python.**
- **ty**, per il completamento, il controllo dei tipi e la navigazione: `uv tool install ty`. Senza di esso un file Python è colorato e l'**Elenco errori** dice che serve ty.
- **Ruff**, per le correzioni di lint e la formattazione. Senza di esso, ty funziona da solo e nulla segnala che Ruff manca.
- **debugpy**, per il debug, installato nel Python che esegue il tuo programma: `python -m pip install debugpy`.
- **pytest**, per i test.

OpenDevelop usa l'ambiente virtuale (`.venv` o `venv`) accanto al tuo file o sopra di esso, altrimenti `python3` nel `PATH`. Scegline un altro in **Strumenti > Opzioni > Python**.

## Eseguire un file ed eseguirne il debug {#run-and-debug-a-file}

Apri un file `.py` e scegli **Debug > Run Python File** per eseguirlo nel terminale, oppure **Debug > Debug Python File** per eseguirne il debug con punti di interruzione, esecuzione passo passo, **Stack di chiamate**, **Variabili locali** ed **Espressioni di controllo**. Entrambi sono anche nel menu di scelta rapida dell'editor.

**Debug > Attach to debugpy...** si connette a un programma che hai avviato con `python -m debugpy --listen 5678 app.py`.

La pagina **Strumenti > Opzioni > Python** contiene l'interprete, gli argomenti del tuo programma, **Just My Code**, dove va l'output e se i pacchetti di un progetto vengono installati alla sua apertura.

## Progetti {#projects}

La finestra Nuovo progetto ha un modello **Python Application**. Crea un progetto `.pyproj` con un `main.py`. **F5** ne esegue il debug e **Ctrl+F5** lo esegue. Nel menu **Progetto**, **Create Python Environment** crea un ambiente virtuale e **Select Python Interpreter** sceglie l'interprete del progetto.

## Test {#tests}

Il riquadro **Unit test** elenca i test pytest dei progetti Python e delle cartelle che hanno un file di progetto pytest o Python. Vedi [Unit test](unit-testing.md).

## Che cosa è stato provato {#what-was-tried}

Gli sviluppatori hanno installato il componente aggiuntivo con Gestione componenti aggiuntivi in OpenDevelop 6.0.2 su Ubuntu (ARM64). Un file `.py` si è aperto a colori e, senza ty, l'**Elenco errori** lo richiedeva. Il completamento, il debug, i test e il modello `.pyproj` non sono stati provati con questa release. Io non ho provato questo componente aggiuntivo.
