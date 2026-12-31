# App Android: compilare ed eseguire nell'emulatore

Questa pagina percorre una piccola app Android, dal modello a un emulatore Android, prima dalla riga di comando e poi con **Debug** in OpenDevelop. Per installare l'Android SDK e creare emulatori, vedi [Android SDK ed emulatori](android.md).

![L'app del modello in esecuzione nell'emulatore Android](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [La tua prima app mobile](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Che cosa serve prima di tutto {#what-you-need-first}

- Il **workload Android** di .NET: `dotnet workload install android`.
- L'Android SDK (vedi [Android SDK ed emulatori](android.md)) con la piattaforma di destinazione del modello, e un emulatore (AVD).
- Un **JDK 17**. Gli strumenti di compilazione rifiutano alcune altre versioni; sul computer usato qui erano installati JDK 8, 11, 17 e 25, ed è stato usato il 17.

## Creare e compilare l'app {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**La prima volta non ha funzionato**, con `error XA5207: Could not find android.jar for API level 37.0`. Il modello ha come destinazione il livello API più recente, e la compilazione cercava l'SDK in `~/Library/Developer/Xamarin/android-sdk-macosx`, non in `~/Library/Android/sdk`, dove lo mettono Android Studio e l'SDK Manager di OpenDevelop. Le compilazioni dell'IDE trovano quella cartella (vedi [Quale Android SDK viene usato](android.md#which-android-sdk-is-used)); dalla riga di comando, installa la piattaforma indicata nel messaggio oppure indica alla compilazione dove si trova l'SDK:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Quella compilazione ha richiesto circa un minuto e ha prodotto `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`. `EmbedAssembliesIntoApk` rende l'APK installabile con un semplice `adb install`; senza, una build di debug si aspetta la distribuzione rapida dell'IDE.

Avvia un emulatore (**Strumenti > Gestione dispositivi** o `emulator -avd NAME`; aggiungi `-no-window` per uno senza finestra), poi:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Il nome dell'activity ha un hash generato; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` mostra il tuo. L'app ha mostrato "Hello, Android!".

## Eseguirla da OpenDevelop {#run-it-from-opendevelop}

1. Scegli **File > Apri** e seleziona `AndroidApp.csproj`; OpenDevelop crea accanto un `AndroidApp.sln`.
2. Avvia l'emulatore. La scelta del dispositivo per il progetto offre **Automatico** e ogni dispositivo o emulatore collegato (qui `emulator-5554`).
3. Scegli **Debug > Esegui** (F5). L'output del **Debug** diceva "Connecting to Android debug adapter..." e poi "Connected to Android debug adapter", circa un minuto dopo l'avvio, e l'app era in esecuzione nell'emulatore.

## Che cosa è stato provato {#what-was-tried}

Su macOS (Apple silicon) con il workload Android 37.2, un emulatore arm64 con Android 15 e OpenDevelop 6.0: compilazione, installazione e avvio dalla riga di comando, e **Debug > Esegui**, che ha collegato l'adattatore di debug ed eseguito l'app. L'esecuzione dall'IDE è avvenuta dopo la compilazione dalla riga di comando descritta sopra, quindi il riquadro **Debug** non ha mostrato output di compilazione; **non** è stato verificato se l'IDE compili da sé con la stessa impostazione dell'SDK. **Non provati:** punti di interruzione in un'app Android, Hot Reload, dispositivi reali, build di rilascio e firma, Windows e Linux, app Android MAUI.
