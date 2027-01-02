# Azure Functions

Il componente aggiuntivo Azure Functions crea progetti Azure Functions con Azure Functions Core Tools (`func`), aggiunge funzioni, le esegue sul tuo computer e avvia l'emulatore di archiviazione Azurite. Tutto viene eseguito in locale: non serve un account Azure e nulla viene distribuito su Azure.

> **Nuovo e in anteprima.** Il componente aggiuntivo fa parte della release `v6.0.2` di [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funziona con OpenDevelop 6.0.0 e versioni successive. Installalo da **Gestione componenti aggiuntivi**, come descritto in [Componenti aggiuntivi extra](extra-addins.md).

## Che cosa serve prima di tutto {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), versione 4. Il componente aggiuntivo crea progetti per il modello di worker isolato con .NET 8, .NET 9 o .NET 10.
- Un [.NET SDK](dotnet-sdks.md) per il framework che scegli.
- Per eseguire funzioni timer, di coda e blob, che richiedono una connessione all'archiviazione, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), ad esempio da `npm install -g azurite`. Le funzioni HTTP non ne hanno bisogno.

## Indicare a OpenDevelop dove si trovano gli strumenti {#tell-opendevelop-where-the-tools-are}

Se `func` o Azurite è installato in un posto in cui il componente aggiuntivo non cerca, sceglilo in **Strumenti > Opzioni > Strumenti > Azure Functions**. Ogni casella mostra che cosa trova la ricerca automatica; lasciala vuota per usarlo. Un file che scegli viene usato in via esclusiva: se non esiste, la finestra Azure Functions lo dice.

## Creare un progetto {#create-a-project}

1. Scegli **Strumenti > Azure Functions**. La riga di stato mostra quali tra `func`, il .NET SDK e Azurite sono stati trovati.
2. Scegli **Nuovo progetto** e compila il modulo: la cartella in cui creare il progetto (**Sfoglia** la seleziona), il nome del progetto, il framework di destinazione (`net8.0`, `net9.0` o `net10.0`) e il modello di trigger della prima funzione. Scegli **OK**.
3. Attendi. Un vero `func init` e `func new` hanno richiesto ciascuno circa 30 secondi su un Mac con Apple silicon. La riga in fondo alla finestra indica "Created" con la cartella del progetto quando ha finito.
4. Apri il nuovo `.csproj` con **File > Apri > Soluzione**.

**New Function...** aggiunge una funzione al progetto della soluzione aperta che ha un `host.json`.

## Eseguirlo {#run-it}

Scegli **Run (func start)**. Avvia `func start` nel riquadro **Terminale**, nella cartella del progetto, e richiede una cartella attendibile. Il terminale elenca le funzioni e i loro indirizzi; una funzione HTTP risponde a `http://localhost:7071/api/<name>`.

**Start Azurite** esegue Azurite nel terminale con i dati nella cartella locale dei dati applicazione di OpenDevelop. **Use Azurite Storage** imposta `AzureWebJobsStorage` su `UseDevelopmentStorage=true` nel file `local.settings.json` del progetto. Un progetto creato con `func init` ha già quel valore, quindi serve ai progetti che puntano altrove.

## Che cosa è stato provato {#what-was-tried}

L'intero percorso è stato seguito in OpenDevelop 6.0 su macOS con Core Tools 4.17.0 e il .NET 11 SDK, da un test che pilota l'IDE: **New Project...** ha creato un progetto .NET 10 con una funzione HTTP, il progetto è stato aperto, **New Function...** ha aggiunto una funzione timer, **Use Azurite Storage** ha mantenuto l'impostazione e **Run (func start)** ha avviato il progetto nel terminale, dove ha risposto a `http://localhost:7071/api/Function1` con "Welcome to Azure Functions!". Ci sono voluti circa tre minuti e mezzo. Una seconda esecuzione, con Azurite, ha creato un progetto con una funzione timer, ha avviato Azurite con **Start Azurite** ed eseguito il progetto; l'host ha segnalato di essere in esecuzione. Una terza esecuzione ha creato un progetto con una funzione di coda, ha messo un messaggio nella sua coda, ha eseguito il progetto, e la funzione ha prelevato il messaggio dalla coda. Senza Azurite, lo stesso tipo di progetto si ferma all'avvio con "Connection refused" sulla porta 10000. Gli altri modelli sono stati provati solo a mano fuori dall'IDE, e Windows e Linux non sono stati provati.
