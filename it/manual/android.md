# Android SDK ed emulatori

Due finestre di OpenDevelop riguardano gli strumenti Android: **Android SDK Manager** installa e rimuove le parti dell'Android SDK, e **Gestione dispositivi** elenca i dispositivi che i designer possono usare come destinazione, compresi gli emulatori Android. Entrambe avviano gli strumenti da riga di comando dell'Android SDK (`sdkmanager`, `avdmanager`) e mostrano ciò che riportano.

Queste finestre sono state provate su macOS (Apple silicon) con un Android SDK già installato in `~/Library/Android/sdk`, e con OpenDevelop 5.9.8 e una versione di prova della 6.0.0, come indicato di seguito. Windows e Linux non sono stati provati.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [La tua prima app mobile](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Aprire le finestre {#open-the-windows}

Entrambe le voci si trovano nel menu **Strumenti**: **Android SDK Manager** e **Gestione dispositivi**.

## Quale Android SDK viene usato {#which-android-sdk-is-used}

Le compilazioni e il debug nell'IDE usano lo stesso SDK. L'IDE prende il primo tra questi:

1. `AndroidSdkDirectory`, se il tuo progetto lo imposta.
2. Una variabile di ambiente `AndroidSdkDirectory` con cui è stato avviato l'IDE.
3. La cartella che hai scelto in Android SDK Manager.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. La cartella abituale del tuo sistema, ad esempio `~/Library/Android/sdk` su macOS.

Per le cartelle dei punti da 3 a 6, una cartella priva di `platform-tools/adb` o di `platforms` viene ignorata, senza alcun messaggio. Una compilazione dalla riga di comando non legge la scelta fatta nell'SDK Manager.

Su macOS con Apple silicon, una nuova app Android si è compilata nell'IDE senza alcuna impostazione dell'SDK, mentre `dotnet build` dalla riga di comando falliva con XA5207 sullo stesso computer. Non ho provato l'ordine sopra indicato né il debug.

## Android SDK Manager {#android-sdk-manager}

![La finestra Android SDK Manager](../../manual/images/android-sdk-manager.png)

La finestra è intitolata **SDK e strumenti di Android**. Dall'alto verso il basso:

- **Percorso di Android SDK** è una casella con un elenco a discesa e un pulsante **...** per cercare la cartella. L'SDK di prova, in `~/Library/Android/sdk`, è stato trovato senza alcuna impostazione.
- Le schede **Piattaforme** e **Strumenti**. Ciascuna è un albero con le colonne Nome, Versione, Dimensione e Stato. Il suggerimento sopra l'albero dice "Seleziona o deseleziona le voci da installare o rimuovere."
- Un pulsante in basso a sinistra che dice, ad esempio, "2 aggiornamenti disponibili", il contatore "Install: 0" e il pulsante **Applica modifiche**. **Applica modifiche** è disattivato nello screenshot, in cui non è selezionato nulla.

La scheda **Piattaforme** ha un nodo per ogni livello API, ad esempio "API Level 36" e "Android 15.0 (API 35)", e un nodo per ogni anteprima. Un quadratino pieno nella casella di controllo indica che alcuni dei pacchetti sotto il nodo, ma non tutti, sono installati.

Sul computer di prova lo strumento elencava 613 pacchetti, 13 dei quali installati: tre piattaforme, quattro versioni di Build-Tools, Platform-Tools, due versioni di Command-line Tools, l'Emulator, un'immagine di sistema e un NDK. La lettura dell'elenco richiede alcuni secondi.

### Installare e rimuovere pacchetti {#install-and-remove-packages}

Seleziona il pacchetto, o deselezionane uno installato, e premi **Applica modifiche**. La colonna Stato mostrava "Da installare" durante l'installazione e poi "Installato". Non ho visto il testo durante una rimozione.

L'ho provato con il piccolo pacchetto `sources;android-30` ("Sources for Android 30"). Ha mostrato "Da installare", poi "Installato" dopo circa 20 secondi, e la cartella `~/Library/Android/sdk/sources/android-30` esisteva. L'ho rimosso allo stesso modo, e la cartella è sparita. Ciò è avvenuto in una versione di prova della 6.0.0. Gli sviluppatori di OpenDevelop dicono che l'installazione di un pacchetto nella 5.9.8 poteva fallire con "Broken pipe"; non l'ho provato nella 5.9.8. Pacchetti più grandi e immagini di sistema non sono stati provati.

Non provati: la scheda **Strumenti**, il pulsante **...**, la scelta di un altro percorso dell'SDK e il pulsante "Updates Available".

## Gestione dispositivi {#device-manager}

![La finestra Gestione dispositivi](../../manual/images/android-device-manager.png)

La finestra è intitolata **Gestisci dispositivi**. Ha un solo elenco per ogni tipo di dispositivo:

- **Questo computer**,
- **Simulatori iOS**, con il relativo runtime e stato,
- **Emulatori Android**, con il relativo livello API e stato.

Una riga sopra l'elenco indica se ogni origine è pronta, ad esempio "iOS simulators: ready   Android emulators: ready". L'elenco degli emulatori Android compare pochi secondi dopo l'apertura della finestra. La finestra lo legge eseguendo `avdmanager list avd`. Sul computer di prova mostrava l'unico dispositivo virtuale esistente, `maui_preview_35`, con il runtime "Android API 35" e lo stato Shutdown. Ho verificato che `avdmanager` elenca lo stesso dispositivo.

I pulsanti a destra sono **Avvia**, **Arresta**, **Modifica**, **Elimina** e **Nascondi dai selettori**, poi **New iOS simulators...** e **Nuovo emulatore Android**, e **Aggiorna**. I primi cinque agiscono sulla riga selezionata e sono disattivati finché non è selezionato nulla. **Aggiorna** rilegge tutte le origini; è stato provato, e l'elenco è rimasto invariato.

Nella prova non sono riuscito a selezionare una riga con il mouse, quindi **Avvia**, **Arresta**, **Modifica**, **Elimina** e **Nascondi dai selettori** non sono stati provati.

### Nuovo emulatore Android {#new-android-emulator}

![La finestra Create Android Virtual Device](../../manual/images/android-new-emulator.png)

**Nuovo emulatore Android** apre la finestra **Create Android Virtual Device**:

- A sinistra: **Nome**, **Dispositivo di base**, **Processore**, **OS** e le caselle di controllo **Google APIs** e **Google Play Store**.
- Al centro: una tabella di proprietà con un valore per ciascuna (Battery, fotocamere, core della CPU, GPS, modalità di emulazione della GPU, densità LCD, Memory (RAM), dimensione della scheda SD e altro), un pulsante alla fine di ogni riga per rimuoverla e **Add Property** con un pulsante **Aggiungi** per aggiungerne altre.
- A destra: **Dettagli**.
- **Annulla** e **Salva** in basso.

Nella prova le caselle **Dispositivo di base** e **OS** erano vuote all'apertura della finestra, e **Processore** mostrava `x86_64` anche se il Mac ha un processore arm64 e l'immagine di sistema installata è per arm64. L'unica immagine installata era `arm64-v8a`; non ho verificato se la finestra la offra. Non ho compilato il modulo, non ho premuto **Salva** né avviato un emulatore.

## Che cosa non è stato provato {#what-was-not-tried}

- La creazione, la modifica, l'avvio, l'arresto e l'eliminazione di un dispositivo virtuale.
- Gestione dispositivi su Windows e Linux, e Android SDK Manager su qualsiasi sistema diverso da macOS.
- L'esecuzione di un programma su un emulatore o un telefono.
