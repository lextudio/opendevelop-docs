---
description: Usa l'IDE gratuito OpenDevelop in Chrome o Edge senza installarlo. Che cosa funziona, che cosa no, dove il browser conserva i tuoi file e come non perderli.
---

# OpenDevelop nel browser

La versione web è l'IDE in una pagina web: [ide.opendevelop.net](https://ide.opendevelop.net/). Non c'è nulla da installare, nemmeno .NET. L'editor, il compilatore e i tuoi programmi vengono eseguiti nel browser, sul tuo computer. [Crea un nuovo progetto](#make-a-project) ogni volta che vuoi provare un'idea. Puoi anche [aprire un repository di GitHub](#open-a-repository) tramite il suo indirizzo.

::: warning Questa è un'anteprima
È una build di sviluppo. Può essere più recente dell'ultima release e non è stabile quanto la versione desktop. Conserva i progetti importanti in [una cartella del tuo computer](#where-your-files-are) oppure esegui il push su GitHub. Per il lavoro quotidiano, [installa OpenDevelop](installation.md).
:::

## Quando usare la versione desktop {#desktop-version}

La versione web va bene per provare in qualsiasi momento un'idea in un nuovo progetto, per esaminare un repository e per piccoli programmi. [Installa la versione desktop](installation.md) quando vuoi:

- eseguire programmi ASP.NET Core o unit test
- modificare il codice mentre il programma è in esecuzione, con Hot Reload
- pubblicare un programma
- lavorare con gli agenti di programmazione nel riquadro **Chat** o installare componenti aggiuntivi
- usare un server Git diverso da GitHub

[Questa tabella](../features/mobile-and-web.md#at-a-glance) confronta tutte le versioni, e [l'elenco qui sotto](#what-does-not-work) contiene i dettagli.

## Open source, senza server nascosti {#open-source}

- **Chiunque può ottenere il codice.** OpenDevelop è open source con licenza MIT, versione web compresa: ecco [il suo codice sorgente](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) ed ecco [il sito finito](https://github.com/lextudio/opendevelop-web). Puoi leggerlo, compilarlo, modificarlo e [metterlo sul tuo server](web-server.md). La cronologia del repository del sito indica il commit di OpenDevelop da cui è stato compilato ogni aggiornamento.
- **Tutto il lavoro su un programma, in una sola pagina.** Crea un progetto o clonane uno, modificalo, progetta le sue finestre, compilalo, eseguilo, fanne il debug e invia le modifiche. [La tabella qui sotto](#project-types) dice che cosa funziona per quale progetto.
- **Tutto viene eseguito nella sandbox del browser.** L'IDE, i compilatori e i tuoi programmi sono WebAssembly in Chrome o Edge. Non esiste un nostro account.
- **Il server fa due cose.** Invia i file del sito. E quando usi Git con GitHub, inoltra le richieste di Git, perché GitHub non risponde a pagine di altri siti. Ciò che cloni o di cui esegui il push passa allora attraverso di esso, ma non ha codice che lo memorizzi. La [pagina sulla privacy](../privacy.md#opendevelop-in-the-browser) dice che cosa Cloudflare può registrare. Puoi leggere anche [il suo programma](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Non devi fidarti della nostra parola. Apri gli strumenti di sviluppo del browser e guarda la scheda **Network**. Oltre al sito stesso, l'IDE contatta nuget.org e le origini dei pacchetti che hai aggiunto, quando cerchi o ripristini pacchetti. Le richieste di Git vanno al sito, a indirizzi che iniziano con `/github/`. Un programma che esegui può contattare altri server di sua iniziativa. Vedi la [pagina sulla privacy](../privacy.md#opendevelop-in-the-browser).

## Che cosa serve {#what-you-need}

- Un Chrome o Edge aggiornato su un computer, con l'accelerazione grafica attivata. Firefox, Safari e i telefoni non funzionano.
- Uno schermo di almeno 1440 × 900. Per i designer è meglio 1920 × 1080. Queste sono le dimensioni dopo il ridimensionamento del sistema: uno schermo di 2880 × 1800 al 200 % conta come 1440 × 900. La pagina non si avvia su uno schermo il cui lato più corto è inferiore a 500.
- Una buona connessione per la prima visita: circa 90 MB prima che compaia la finestra e circa 130 MB in più quando apri il primo progetto, per il .NET SDK, la compilazione e il servizio C#. Questi numeri sono calcolati dai file del sito. Il browser conserva i file, quindi le visite successive si avviano più rapidamente.

Su uno schermo più piccolo, fai spazio al designer: attiva [nascondi automaticamente](windows.md) per riquadri come **Output** e **Modifiche Git**, oppure chiudili.

Se il browser o lo schermo non possono eseguire OpenDevelop, la pagina dice che cosa manca prima di iniziare il grande download e rimanda alla versione desktop.

## Provare un'idea in un nuovo progetto {#make-a-project}

Quando vuoi provare qualcosa, crea un nuovo progetto. Non richiede accesso, installazione né una cartella del computer. Scegli il modello adatto:

| Per provare | Modello |
|---|---|
| Un pezzo di codice, un algoritmo o un pacchetto NuGet | **Console App** |
| Una finestra con XAML | **OpenAvalon WPF Application** |
| Un form con controlli | **OpenAvalon Windows Forms App** |
| Codice condiviso da più programmi | **Class Library** |

Ognuno è disponibile per C#, Visual Basic e F#. [Questa tabella](#project-types) dice che cosa funziona per ciascuno.

Per un programma console, questi sono i passaggi. Differiscono da [quelli della versione desktop](first-project.md).

1. Scegli **File > Nuovo > Soluzione**, seleziona **Console App** e scegli **Avanti**. Se l'elenco è corto, contiene solo i modelli che hai usato in precedenza: scegli **Tutti i tipi di progetto**.
2. Inserisci il nome `HelloWorld`. Mantieni la posizione `/home/OpenDevelop Projects`, che è nel browser, oppure inserisci una cartella del tuo computer sotto `/folders`: vedi [sotto](#open-a-folder-of-your-computer).
3. Lascia selezionata **Crea cartella per questa soluzione** e scegli **Crea**. Un progetto che si trova direttamente in `/home` o `/folders` non si compila.
4. Con il primo progetto, la pagina scarica il .NET SDK e dice **Loading the .NET SDK…**. Attendi che il progetto compaia nel riquadro **Progetti**. Poi si apre il suo file sorgente principale.
5. Premi Ctrl+F5. Il programma viene compilato ed eseguito nel riquadro **Terminale**, perché non c'è una finestra della console.
6. Premi F5 per farne il debug. Il debugger è realizzato appositamente per il browser e [sa fare meno](#what-does-not-work) di quello della versione desktop.

Chrome ed Edge riservano a sé alcune scorciatoie, come Ctrl+N, Ctrl+T e Ctrl+W. Per quei comandi usa i menu.

Un progetto WPF o Windows Forms si avvia allo stesso modo. La sua finestra o il suo form si apre nel designer, tranne un form in F#, e [il programma viene eseguito in una scheda propria](#run-a-wpf-program).

Per provare un pacchetto, scegli **Progetto > Gestisci pacchetti**. Per conservare il progetto, [copialo sul disco o eseguine il push](#where-your-files-are).

### Se stai imparando C# {#learn-csharp}

Puoi scrivere ed eseguire il tuo primo programma senza configurare un computer apposta. Non ti servono Visual Studio, Visual Studio Code, il .NET SDK né un account: apri la pagina, crea una **Console App** e premi Ctrl+F5. Completamento, segnalazioni di errore e un debugger con punti di interruzione ci sono fin dall'inizio. È utile anche su un computer su cui non puoi installare programmi, se ha Chrome o Edge.

Anche Visual Studio Code ha una versione web, ma è pensata per leggere e modificare. La sua [documentazione](https://code.visualstudio.com/docs/setup/vscode-web) dice che lì il terminale e il debugger non sono disponibili, e per eseguire codice consiglia l'applicazione desktop, GitHub Codespaces o un tunnel verso un altro computer. OpenDevelop compila, esegue e fa il debug del tuo programma nella pagina stessa, senza un computer dietro.

Prima di iniziare, sappi questo: la prima visita richiede [un download di grandi dimensioni](#what-you-need), e i tuoi programmi si trovano solo in questo browser finché non li [salvi altrove](#where-your-files-are).

## Provare un esempio {#try-a-sample}

1. Scegli **File > Apri > Progetto/soluzione**. La finestra si apre nella cartella `samples`.
2. Apri `Menu` e seleziona `Menu.csproj`. OpenDevelop chiede se consideri attendibile la cartella; scegli **Considera attendibile la cartella**.
3. Premi Ctrl+F5. Il programma viene compilato ed eseguito nel riquadro **Terminale**, dove ti chiede il nome.
4. Per farne il debug, imposta un punto di interruzione in `Program.cs` e premi F5. Vedi [Debug](debugging.md).

Gli altri esempi sono `FSharp`, `VisualBasic` e `Mouse`.

## Aprire un repository di GitHub {#open-a-repository}

### Dall'IDE {#from-the-ide}

1. Scegli **File > Apri repository GitHub**, oppure il pulsante nella Pagina iniziale.
2. [Accedi](#github-sign-in). La finestra elenca quindi i tuoi repository.
3. Selezionane uno, oppure inserisci `owner/name` o un indirizzo di github.com in **Repository**. Puoi scegliere un altro branch.
4. Scegli **Clona**. OpenDevelop clona il repository con i suoi sottomoduli e lo apre.

### Tramite un indirizzo {#by-an-address}

Metti il proprietario e il nome del repository dopo `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Apri quell'indirizzo in Chrome o Edge. Mentre l'IDE si carica, la pagina ti chiede di accedere a GitHub. Scegli **Accedi** e autorizza l'app **OpenDevelop Web** nella finestra che si apre. Vedi [Accedere a GitHub](#github-sign-in).
2. Il repository viene clonato con i suoi sottomoduli e la pagina mostra l'avanzamento. **Annulla** lo interrompe.
3. OpenDevelop chiede se consideri attendibile la cartella. Poi apre la soluzione. Se non ce n'è, apre un progetto o il README.

Il clone si trova in `/home/repos/<owner>/<repository>`, nel browser. Se apri di nuovo lo stesso indirizzo, OpenDevelop apre quel clone con le tue modifiche e non lo scarica di nuovo. Per ottenere i nuovi commit, usa `git pull`.

### Collegare il proprio repository {#link-to-your-repository}

Con un indirizzo di questo tipo nel tuo README, altri possono aprire il tuo progetto senza installare nulla. Copia questa riga e inserisci il proprietario e il nome del tuo repository:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- I visitatori devono usare Chrome o Edge su un computer e devono accedere a GitHub, anche per un repository pubblico. Scrivilo accanto al link.
- Apri prima tu il link e compila lì il progetto. [Non tutti i progetti funzionano](#project-types).

## Usare Git {#git}

[Modifiche Git e Git Workbench](git.md) funzionano come nella versione desktop: lì puoi aggiungere allo stage, eseguire il commit, confrontare file ed esaminare la cronologia. Puoi anche digitare comandi `git` nel riquadro **Terminale**. È [Git stesso](https://github.com/lextudio/web-git), versione 2.98, nella pagina. Prima del primo commit, di' a Git chi sei, usando il nome e l'indirizzo che i commit devono mostrare:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Poi, nella cartella del repository:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Funzionano anche branch, `merge`, `rebase`, `stash`, `tag`, `submodule` e i clone con `--depth`. Ciò che richiede un altro programma no: hook, SSH, Git LFS, un pager e un editor. Quindi indica il messaggio di un commit con `-m`.

Quando tu e qualcun altro avete fatto entrambi dei commit, `git pull` chiede come unirli. Usa `git pull --rebase` o `git pull --no-rebase`.

Per usare Git in un nuovo progetto, digita `git init` nella sua cartella. I nuovi progetti non hanno un `.gitignore`, quindi creane uno con le righe `bin/`, `obj/` e `.od/` prima del primo `git add .`.

- Funzionano solo i repository di github.com, tramite HTTPS. Un indirizzo SSH di GitHub viene usato come indirizzo HTTPS.
- In [una cartella del tuo computer](#open-a-folder-of-your-computer) Git non c'è, perché la sua `.git` resta fuori dalla pagina. Lì usa il Git del tuo computer.
- L'intero repository deve stare nella memoria del browser, e un singolo push può avere al massimo circa 100 MB.
- Un repository che si apre potrebbe comunque non compilarsi. Con un progetto Uno Platform, il ripristino dei pacchetti ha esaurito la memoria.

### Accedere a GitHub {#github-sign-in}

Tutto ciò che va a GitHub richiede l'accesso: clonare, anche un repository pubblico, `git pull` e `git push`. La pagina lo chiede quando serve, e accedi sulla pagina di GitHub stessa. Puoi anche accedere di tua iniziativa: scegli **Accedi** all'estremità destra della riga dei menu. Una tabella mostra che cosa funziona senza accesso e con l'accesso. In seguito, lì compaiono la tua immagine e il tuo nome, con un menu per gestire l'accesso ai repository e uscire.

**OpenDevelop Web** è una GitHub App, e il sito non conserva alcun account né password. L'accesso resta solo nella memoria della pagina. Termina quando chiudi o ricarichi la pagina, e al massimo dopo otto ore.

| Per fare questo | Serve |
|---|---|
| Clonare un repository pubblico | L'accesso |
| Clonare un repository privato | L'accesso e l'app installata per quel repository |
| Eseguire il push | L'accesso, l'app installata per quel repository e il diritto di scrivervi |

Quando l'app non è installata per un repository, scegli **Gestisci accesso ai repository** nel menu sotto il tuo nome. Anche il messaggio di errore di `git` contiene l'indirizzo. GitHub ti fa scegliere quali repository può usare l'app. Per modificare il repository di qualcun altro, prima creane un fork su GitHub e apri il tuo fork.

Non serve accedere per nuovi progetti, per cartelle del tuo computer, per i commit o per modificare, compilare, eseguire e fare il debug.

Gli sviluppatori hanno testato **Accedi** e **Apri repository GitHub** con un programma che fa le veci di GitHub, non ancora con GitHub stesso.

## Quali progetti funzionano {#project-types}

**File > Nuovo > Soluzione** propone tutti i tipi di questa tabella tranne gli ultimi due. Un nuovo programma o libreria console è per .NET 11, e un nuovo programma WPF per .NET 10 a meno che tu non scelga un altro **Framework**. Entrambi vengono eseguiti.

| Progetto | Modifica | Compilazione | Progettazione | Esecuzione | Debug |
|---|---|---|---|---|---|
| **Console App** in C#, Visual Basic o F# | Sì | Sì | | Sì, nel riquadro **Terminale** | Sì |
| **Class Library** in C#, Visual Basic o F# | Sì | Sì | | Da un programma che la usa | Da un programma console che la usa |
| **OpenAvalon WPF Application** in C# o Visual Basic | Sì | Sì | Sì | Sì, in [una scheda propria](#run-a-wpf-program) | [Sì](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** in F# | Sì | Sì | Non provata | Sì, in [una scheda propria](#run-a-wpf-program) | [Sì](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** in C# o Visual Basic | Sì | Sì | [Sì](#design-a-form) | Sì, in [una scheda propria](#run-a-wpf-program) | [Sì](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** in F# | Sì | Sì | No, scrivi il form nel codice | Sì, in [una scheda propria](#run-a-wpf-program) | [Sì](#debug-a-wpf-program) |
| Progetti di test (xUnit, NUnit, MSTest) | Sì | Sì | | No | No |
| ASP.NET Core e Node.js | Come testo | No | | No | No |

Puoi aprire progetti esistenti degli ultimi due tipi, ma per eseguirli usa la [versione desktop](installation.md).

## Progettare un form Windows Forms {#design-a-form}

Un nuovo progetto Windows Forms apre il suo form nel [designer](designers.md#windows-forms-programs), con il codice sorgente sotto. Trascina i controlli dal riquadro **Casella degli strumenti** sul form, modificali nel riquadro **Proprietà** e fai doppio clic su un pulsante per scriverne il gestore del clic.

- **Compila una volta un nuovo progetto.** Fino ad allora, una riga sotto il form può dire che il tipo `System.ComponentModel.Container` non è stato trovato. La compilazione la rimuove.
- Anche i controlli del tuo progetto compaiono nel form dopo una compilazione.

## Eseguire un programma WPF o Windows Forms {#run-a-wpf-program}

Premi Ctrl+F5, oppure scegli **Debug > Esegui senza debugger**. Il programma si apre in una nuova scheda del browser.

- Se non si apre alcuna scheda, il browser l'ha bloccata. Fai clic sul link **Show** con il nome del programma, che compare allora nella pagina dell'IDE.
- Tutte le finestre del programma sono in quell'unica scheda. Il programma termina quando chiudi la sua ultima finestra o la scheda.
- I file modificati dal programma tornano nell'IDE quando termina in questo modo. Se lo arresti dall'IDE, quelle modifiche vanno perse.
- Una scheda in background resta ferma, quindi un programma di cui non fai il debug attende mentre guardi l'IDE.
- Le finestre sono disegnate dalla versione di OpenAvalon della pagina, non dalla versione indicata dal tuo progetto.
- Per Windows Forms, la scheda è lo schermo: ogni form ha al suo interno una barra del titolo, e lì puoi spostarlo, ridimensionarlo, ingrandirlo e ridurlo a icona, ma non spostarlo fuori. Il trascinamento della selezione funziona all'interno del programma, non da o verso altre finestre.

### Fare il debug di un programma WPF o Windows Forms {#debug-a-wpf-program}

Premi F5. Il programma si apre in una finestra del browser propria, così puoi affiancarla all'IDE. Punti di interruzione, variabili locali ed esecuzione passo passo funzionano come in un programma console, e la finestra del programma non accetta input mentre il programma è fermo. Shift+F5 termina il programma e ne chiude la finestra.

**Debug > Interrompi** ferma un programma di questo tipo solo quando succede qualcosa nella sua finestra, ad esempio quando fai clic su un pulsante.

In un progetto F# per WPF, un errore nello XAML è solo nell'output della compilazione. Il riquadro **Elenco errori** dice soltanto che la compilazione non è riuscita.

## Aprire una cartella del computer {#open-a-folder-of-your-computer}

1. Scegli **File > Apri > Progetto/soluzione**, poi **Open a folder of this computer...**. Puoi anche trascinare la cartella sulla pagina.
2. Il browser chiede se la pagina può vedere e modificare i file. Consentilo.
3. La cartella è ora in `/folders`, con il proprio nome. Apri lì il tuo progetto.

Ciò che salvi va sul disco, e ciò che altri programmi modificano lì arriva nella pagina. Se un file è cambiato da entrambe le parti, OpenDevelop chiede quale conservare. Se elimini più di dieci file, chiede conferma prima di eliminarli sul disco.

- `bin`, `obj`, `.git` e `node_modules` non vengono scambiati. Quindi in una cartella di questo tipo [non c'è Git](#git).
- Una cartella può avere fino a 20.000 file e 1 GB. I file di oltre 100 MB vengono esclusi.
- Alla visita successiva, il browser può chiedere di nuovo l'autorizzazione.

## Dove si trovano i tuoi file {#where-your-files-are}

| File | Dove | Quando vanno persi |
|---|---|---|
| Una cartella del tuo computer che hai aperto | Sul tuo disco | Come con qualsiasi altro programma |
| Tutto il resto: nuovi progetti, cloni di repository, pacchetti, impostazioni | In questo browser, su questo computer, per questo indirizzo | Quando elimini i dati del browser per `ide.opendevelop.net`, o chiudi una finestra privata |

**Cancellare i dati del sito elimina i tuoi progetti e cloni, con tutti i commit di cui non hai eseguito il push.** Nulla è memorizzato su un nostro server, quindi nessuno può recuperarli, e un altro browser o computer non li mostra. Esegui il push dei commit con `git push`, oppure copia in tempo il progetto sul disco. Per spostare un progetto dal browser al disco, apri una cartella del computer e copia il progetto nel riquadro **Terminale**, ad esempio con `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Usa una sola scheda. Una seconda dice che OpenDevelop è aperto in un'altra scheda e non conserva le tue modifiche.

## Che cosa funziona {#what-works}

- Modificare C# e Visual Basic con completamento e segnalazioni di errore. F# ha solo i colori.
- Compilare, eseguire e fare il debug di programmi console in C#, Visual Basic e F#, con punti di interruzione condizionali, esecuzione passo passo, stack di chiamate, variabili ed eccezioni.
- Progettare finestre WPF di progetti che usano [OpenAvalon](../ui-framework/use-openavalon.md), ed [eseguire questi programmi e farne il debug](#run-a-wpf-program) in C#, Visual Basic e F#. Il designer non è stato provato con progetti F#.
- [Progettare form Windows Forms](#design-a-form) in C# e Visual Basic, ed [eseguire i programmi e farne il debug](#run-a-wpf-program) in C#, Visual Basic e F#, in progetti che usano OpenAvalon.
- [Clonare un repository di GitHub](#open-a-repository) e [usare Git](#git) nell'IDE e nel riquadro **Terminale**.
- Ripristinare pacchetti NuGet da nuget.org. Un'altra origine di pacchetti funziona solo se consente alle pagine web di leggerla (CORS).
- Esaminare gli assembly con il [decompilatore](assemblies.md). Per ottenere il codice, fai clic con il pulsante destro sulla cartella **Codice sorgente** dell'assembly e scegli **Scarica codice sorgente (.zip)**. Il file contiene tutti i file C#, ma nessun file di progetto e nessuna risorsa, quindi non puoi compilarlo così com'è.
- Usare il riquadro **Terminale** con un piccolo insieme di comandi, tra cui `dotnet build` e `dotnet run`. Digita `help` per vedere gli altri.

## Che cosa ha la versione desktop e manca a questa {#what-does-not-work}

- **Il tuo programma:** i programmi ASP.NET Core non vengono eseguiti. Un programma non può avviarne altri né aprire socket di rete. Non c'è `dotnet publish`: per pubblicare un programma, usa la versione desktop. I file C# senza progetto non vengono eseguiti.
- **Debugger:** niente Hot Reload, niente collegamento ai processi, niente dump di memoria, niente **Imposta istruzione successiva**, niente lambda nelle espressioni di controllo e niente ingresso in codice senza simboli, come .NET stesso.
- **Test:** il riquadro **Unit test** non li esegue.
- **Git:** l'unico server è [GitHub](#git), e non ci sono hook, SSH né Git LFS.
- **Strumenti:** niente Chat, C# e F# Interactive, strumenti Android e iOS o server di linguaggio per altri linguaggi. Non puoi installare componenti aggiuntivi.
- **SDK:** la pagina ha un solo .NET 11 SDK. Non puoi sceglierne un altro.

## File di progetto che interrogano il sistema {#msbuild}

Un progetto può avere condizioni sul sistema operativo e passaggi che avviano altri programmi. Nella versione web, MSBuild vede questo:

| Espressione | Valore |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, anche con `'Linux'` o `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Il separatore di directory è `/`. Qui non fare affidamento su `$(NETCoreSdkRuntimeIdentifier)`: il suo valore non dice nulla sul browser e può cambiare.

Quindi una condizione come `'$(OS)' != 'Windows_NT'` è vera, ma non ci sono shell né comandi di sistema. Un'attività `Exec`, o un'altra attività che avvia un programma come Git o npm, non riesce con l'errore MSB6003, che dice che non è stato possibile eseguire `sh`. Con `ContinueOnError="true"` è un avviso e la compilazione continua.

Per escludere un passaggio di questo tipo solo nella versione web, controlla il browser:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

Sul desktop, il passaggio viene eseguito come prima. Ho verificato i valori sopra, questa condizione e l'errore sul sito pubblico il 26 dicembre 2026, con il .NET SDK 11.0.101, e la condizione anche su macOS, dove il passaggio viene eseguito.

## Eseguire solo codice attendibile {#only-run-code-that-you-trust}

Un programma ottiene solo i file della soluzione aperta. Ma viene eseguito allo stesso indirizzo dell'IDE, e il codice al suo interno che usa le funzioni del browser può leggere e modificare tutto ciò che il browser conserva per quell'indirizzo: gli altri tuoi progetti lì e le impostazioni. Quindi esamina un progetto di qualcun altro prima di eseguirlo, come faresti sul desktop. Vedi [Perché OpenDevelop chiede se consideri attendibile una cartella](workspace-trust.md).

## Se si blocca {#if-it-stops}

- Quando OpenDevelop si arresta a causa di un errore, la pagina si riavvia da sola. Se succede due volte entro tre minuti, propone **Start again** e **Start with nothing open**.
- I file salvati vengono conservati. Anche il testo che non avevi salvato ritorna, pure dopo aver chiuso la scheda. Il testo che non è stato possibile recuperare si trova in una cartella `/home/unsaved-` con l'ora nel nome.
- Quando c'è una nuova versione del sito, la pagina lo dice. **Load it now** conserva i tuoi file.

## Usare un proprio server {#use-your-own-server}

Puoi [mettere la versione web sul tuo server](web-server.md), ad esempio per decidere tu quando cambia.

## Licenze e privacy {#licenses-and-privacy}

Vedi le [licenze](https://ide.opendevelop.net/licenses/) di tutto ciò che la pagina invia. Git ha una licenza propria, la GPL 2, e anche [il suo codice sorgente è pubblico](https://github.com/lextudio/web-git). Vedi inoltre la [pagina sulla privacy](../privacy.md#opendevelop-in-the-browser).

## Che cosa è stato provato {#what-was-tried}

Il 23 dicembre 2026 ho provato una build di sviluppo in Chrome su macOS: l'esempio, la compilazione, l'esecuzione e i punti di interruzione nei tre linguaggi, una cartella del computer, il decompilatore, l'aggiornamento di un pacchetto, i file salvati dopo un ricaricamento e la seconda scheda. Il 26 dicembre 2026 ho provato il sito pubblico su macOS, in un browser basato su Chromium che fa parte di un altro programma: l'esempio C# con un punto di interruzione ed esecuzione passo passo, un nuovo progetto console, comandi nel riquadro **Terminale** e un nuovo progetto WPF in C#. Ho modificato la sua finestra nello XAML, visto la modifica nel designer, eseguito il programma e fatto il debug con un punto di interruzione nel gestore del clic di un pulsante. I file erano ancora lì dopo un ricaricamento. Quel browser non può aprire cartelle del computer e non ha aperto da solo la scheda del programma, quindi non ho provato queste due cose sul sito pubblico.

Gli sviluppatori hanno anche eseguito e fatto il debug di un programma WPF in C# sul sito pubblico, in Ardia, un altro browser basato su Chromium. In F#, hanno eseguito e fatto il debug di un programma di questo tipo sul sito finito prima della pubblicazione. Non hanno fatto il debug di un programma WPF in Visual Basic. Il resto di questa pagina viene dal codice sorgente della versione web e dai suoi sviluppatori, i cui test automatici coprono anche il designer WPF e l'esecuzione di un programma WPF. Edge, Windows e Linux non sono stati provati. Il 27 dicembre 2026 ho provato la versione successiva sul sito pubblico nello stesso browser: un repository pubblico aperto tramite il suo indirizzo, `git status`, `git log` e `git pull`, che in quel momento non richiedevano l'accesso, `dotnet build` e `dotnet run`, e un nuovo progetto Windows Forms in C#, che si è compilato e ha mostrato il suo form. Più tardi quel giorno è stato attivato l'accesso a GitHub, e ho visto la pagina chiederlo. Non ho effettuato l'accesso.

La sera di quel giorno ho provato sul sito pubblico la versione con il designer di Windows Forms e con Git stesso: un nuovo progetto Windows Forms in C# e uno in Visual Basic, con un pulsante trascinato dal riquadro **Casella degli strumenti** e, in Visual Basic, il suo gestore del clic. In un nuovo repository nel browser ho provato commit, un tag, `git stash` e `git rebase` nel riquadro **Terminale**, un commit in **Modifiche Git** e **Git Workbench**. Non ho provato `git push`, i sottomoduli, le immagini in un form, i controlli del progetto in un form, il debug di un programma Windows Forms, il download del codice decompilato né un accesso completo: queste parti seguono il codice sorgente e i test degli sviluppatori. Hanno provato l'accesso e il push solo con un GitHub simulato.

Le dimensioni dello schermo provengono da un test degli sviluppatori del 28 dicembre 2026: un nuovo progetto WPF con tutti i riquadri aperti, sul sito pubblico in Ardia. Il designer di Windows Forms e un file C# autonomo non sono stati testati a dimensioni diverse.
