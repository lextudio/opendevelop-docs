# OpenAvalon

[OpenAvalon](/it/openavalon/) è una distribuzione open source di WPF e Windows Forms, mantenuta da LeXtudio. Porta un modello di programmazione familiare su desktop, dispositivi mobili e browser. OpenDevelop usa OpenAvalon, e altre applicazioni possono usarlo senza OpenDevelop. I pacchetti sono versioni preliminari e la compatibilità dipende dall'applicazione e dalla piattaforma.

OpenAvalon riunisce il codice di tre progetti open source di Wiesław Šoltés, LibreWPF, LibreWinForms e ProGPU, e aggiunge il nostro lavoro di progettazione e le nostre patch. Siamo grati per questi progetti: integriamo il loro nuovo lavoro e offriamo loro le nostre modifiche. I pacchetti si chiamano `OpenAvalon.*` e sono adatti gli uni agli altri, quindi il tuo programma fa riferimento solo a essi.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Esegui un programma WPF o Windows Forms su ogni sistema](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Come viene disegnato il testo {#how-text-is-drawn}

Layout e posizioni dei glifi provengono dal motore grafico di OpenAvalon, quindi le righe vanno a capo negli stessi punti in ogni modalità. Cambiano solo i pixel dei glifi. Possono provenire dal rasterizzatore del sistema, e allora somigliano al testo degli altri programmi su quel sistema, oppure da quello di OpenAvalon (ProGPU), e allora hanno lo stesso aspetto su ogni sistema.

Su Windows, questo riguarda le finestre disegnate dal renderer di OpenAvalon, che è una modalità da attivare esplicitamente. Lì le normali finestre WPF usano il renderer di WPF.

| Sistema | Modalità | Adatta per | Limiti | Come ottenerla |
|---|---|---|---|---|
| Windows | **ClearType**, tramite DirectWrite: rosso, verde e blu sono coperti separatamente | Il testo più nitido sui normali schermi LCD al 100 %, e ciò che i programmi WPF mostrano di norma | Richiede una finestra opaca. Quando il testo viene ingrandito, anche negli screenshot, si vedono bordi colorati | Predefinita se ClearType è attivo in Windows; `UseClearType` = `true` |
| Windows | **Scala di grigi**, tramite DirectWrite: una copertura per ogni pixel | Nessun bordo colorato. Corretta anche su finestre trasparenti e in livelli memorizzati nella cache. L'aspetto di WinUI | Un po' più morbida di ClearType al 100 % | Predefinita se ClearType è disattivato in Windows; `UseClearType` = `false` |
| macOS | **Core Text**, con smussatura dei caratteri: una copertura per ogni pixel | Simile ai programmi Mac nativi, con aste un po' più pesanti. Nessun bordo colorato. Gestisce i tipi di carattere variabili | Ha un aspetto diverso dallo stesso programma su altri sistemi | `UseNativeGlyphRasterization` = `true` |
| Linux, 64 bit | **FreeType**, senza hinting, aste leggermente rinforzate | Simile agli altri programmi Linux | Richiede `libfreetype.so.6`. I tipi di carattere variabili sono disegnati da OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Tutti | **Quella propria di OpenAvalon** | Lo stesso aspetto su ogni sistema | Ha un aspetto diverso dagli altri programmi del sistema | Predefinita su macOS e Linux; su Windows `UseNativeGlyphRasterization` = `false`. Finora l'unica modalità su iPad, Android e nel browser |

Quale scegliere:

- **Non impostare nulla su Windows** per un normale programma desktop. Lì **scegli la scala di grigi** per le finestre trasparenti o quando realizzi immagini del programma.
- **Attiva il rasterizzatore di sistema** per macOS e Linux quando il programma deve avere l'aspetto degli altri su quel sistema. OpenDevelop lo fa su entrambi; su macOS, **Disegna il testo alla maniera di macOS** nelle sue opzioni lo disattiva.
- **Scegli quella propria di OpenAvalon** quando deve avere lo stesso aspetto ovunque.

### Impostare la modalità {#set-the-text-mode}

Nel file di progetto:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Oppure nel codice, con la classe `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` si imposta negli stessi due modi. La modifica si vede quando la finestra viene ridisegnata.

### Quando subentra un'altra modalità {#when-another-mode-takes-over}

- Dove ClearType non può funzionare, il testo viene disegnato in scala di grigi. `UseClearType` non cambia nulla al di fuori di Windows, e il testo che lì richiede ClearType è disegnato da OpenAvalon stesso.
- OpenAvalon disegna i glifi che il rasterizzatore di sistema non disegna: il testo ruotato su Windows e, su macOS e Linux, i glifi a colori e le dimensioni inferiori a 6 o superiori a 48 pixel fisici.
- `TextOptions.TextRenderingMode` su un elemento prevale sulle impostazioni.
- La variabile d'ambiente `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` disattiva il rasterizzatore di sistema su ogni sistema. Usala per confrontare.

Su Windows, gli sviluppatori hanno confrontato le modalità con DirectWrite, con il tipo di carattere Inter da 12 a 24 pixel, su una scala da 0 a 255: ClearType differisce al massimo di 4, la scala di grigi al massimo di 2 e il disegno proprio di OpenAvalon in media da 13 a 36.

Questa sezione descrive OpenAvalon 12.0.0-preview.242. Ho compilato un programma con entrambe le impostazioni su macOS, ma non ho confrontato le modalità su ogni sistema. La disponibilità dei tipi di carattere e i metodi di input variano in base alla piattaforma. Per le impostazioni del testo di OpenDevelop, vedi [Tipi di carattere, colori e temi](/it/manual/appearance#editor-font).

## WPF e Windows Forms in un unico programma {#wpf-and-windows-forms-in-one-program}

Un programma può usare entrambi i framework, e il repository ne contiene un esempio (`WpfWinFormsHello`). Condividono parte dello stack sottostante, ma non ancora tutto:

| Livello | Stato |
|---|---|
| Testo e rendering | Condivisi: entrambi i framework disegnano tramite `OpenAvalon.Rendering` e `OpenAvalon.Text` (tipi di carattere, shaping, rasterizzazione dei glifi, testo formattato) |
| Metodo di input e finestre di dialogo dei file | Condivisi: una sola copia del codice serve WPF e Windows Forms |
| WebView2 | Condiviso: i controlli WPF e Windows Forms si basano sullo stesso nucleo WebView2 |
| Accessibilità su macOS | Condivisa: un solo ponte verso le API di accessibilità native serve entrambi |
| Assembly di runtime | Condivisi: una sola copia di `System.Private.Windows.Core` e Accessibility |
| Appunti e trascinamento della selezione con altri programmi | Condivisi da 12.0.0-preview.225. Su Windows, WPF mantiene il proprio codice per gli appunti |
| Finestre e popup, monitor, finestre di messaggio, del colore e del tipo di carattere | Non ancora condivise: ogni framework ha le proprie |
| `WindowsFormsHost` (Windows Forms dentro WPF) | Funziona su macOS e Linux (arm64, Wayland e X11). Su Windows il form ospitato compare nella finestra WPF; input, stato attivo e ridimensionamento al suo interno non sono stati verificati |

Ho letto questo nella matrice di supporto del repository e non ho eseguito gli esempi per questa pagina. "Il testo formattato è condiviso" è la progettazione dello stack di testo; non l'ho verificato separatamente.

## Usato ogni giorno da un programma di grandi dimensioni {#used-every-day-by-a-large-program}

OpenDevelop è un grande programma WPF: un IDE con ancoraggio, un editor di codice, designer, un terminale, un debugger e molte finestre degli strumenti. Funziona su OpenAvalon su Windows, macOS e Linux, e i suoi test avviano l'IDE vero e lo pilotano: vengono eseguiti su Windows e Linux nell'integrazione continua, e su macOS sul Mac dello sviluppatore. Un problema di layout, input, testo, popup o finestre si manifesta quindi prima in OpenDevelop e viene risolto in OpenAvalon. È un uso più intenso di quello che ricevono gli esempi di un framework. Non sostituisce il test del tuo programma su ogni destinazione.

## Che cosa offre OpenAvalon {#what-openavalon-provides}

Oltre a eseguire programmi WPF e Windows Forms sul desktop, OpenAvalon offre:

| Funzionalità | Che cosa ti dà | Stato |
|---|---|---|
| Generatore di codice sorgente XAML | Compila lo XAML in codice, con percorsi di binding tipizzati quando viene fornito un tipo di dati | Eseguito su Windows, macOS, Linux, iOS e Android |
| Allo stesso modo C#, Visual Basic e F# | L'SDK fornisce a tutti e tre il codice di avvio. Il generatore di codice sorgente XAML supporta Visual Basic con lo stesso generatore, che scrive Visual Basic, e F# con uno strumento MSBuild. La via di F# non ha espressioni C# né Hot Reload | Gli esempi per F#, e per Visual Basic con il generatore e con XAML compilato (BAML), aprono la loro finestra su macOS, Windows e Linux (x64 e ARM64). Che disegnino correttamente è stato verificato solo su macOS |
| NativeAOT | XAML compilato con pubblicazione nativa per i percorsi applicativi supportati | Un prototipo su macOS con Apple silicon; su iOS, un'app è stata compilata in anticipo ed eseguita sul simulatore e su un iPad; altrove è prevista. Non tutte le funzionalità di WPF funzionano con trimming o AOT |
| Dispositivi mobili | Head iOS e Android che eseguono un'applicazione condivisa | Le esecuzioni sono state fatte sul simulatore iOS e sull'emulatore Android, quindi i telefoni sono in anteprima. Il frame pacing su un dispositivo Android e una build firmata per lo store non sono stati provati |
| Browser | Un head per il browser: la stessa vista WPF su un canvas WebGPU in WebAssembly, su .NET 11, con Mono AOT per la pubblicazione. Input, appunti, tocco, cursore del mouse e metodi di input (tramite TextCore) vengono inoltrati dalla pagina | Un'anteprima. L'head non ha accessibilità, visualizzazione web, stampa, finestre di dialogo dei file né Windows Forms. Provato in Chromium e Safari su macOS e in Safari su un iPhone (primo frame dopo circa 12 secondi con Mono AOT e Brotli). Richiede il workload `wasm-tools` e un browser con WebGPU ed exnref di WebAssembly (Chrome 137 o successivo). Non provati: Firefox, un vero telefono Android e un desktop Linux con GPU. Un browser non ha tipi di carattere di sistema, quindi un'applicazione per cinese, giapponese o coreano distribuisce il proprio tipo di carattere |
| Contenuti web | Il controllo `WebBrowser`, con la visualizzazione web del sistema | Funziona su macOS, iOS e Android; non su Linux. Non ha `Document`, e la sua pagina sta sopra tutto il resto che WPF disegna nella finestra |
| WebView2 | L'API WebView2 negli spazi dei nomi di Microsoft, come `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) sopra la visualizzazione web del sistema. È un sottoinsieme dell'API di Microsoft (37 dei 127 tipi del nucleo), quindi il codice si compila senza modifiche solo quando usa quel sottoinsieme. `WebBrowser` di WPF e Windows Forms si basa su di essa | Da preview.199 in poi: macOS, il simulatore iOS, l'emulatore Android e Windows (x64 e ARM64), con cookie, oggetti host, autorizzazioni, download e nuove finestre. Su Windows l'esempio WPF ha superato 40 controlli su 42; i due non superati riguardano i download, che sono inclusi ma non verificati completamente. Il controllo Windows Forms non è stato provato su Windows. Non esiste un back-end per Linux né per il browser |
| Appunti e trascinamento della selezione | Testo, HTML, RTF, immagini, file e formati propri, scambiati con altri programmi, per WPF e Windows Forms | Da 12.0.0-preview.225, su Windows, macOS e Linux. I trascinamenti da e verso altri programmi non funzionano sui telefoni e nel browser. Le [note di OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) elencano i limiti. Provato su Windows, con un programma WPF e uno Windows Forms: incollare un'immagine dallo Strumento di cattura e rilasciare un file da Esplora file. Gli altri formati, il trascinamento fuori da un programma, macOS e Linux non sono stati provati |
| Stampa in WPF | CUPS su macOS e Linux, la schermata di stampa del sistema su iOS e Android | Eseguita su quei sistemi. Windows Forms stampa solo su Windows |
| Accessibilità | Ponti di piattaforma dai peer di automazione WPF alle API di accessibilità native | Parziale su Windows, macOS, iOS e Android, e assente su Linux e nel browser. Nessun lettore dello schermo l'ha ancora qualificata. Testa con le tecnologie assistive che supporti |
| `WindowsFormsHost` | Ospitare Windows Forms all'interno di WPF | Funziona su macOS e Linux (arm64). Su Windows il form ospitato compare; input, stato attivo e ridimensionamento non sono stati verificati |

Per gli esempi attuali e le relative configurazioni testate, vedi il [repository di OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples).

## Ottenere i pacchetti {#get-the-packages}

[Usare i pacchetti OpenAvalon](use-openavalon.md) spiega l'origine dei pacchetti, la versione dell'SDK e il generatore di codice sorgente XAML.

## Segnalare un problema {#report-a-problem}

Apri un'issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Includi la versione del pacchetto, il sistema operativo e l'architettura e un piccolo programma che riproduca il problema.
