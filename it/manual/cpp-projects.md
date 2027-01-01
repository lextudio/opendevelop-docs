---
description: Apri e compila progetti C++ e C++/CLI in OpenDevelop su Windows. Che cosa va installato, come verificarlo e che cosa significano i messaggi di errore.
---

# Progetti C++

Su Windows, il componente aggiuntivo **C++ Binding** apre e compila progetti C++ (`.vcxproj`). Questa pagina dice che cosa va installato a tale scopo, come OpenDevelop lo trova e come individuare il problema quando un progetto non si carica o non si compila.

Servono OpenDevelop 6.0.0 o successivo e il [componente aggiuntivo](extra-addins.md). I progetti C++ non si possono aprire su macOS e Linux.

## Che cosa serve {#what-you-need}

| La tua soluzione contiene | Installa con Visual Studio Installer |
|---|---|
| Solo progetti C#, Visual Basic o F# | Niente. Basta il .NET SDK |
| Un progetto C++ | Il carico di lavoro **Sviluppo di applicazioni desktop con C++** |
| Un progetto C++/CLI (compilato con `/clr`) | Lo stesso carico di lavoro, e il singolo componente **Supporto per C++/CLI** per la tua versione degli strumenti di compilazione C++ |

Li hanno sia Visual Studio sia il più piccolo **Build Tools per Visual Studio**. OpenDevelop non li include. Microsoft offre entrambi nella sua [pagina di download](https://visualstudio.microsoft.com/downloads/), ciascuno con le proprie [condizioni di licenza](https://visualstudio.microsoft.com/license-terms/). Bastano i soli Build Tools, anche per un progetto C# per .NET 11 che usa una libreria C++/CLI. Per aggiungere qualcosa in seguito, vedi [Modificare Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Poi scegli **File > Nuovo > Soluzione** e cerca `C++`. I modelli sono **C++ Console Program**, **C++ Static Library** e **C++/CLI Class Library**. Il nuovo progetto si apre con il suo file sorgente, `main.cpp` o `MyClass.cpp`.

I file C e C++ prendono i colori dal componente aggiuntivo. Per il completamento e i problemi mentre digiti, installa anche il singolo componente **Strumenti C++ Clang per Windows**, oppure LLVM: il componente aggiuntivo usa allora il loro server di linguaggio `clangd`. Dopo, riavvia OpenDevelop. Senza `clangd` non c'è completamento, gli errori compaiono solo dopo una compilazione e OpenDevelop non ne spiega il motivo.

## Come funziona {#how-it-works}

Un file `.vcxproj` importa file di regole che vengono forniti solo con gli strumenti di compilazione C++. Senza di essi, OpenDevelop non può nemmeno leggere il progetto. Per questo non si apre, anche se non hai avviato una compilazione.

| Progetto | Chi lo compila |
|---|---|
| Un progetto C++ | `MSBuild.exe` degli strumenti di compilazione C++ |
| Un progetto .NET che fa riferimento a un progetto C++, direttamente o tramite altri | Lo stesso `MSBuild.exe`, perché la compilazione legge anche il progetto C++ |
| Ogni altro progetto .NET, anche nella stessa soluzione | Il .NET SDK che hai scelto in **Strumenti > Opzioni > .NET SDK**, o l'MSBuild di Visual Studio se [hai scelto quello](installation.md#build-tools) |

Quindi un progetto C# che fa riferimento a un progetto C++ non viene necessariamente compilato con il .NET SDK delle opzioni. Per lo stesso motivo, `dotnet build` non riesce a compilarlo.

OpenDevelop chiede a `vswhere`, un programma di Visual Studio Installer, le installazioni presenti sul computer. Per impostazione predefinita, prende la più recente che ha tutto ciò che serve. Una release ha la precedenza su un'anteprima. Puoi anche selezionarne una, o una cartella, in **Strumenti > Opzioni > .NET SDK**, vedi [Build Tools su Windows](installation.md#build-tools). Il componente aggiuntivo segue questa scelta con OpenDevelop 6.0.1 o versioni successive.

## Individuare il problema {#find-the-fault}

Esegui queste verifiche nell'ordine indicato. I comandi sono per PowerShell.

### 1. C'è un'installazione? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Questo elenca le cartelle di tutte le installazioni. Se l'elenco è vuoto, o `vswhere.exe` non esiste, non è stato installato nulla con Visual Studio Installer. Una cartella copiata da un altro computer non viene trovata.

### 2. Ha gli strumenti di compilazione C++? {#check-the-tools}

Inserisci nella prima riga una cartella dell'elenco:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Tutti e tre devono indicare `True` per almeno un'installazione. In caso contrario, aggiungi il carico di lavoro **Sviluppo di applicazioni desktop con C++** in Visual Studio Installer.

### 3. Ha C++/CLI? {#check-cpp-cli}

Solo per i progetti compilati con `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Per altre piattaforme, scrivi `x86` o `arm64` al posto di `x64`. Il percorso contiene la versione degli strumenti di compilazione C++. Se hai più versioni, il file serve per quella che compila il tuo progetto.

### 4. Il progetto si compila fuori da OpenDevelop? {#build-outside}

Compila lo stesso progetto con lo stesso programma:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

La seconda riga è per un progetto C# che fa riferimento al progetto C++.

- **Non riesce neanche qui:** il problema è nel progetto o negli strumenti installati. Il messaggio è lo stesso di qualsiasi altro strumento, quindi puoi cercarlo.
- **Qui funziona, ma non in OpenDevelop:** [segnalalo](https://github.com/lextudio/OpenDevelop/issues), con il testo del riquadro **Output**.

### 5. Dopo aver installato qualcosa {#after-an-installation}

Chiudi la soluzione e riaprila. Se prima OpenDevelop non aveva trovato alcuno strumento, li cerca di nuovo, quindi non serve riavviarlo. Se aveva già trovato un'installazione, continua a usare quella: riavvia OpenDevelop per usare un Visual Studio più recente installato in seguito, oppure [selezionalo nelle opzioni](installation.md#build-tools).

## Messaggi {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

Il progetto non è stato caricato. OpenDevelop non ha trovato alcuna installazione con il compilatore C++, i suoi file di regole e `MSBuild.exe`.

1. Installa il carico di lavoro **Sviluppo di applicazioni desktop con C++** con Visual Studio Installer.
2. Riapri la soluzione.
3. Se il messaggio ricompare, esegui la [prima](#check-the-installation) e la [seconda verifica](#check-the-tools).

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

Gli strumenti di compilazione C++ ci sono, ma manca la parte per `/clr` per la piattaforma che compili.

1. In Visual Studio Installer, scegli **Modifica** e poi **Singoli componenti**.
2. Cerca `C++/CLI` e seleziona il supporto per la versione dei tuoi strumenti di compilazione C++.
3. Compila di nuovo. Se il messaggio ricompare, esegui la [terza verifica](#check-cpp-cli). Guarda la versione nel percorso.

### MSB4278 {#msb4278}

Questo indica che un file importato non esiste e sembra far parte di un componente di Visual Studio. Il .NET SDK ha provato a leggere un progetto C++. Lo vedi quando usi `dotnet build` per un progetto C++, o per un progetto che fa riferimento a uno di essi. Usa `MSBuild.exe` come nella [quarta verifica](#build-outside).

Se compare in OpenDevelop stesso, verifica di avere la versione 6.0.0 o successiva.

### NETSDK1145 {#netsdk1145}

Questo indica che manca un pack del .NET SDK. Con un progetto C++, la causa abituale è la piattaforma: senza indicarne una, il progetto C++ conta come un progetto per Win32, e il .NET SDK non ha un pack di questo tipo. Indica la piattaforma, ad esempio `-p:Platform=x64`.

OpenDevelop indica da sé la piattaforma. Se vedi il messaggio lì, o se persiste anche indicando una piattaforma, cerca una seconda causa: Microsoft dice che spesso dipende da un .NET SDK più recente di quello in Visual Studio, nei progetti C++/CLI. La sua [pagina su NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) dice che cosa fare.

## Che cosa non funziona {#limits}

- I progetti C++ funzionano solo su Windows.
- Non puoi fare il debug di un semplice programma C++ con F5. Eseguilo con Ctrl+F5. Puoi fare il debug della [libreria C++ di un programma C#](debugging.md#native-code).
- Una nuova soluzione C++ può aprirsi con una scheda che dice che è stata creata con una versione precedente. Non c'è nulla da aggiornare: chiudi la scheda.
- C++/CLI è per le librerie. .NET non supporta i programmi C++/CLI.
- L'editor C# completa i tipi di una libreria C++/CLI dopo che l'hai compilata la prima volta.

Gli sviluppatori hanno provato su Windows un progetto C# per .NET 11 con un riferimento a un progetto C++/CLI, con Build Tools 2026 18.11 e .NET SDK 11.0.100, senza Visual Studio. Si è compilato, eseguito e fermato ai punti di interruzione nel codice C# con F5, e l'editor C# ha completato i tipi della libreria. Versioni precedenti non sono state provate. Hanno inoltre compilato un programma console e una libreria statica in Debug e Release, eseguito il programma e fatto doppio clic sugli errori del compilatore nell'**Elenco errori**. Con il componente aggiuntivo della release `v6.0.0-rc12`, hanno compilato il programma console su un computer senza `clangd`: i colori e l'**Elenco errori** funzionavano. Il resto di questa pagina, compreso `clangd`, proviene dal codice sorgente del componente aggiuntivo. Non l'ho provato di persona.
