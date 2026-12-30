<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# La tua prima app mobile

Prepara gli strumenti per Android o iOS, poi compila, esegui ed effettua il debug di un'app.

Questa è la guida passo passo **La tua prima app mobile** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Installa il workload .NET {#workload}

Apri il riquadro "Terminale" ed esegui questa riga per Android:

```bash
dotnet workload install android
```

Per iOS servono un Mac e questa riga:

```bash
dotnet workload install ios
```

Se il comando richiede diritti di amministratore, anteponi sudo su macOS e Linux, oppure eseguilo come amministratore su Windows.

## 2. Installa gli strumenti della piattaforma {#tools}

Android: installa un JDK 17. Poi scegli Strumenti > Android SDK Manager, seleziona la piattaforma più recente e, nella scheda "Strumenti", Platform-Tools, Build-Tools ed Emulator, quindi premi "Applica modifiche".

iOS: installa Xcode dall'App Store e aprilo una volta.

## 3. Prepara un dispositivo {#device}

Apri "Gestione dispositivi", crea un emulatore Android o un simulatore iOS e avvialo. Il primo avvio richiede alcuni minuti.

Pulsante nell’IDE: **Gestione dispositivi**

## 4. Crea l'app {#create}

Scegli File > Nuovo > Soluzione, poi "Android Application" o "iOS Application". Inserisci un nome e crea la soluzione.

## 5. Scegli dove eseguirla {#target}

L'elenco accanto al pulsante Esegui sulla barra degli strumenti contiene dispositivi, emulatori e simulatori. "Automatico" ne prende uno pronto.

## 6. Esegui l'app {#run}

Premi F5. OpenDevelop compila l'app, la installa sul dispositivo e la avvia. La prima volta richiede alcuni minuti; il riquadro "Output" mostra a che punto è.

## 7. Fermati a un punto di interruzione {#breakpoint}

Imposta un punto di interruzione in MainActivity.cs, nel metodo OnCreate, oppure per iOS in AppDelegate.cs, nel metodo FinishedLaunching. Premi di nuovo F5. Il debugger funziona come con un programma su questo computer.

## 8. Modifica l'app {#change}

Cerca nel progetto "Hello, Android!" o "Hello, iOS!", scrivi un testo a tua scelta e premi F5.

## 9. Eseguila sul tuo telefono {#phone}

Android: attiva il debug USB nelle opzioni sviluppatore del telefono e collegalo.

iOS: abbina l'iPhone o l'iPad al Mac. Al progetto servono anche un'identità di firma e un profilo di provisioning.

Il telefono compare poi nell'elenco accanto al pulsante Esegui.

[Altro sui dispositivi iOS](../../../manual/ios-apps.md)

## Altre informazioni {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
