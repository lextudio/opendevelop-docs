# Progetti web

OpenDevelop crea, compila ed esegue i tipi di progetto ASP.NET Core del .NET SDK. Questa pagina mostra che cosa offre ciascuno e come eseguirlo. I passaggi sono gli stessi per tutti, quindi vengono per primi.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [La tua prima pagina web](walkthroughs/first-web-page.md), [Scrivi un'app web con Blazor](walkthroughs/first-blazor-app.md), [Scrivi un'API web](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Creare, eseguire e arrestare {#create-run-and-stop}

1. Scegli **File > Nuovo > Soluzione**, cerca il modello (vedi [Tipi di progetto e linguaggi](templates.md)), inserisci un nome, controlla la posizione e scegli **Crea**.
2. Controlla le porte in `Properties/launchSettings.json`. Vedi [Impostare le porte](#set-the-ports).
3. Scegli **Compila > Compila soluzione**.
4. Scegli **Debug > Esegui senza debugger**. L'app si avvia con `dotnet`. Il server stampa l'indirizzo su cui è in ascolto, ad esempio `Now listening on: http://localhost:5101`. Per questa pagina non è stato verificato dove compaia quel testo nell'IDE.
5. Apri quell'indirizzo in un browser. Se il profilo di avvio in `launchSettings.json` ha `"launchBrowser": true`, la pagina si apre da sola non appena il server risponde. Lo fa anche **Debug > Esegui**. Gli sviluppatori di OpenDevelop lo hanno testato; io non l'ho provato. Il browser si apre anche quando il programma non scrive nulla durante l'avvio. Per fare in modo che il server esegua prima la pagina iniziale, così che un punto di interruzione lì si fermi prima dell'apertura del browser, seleziona **Richiedi la pagina iniziale prima di aprire il browser** nella pagina **Avvio ASP.NET Core** delle opzioni di progetto. È disattivata per impostazione predefinita.

Per fermarti a un punto di interruzione, avvia invece con **Debug > Esegui**. Vedi [Fare il debug di un'app web](#debug-a-web-app).

## Impostare le porte {#set-the-ports}

`Properties/launchSettings.json` contiene gli indirizzi su cui l'app è in ascolto, un elenco per ogni profilo (`http` e `https`). Nella versione usata per questa pagina, un progetto creato in OpenDevelop può ricevere la porta `0` in ogni indirizzo:

```json
"applicationUrl": "http://localhost:0"
```

In tal caso l'app si ferma all'avvio con il messaggio "Dynamic port binding is not supported when binding to localhost". È stato osservato con **ASP.NET Core Web API**. Controlla il file in ogni progetto web che crei e sostituisci uno `0` con un numero fisso, ad esempio:

```json
"applicationUrl": "http://localhost:5100"
```

Nel profilo `https` il valore ha due indirizzi, ad esempio `"https://localhost:7100;http://localhost:5100"`. Salva il file prima di eseguire il progetto. Gli altri progetti di questa pagina sono stati eseguiti con porte impostate in questo modo su numeri fissi.

## I tipi di progetto {#the-project-types}

| Modello | Che cosa ottieni | Eseguilo, poi |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` che risponde a ogni richiesta con un testo | `GET /` restituisce `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` con un endpoint `/weatherforecast`, un file `.http`, un documento OpenAPI | `GET /weatherforecast` restituisce JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` con pagine `.cshtml` e le relative classi `.cshtml.cs` | `GET /` restituisce la pagina Home |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` e `Views/` | `GET /` restituisce la pagina Home |
| **Blazor Web App** | `Components/` con `App.razor`, un layout e pagine come `Counter.razor` | `GET /` restituisce la pagina dell'app |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; viene eseguita nel browser | `GET /` restituisce la pagina che carica l'app |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` e `Services/GreeterService.cs` | risponde ai client gRPC |
| **Worker Service** | `Program.cs` e `Worker.cs`; nessuna pagina web | scrive una riga di log ogni secondo |

Ciascuno di essi si compila e si avvia da OpenDevelop. Segue una sezione per ognuno, poi le funzionalità comuni a tutti.

### Web API {#web-api}

`Program.cs` mappa `GET /weatherforecast`, che restituisce un elenco di cinque previsioni in formato JSON. Nell'ambiente Development il modello pubblica anche un documento OpenAPI all'indirizzo `/openapi/v1.json`. Il progetto ha un file `.http` con una richiesta di esempio.

### Razor Pages e MVC {#razor-pages-and-mvc}

Entrambi producono pagine sul server. Un progetto Razor Pages conserva ogni pagina come file `.cshtml` con accanto una classe `.cshtml.cs`, e un layout condiviso in `Pages/Shared`. Un progetto MVC ha `HomeController` in `Controllers/` e una vista per ogni azione in `Views/Home`.

### Blazor {#blazor}

Una **Blazor Web App** esegue il rendering dei suoi componenti, come `Counter.razor`, sul server. Una **Blazor WebAssembly Standalone App** non ha codice server proprio: il browser scarica il runtime .NET ed esegue i componenti. In entrambe, un componente è un file `.razor` con markup e un blocco `@code`. L'editor tratta i file `.razor` come Razor e i file `.razor.css` come CSS.

### gRPC {#grpc}

Il servizio è descritto in `Protos/greet.proto`, e `Services/GreeterService.cs` lo implementa. Una semplice richiesta di un browser all'indirizzo del servizio riceve la risposta `400 Bad Request`, perché l'indirizzo parla gRPC e non il normale HTTP. Usa un client gRPC per chiamarlo. Per questa pagina non è stato provato alcun client.

### Worker Service {#worker-service}

Un worker service è un programma che viene eseguito in background e non ha pagine web. `Worker.cs` contiene un ciclo che registra l'ora una volta al secondo, e `Program.cs` lo avvia. Eseguilo con **Debug > Esegui senza debugger**; le righe di log compaiono nell'output della console del programma.

La finestra Nuovo progetto può elencare due modelli con il nome **Worker Service**. Uno proviene dal pacchetto di modelli Microsoft identity, se quel pacchetto è installato nel tuo .NET SDK, ed è un progetto più vecchio e diverso. Seleziona la voce il cui nome breve è `worker`; la finestra mostra il nome breve sotto la descrizione del modello.

## Fare il debug di un'app web {#debug-a-web-app}

Metti un punto di interruzione nel codice che gestisce una richiesta, ad esempio su una riga del gestore di `/weatherforecast` di un progetto Web API, e scegli **Debug > Esegui**. Quando l'app è attiva, invia una richiesta da un browser o dal file `.http`. Il debugger si ferma sulla riga e il riquadro **Variabili locali** mostra le variabili del gestore. In un progetto Web API provato, il riquadro elencava `index` e `summaries`. Continua con i comandi descritti in [Debug](debugging.md).

Il debug del codice della pagina avviene in Chrome, Edge o Chromium. Arc non è supportato. Per usare un altro browser Chromium, imposta la variabile `CHROME_PATH` sul suo programma prima di avviare OpenDevelop. Non l'ho provato.

Il browser si avvia con un profilo nuovo e vuoto, quindi lì non hai effettuato l'accesso a nessun sito. Edge si apre come ospite, perché altrimenti accede con l'account di lavoro di Windows e sincronizza i tuoi dati. OpenDevelop elimina il profilo quando il debug termina. L'ho letto nel codice e non l'ho provato.

## Debug in Firefox {#debug-in-firefox}

Il componente aggiuntivo **Debugger di Firefox**, da [Componenti aggiuntivi extra](extra-addins.md), esegue il debug di una pagina in Firefox e nei browser basati su di esso. Richiede [Node.js](https://nodejs.org/). Serve per una cartella che hai aperto con il suo file `.vscode/launch.json`. Aggiungi una configurazione con `"type": "firefox"` e `"request": "launch"`, con `"file"` per una pagina su disco, oppure `"url"` e `"webRoot"` per una pagina di un server. Poi scegli **Debug > Esegui**. Una configurazione `attach` non è supportata. Un punto di interruzione nel codice eseguito durante il caricamento della pagina può essere mancato la prima volta. Ricarica la pagina.

Su Ubuntu, Firefox è uno snap e non può leggere il profilo temporaneo. Il debug termina allora con "connect ECONNREFUSED" e Firefox resta aperto. Imposta `"tmpDir"` nella configurazione su una cartella nella tua area di lavoro.

Gli sviluppatori hanno eseguito il debug di una pagina con una build precedente su macOS con Zen. Io non l'ho provato.

## Modificare i file di un progetto web {#editing-the-files-of-a-web-project}

L'editor colora i file `.razor` come Razor, i file `.razor.css` come CSS e i file `.cs` come C#. Il completamento del codice nei file `.razor` e `.cshtml` e Hot Reload di un'app web in esecuzione non sono stati provati per questa pagina.

## Pubblicare {#publish}

Nel riquadro **Progetti**, fai clic con il pulsante destro sul progetto web e scegli **Pubblica in cartella**. Il comando è disponibile per i progetti ASP.NET Core. Gli altri programmi hanno invece [**Pubblica**](publishing.md). Secondo il codice sottostante, chiede un profilo, una configurazione e una cartella di output (quella predefinita è `bin/Release/publish`), esegue `dotnet publish` e apre la cartella quando riesce. Può leggere i profili `.pubxml`. Per questa pagina non è stata eseguita una pubblicazione. Per altre destinazioni, come container o servizi cloud, esegui `dotnet publish` con le opzioni richieste dalla destinazione nel [Terminale](terminal.md).

## Non trattato {#not-covered}

Gli altri modelli web della finestra Nuovo progetto, ad esempio quelli con Microsoft identity, Angular o React, non sono stati eseguiti per questa pagina.
