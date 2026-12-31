# App iOS: compilare ed eseguire nel simulatore

Questa pagina percorre una piccola app iOS, dal modello al simulatore iOS, prima dalla riga di comando e poi con **Debug** in OpenDevelop. Serve un Mac: gli strumenti iOS usano Xcode.

![L'app del modello in esecuzione nel simulatore iOS](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [La tua prima app mobile](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Che cosa serve prima di tutto {#what-you-need-first}

- Un Mac con **Xcode** installato e aperto almeno una volta, così da aver accettato la licenza e installato i simulatori.
- Il **workload iOS** di .NET: `dotnet workload install ios`. Verifica con `dotnet workload list`.
- Per il simulatore OpenDevelop non richiede un'identità di firma né un account Apple. Un dispositivo reale sì: vedi [Fare il debug su un iPhone o iPad](#debug-on-an-iphone-or-ipad).

## Creare e compilare l'app {#create-and-build-the-app}

In un terminale:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

La prima compilazione ha richiesto circa un minuto. Ha mostrato un avviso, che il file di impostazioni di Xamarin `Settings.plist` è deprecato; la compilazione è comunque riuscita. L'app si trova in `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Su un Mac Intel usa `iossimulator-x64`.

Per installarla a mano su un simulatore:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

L'app ha mostrato "Hello, iOS!".

## Eseguirla da OpenDevelop {#run-it-from-opendevelop}

1. Scegli **File > Apri** e seleziona `IosApp.csproj`. OpenDevelop crea accanto un `IosApp.sln`.
2. In **Debug > iOS Simulator** le scelte sono **Automatico** e tutti i simulatori elencati da `xcrun simctl`, ciascuno con la sua versione di iOS. Quello avviato ha un punto. Scegline uno, o lascia **Automatico**.
3. Scegli **Debug > Esegui** (F5). L'output di **Debug** mostra la compilazione, poi "Installing on iPhone 17 (iOS 27.2)...", e l'app si avvia nel simulatore con il debugger collegato.

**La prima volta, abbi pazienza.** Con **Automatico**, OpenDevelop ha scelto un iPhone 17 con iOS 27.2 che non era mai stato avviato. La fase di installazione ha richiesto circa cinque minuti prima che comparisse l'app, e nel frattempo l'output di **Debug** non mostrava nulla di nuovo. Un simulatore già avviato in precedenza, e una seconda esecuzione, sono stati molto più rapidi: la sola compilazione ha richiesto sette secondi. Se l'attesa ti preoccupa, avvia tu il simulatore una volta (`xcrun simctl boot ...` e `xcrun simctl bootstatus ... -b`) prima della prima esecuzione.

## Fare il debug su un iPhone o iPad {#debug-on-an-iphone-or-ipad}

Lì l'app non è un processo del tuo Mac, quindi il debugger non può collegarvisi dall'esterno. OpenDevelop inserisce nell'app un piccolo agente (`SharpDbg.IosAgent`). L'agente viene eseguito dentro l'app e comunica con l'IDE tramite il cavo USB, o tramite Wi-Fi.

**Che cosa serve.**

- Tutto quanto sopra, e il dispositivo abbinato al Mac. Collegalo con un cavo USB, oppure tienilo nella stessa rete del Mac.
- Un account Apple con cui Xcode ha effettuato l'accesso. Per provare la tua app ne basta uno gratuito: vedi [Firmare l'app](#sign-the-app).

**Passaggi.**

1. In **Debug > Dispositivo iOS**, o nell'elenco a discesa accanto a **Esegui** sulla barra degli strumenti, i dispositivi abbinati noti a `devicectl` sono elencati accanto ai simulatori. Un punto contrassegna quelli raggiungibili, via cavo o Wi-Fi. Scegli il tuo dispositivo. La scelta viene memorizzata con il progetto. Se l'app non ha ancora un profilo di provisioning valido per il dispositivo, quando premi F5 OpenDevelop chiede [come firmarla](#sign-the-app).
2. Premi F5. OpenDevelop compila l'app per `ios-arm64` con l'agente all'interno, in modo che l'SDK iOS li firmi entrambi. Avvia l'app con `devicectl` e si collega all'agente. Con un cavo collegato, usa il cavo. L'output dell'app compare nel riquadro **Debug**.
3. Imposta punti di interruzione, esegui passo passo ed esamina le variabili. **Debug > Arresta processo** termina l'app sul dispositivo.

**Da sapere.**

- **iOS termina un'app che impiega circa 20 secondi ad avviarsi,** e il tempo fermo a un punto di interruzione conta. Quando mi sono fermato in `FinishedLaunching` più a lungo, l'app è scomparsa e la sessione di debug è terminata. Dopo l'avvio non c'è questo limite: ho tenuto l'app ferma a un punto di interruzione in un timer per 40 secondi e ha continuato.
- **Automatico** significa sempre un simulatore. Un dispositivo che hai scelto e che non è collegato è un errore. OpenDevelop non ne sceglie mai un altro al posto tuo.
- L'app attende fino a 15 secondi che l'IDE si colleghi, perché iOS termina un'app che impiega troppo ad avviarsi.
- Tramite Wi-Fi il debugger usa il tunnel crittografato che macOS mantiene tra il Mac e un dispositivo abbinato. La porta di debug non è aperta ad altri nella rete.
- Il collegamento a un'app già in esecuzione sul dispositivo non è supportato.
- Se F5 subito dopo l'apertura della soluzione non riesce con `NETSDK1047`, premilo di nuovo. A me è successo una volta.

**Che cosa funziona e che cosa no.** L'ho provato su un iPad Pro (10,5 pollici) con iOS 17.7 tramite USB, da un Mac con Apple silicon e Xcode 27.2, su una build di sviluppo.

| Funziona | Non funziona su un dispositivo |
|---|---|
| Punti di interruzione, anche aggiunti mentre l'app è in esecuzione, punti di interruzione di funzione e un messaggio di log su un punto di interruzione | Assegnare un nuovo valore nella finestra **Variabili locali** |
| Esegui istruzione/routine, esegui istruzione, esci, e **Interrompi** | Impostare l'istruzione successiva |
| Variabili locali, i membri di un oggetto, Auto e i valori nell'editor | Memoria, Registri e Disassembly |
| Valutare un'espressione, anche una che chiama un metodo o assegna un valore, come `count = 5` | |
| Stack di chiamate, thread, stack in parallelo e moduli caricati | |
| Fermarsi a un'eccezione gestita, con tipo e messaggio su una scheda | |
| L'output dell'app, **Esegui senza debugger** e il riavvio sopra un'app già in esecuzione | |
| **Riavvia**, che compila il progetto e avvia di nuovo l'app. Ha richiesto 100 secondi | |

**Tramite Wi-Fi** sono stati testati su un iPad con iOS 17.7: avvio, un punto di interruzione, variabili locali, un messaggio di log su un punto di interruzione, **Riavvia** e **Arresta processo**.

**Non provati:** un iPhone, versioni più recenti di iOS, la configurazione Release, le condizioni sui punti di interruzione e un dispositivo non collegato.

## Firmare l'app {#sign-the-app}

Apple consente l'esecuzione di un'app su un dispositivo solo quando è stata firmata da un team. I team provengono dagli account in Xcode, perché Apple permette solo a Xcode di accedere a un account Apple.

**Strumenti > Opzioni > Strumenti > Firma iOS** elenca i team di Xcode. Se il tuo non c'è, fai clic sul pulsante **Accedi con Xcode** accanto a **Team**. La finestra ti guida nell'accesso e termina quando Xcode ha un nuovo team. La password la inserisci in Xcode; OpenDevelop non la vede. Per rimuovere un team, esci dall'account in Xcode.

| Account | Da sapere |
|---|---|
| Gratuito | Un profilo è valido per 7 giorni, e su un dispositivo possono esserci al massimo 3 app di questo tipo |
| Un team dell'Apple Developer Program (a pagamento) | OpenDevelop crea anche un certificato di sviluppo e registra il dispositivo, quando mancano |

Quando avvii un'app priva di un profilo valido per il dispositivo, si apre la finestra **Firma per un dispositivo iOS**:

1. Scegli il team.
2. Controlla l'**ID applicazione**, come `com.example.app`. Non deve appartenere a un altro team.
3. Scegli **Crea e continua**.

In questo modo vengono creati l'ID applicazione e un profilo di sviluppo nel tuo account Apple. **Usa un simulatore** avvia invece l'app lì, per questa volta.

- Con **Rinnova automaticamente alla scadenza**, OpenDevelop crea un nuovo profilo al primo avvio dopo la scadenza di quello vecchio. Per impedirgli di creare profili, scegli **Usa solo quelli esistenti** in **Profili di provisioning** nelle opzioni.
- OpenDevelop conserva il team e l'ID applicazione nelle tue impostazioni del progetto, non nel file di progetto.
- Un progetto che indica un proprio `CodesignKey` o `CodesignProvision` resta invariato.
- Qui non serve una chiave di App Store Connect. Serve solo per le [applicazioni Mac](publishing.md#macos).

L'accesso con Xcode è stato provato su un Mac. Gli sviluppatori hanno anche fatto creare un profilo per un'app che poi è stata eseguita su un iPad. Lo hanno fatto con un comando, non con F5 e la finestra **Firma per un dispositivo iOS**, che non è stata provata.

## Che cosa è stato provato {#what-was-tried}

Su macOS (Apple silicon) con Xcode 27.2, il workload iOS 27.2, OpenDevelop 6.0 e il modello descritto sopra: compilazione, installazione e avvio dalla riga di comando su un simulatore iOS 26.5; e **Debug > Esegui** nell'IDE, che ha compilato, installato su un simulatore iOS 27.2 e raggiunto lo stato "debugging" con l'app in esecuzione. **Non provati:** punti di interruzione in un'app iOS nel simulatore, Hot Reload, build di release e App Store, un Mac Intel, app iOS MAUI (vedi [Designer](designers.md) per il designer MAUI).
