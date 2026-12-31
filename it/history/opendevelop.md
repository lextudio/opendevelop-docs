# OpenDevelop, dal 2026

## La ripartenza {#the-restart}

LeXtudio ha creato un fork di SharpDevelop il 3 luglio 2026. Il primo commit, di Lex Li nello stesso giorno, ha portato i primi progetti a .NET 11 e ha iniziato a rimuovere Windows Forms. Il fork conserva l'intera cronologia git, quindi il lavoro del team di SharpDevelop vi è ancora visibile.

Anche la numerazione delle versioni prosegue: la prima release di OpenDevelop è stata la 5.2, dopo SharpDevelop 5.1.

OpenDevelop è la continuazione di SharpDevelop, non di MonoDevelop. La linea di MonoDevelop prosegue separatamente in dotdevelop; vedi [MonoDevelop, una linea separata](sharpdevelop.md#monodevelop-a-separate-line).

Le difficoltà di tenere in vita quella linea sono iniziate prima della ripartenza del 2026. Microsoft ha concluso lo sviluppo del suo repository pubblico di MonoDevelop nel gennaio 2020, e la community lo ha continuato come dotdevelop. In seguito Microsoft ha annunciato nel 2023 il ritiro di Visual Studio per Mac; il supporto è terminato nel 2024 ([annuncio di Microsoft](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Sono stati eventi distinti, ma hanno lasciato agli sviluppatori che facevano affidamento su quella famiglia di strumenti una strada sempre più stretta. Lex Li ha lavorato a dotdevelop prima di tornare alla base di codice di SharpDevelop. La sua [modernizzazione a GTK][gtk3] è rimasta incompiuta, e la dipendenza da Mono rendeva anche più difficile aggiornare MSBuild. Il debugger era un altro vincolo: Microsoft limitava la licenza di vsdbg a prodotti specifici, quindi nel 2019 collegò a MonoDevelop netcoredbg, il progetto open source di Samsung ([il suo resoconto](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [spiegazione della licenza](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop e Project Roma {#unodevelop-and-project-roma}

Due esperimenti precedenti di LeXtudio usavano [Uno Platform](https://platform.uno) invece di WPF. Quando iniziarono, non esisteva un WPF open source per macOS e Linux:

- [Project Roma][roma] era un browser di assembly e decompilatore costruito su ILSpy e Uno Platform, per Windows e macOS. È stato archiviato il 13 agosto 2026 ed è contrassegnato come sostituito da OpenDevelop. La sua icona è ora l'icona di [OpenDecompile](../tools/opendecompile.md).
- [UnoDevelop][unodevelop] era un porting di SharpDevelop su Uno Platform, avviato nel luglio 2026. Usava anche codice con licenza MIT di MonoDevelop (T4 e le estensioni NuGet) e di XAML Studio. È stato archiviato il 30 agosto 2026.

Wiesław Šoltés ha annunciato LibreWPF il 4 luglio 2026 ([annuncio][librewpf-announce]). Grazie a esso, l'interfaccia utente WPF di SharpDevelop poteva restare, quindi OpenDevelop ha portato SharpDevelop su LibreWPF, e per alcune settimane i due progetti sono andati avanti affiancati. Il [registro di sincronizzazione][unosync] di UnoDevelop ha la regola "Move UI-free services and contracts into OpenDevelop first, then link them back into UnoDevelop". È così che in OpenDevelop sono arrivati i servizi che trovano ed eseguono gli unit test con Microsoft.Testing.Platform, e allo stesso modo sono stati condivisi altri servizi senza interfaccia utente. Quel lavoro è rimasto in OpenDevelop quando UnoDevelop è terminato.

## Diventare multipiattaforma {#becoming-cross-platform}

SharpDevelop era un programma per Windows, perché WPF funziona solo lì. OpenDevelop funziona su macOS e Linux con [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) e [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms), che portano WPF e Windows Forms su quei sistemi; vedi [Framework UI](../ui-framework/README.md).

LibreWPF e LibreWinForms sono progetti di Wiesław Šoltés. LibreWPF mantiene la parte gestita di WPF, come layout, controlli, binding e XAML, e sostituisce il rendering solo per Windows con [ProGPU][progpu], che disegna con WebGPU ([README di LibreWPF][librewpf-arch]). Le prime versioni avevano molti difetti che un IDE incontra subito. Nel luglio 2026 Lex Li ha segnalato, tra gli altri, sottomenu che non si aprivano su macOS ([#1][lw1]), icone mancanti ([#12][lw12]), finestre ancorabili ([#26][lw26]) e lo stato attivo delle finestre ([#43][lw43]). LeXtudio ha corretto questi difetti nel proprio branch e ha proposto le correzioni upstream; Wiesław Šoltés ha integrato, ad esempio, una correzione del ridimensionamento delle linee in ProGPU il 12 agosto 2026 ([#86][pg86]) e il fallback dei caratteri per cinese, giapponese e coreano su macOS in LibreWPF l'11 ottobre 2026 ([#262][lw262]). Nell'agosto 2026 Lex Li ha avviato [OpenAvalon][openavalon] presso LeXtudio. Coordina i sorgenti di LibreWPF, LibreWinForms e ProGPU e pubblica un insieme di pacchetti OpenAvalon con versioni allineate usato da OpenDevelop. Le modifiche nel branch di OpenAvalon non fanno parte di LibreWPF upstream.

Altre parti sono state sostituite con gli strumenti che il mondo .NET usa oggi:

- Roslyn invece di NRefactory, per comprendere C# e Visual Basic;
- Microsoft.Testing.Platform invece dei vecchi test runner;
- SharpDbg, tramite il Debug Adapter Protocol, invece del vecchio debugger;
- designer che vengono eseguiti in processi propri, in modo che un guasto in uno non blocchi l'IDE.

Anche MonoDevelop era passato da NRefactory a Roslyn dopo che Microsoft aveva reso open source Roslyn (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, capitolo 16; in cinese).

[SharpDbg][sharpdbg] è un debugger .NET open source per Windows, macOS e Linux di Matt Parker, scritto interamente in C#. È stato avviato nel dicembre 2025 per il suo IDE, SharpIDE, e mostra le variabili con `DebuggerDisplay` e `DebuggerTypeProxy`. OpenDevelop usa il [fork](https://github.com/lextudio/sharpdbg) di LeXtudio con modifiche proprie. La prima modifica di LeXtudio, che avvia il programma di cui fare il debug, è stata integrata in SharpDbg il 25 gennaio 2026 ([#6][sd6]); Matt Parker ne ha implementate diverse successive direttamente sul branch principale ([un esempio][sd65]).

SharpIDE e lo SharpDbg originale restano progetti separati. Il fork di SharpDbg di LeXtudio ha aggiunto funzionalità per OpenDevelop, tra cui il debug su dispositivi mobili e il debug misto gestito/nativo. I rispettivi manutentori scelgono le proprie priorità; il [repository upstream](https://github.com/MattParkerDev/sharpdbg) e il [fork](https://github.com/lextudio/sharpdbg) mantengono cronologie separate.

Il decompilatore è il motore di ILSpy, opera del team di ILSpy, nato come parte del team di SharpDevelop.

Alcune parti provengono da MonoDevelop, il progetto che a suo tempo era partito da SharpDevelop. Il README nomina MonoDevelop e Visual Studio per Mac tra i progetti su cui si basa OpenDevelop ([README][readme]), e le [note sui componenti di terze parti][notices] indicano ogni pacchetto con la relativa licenza. L'API dell'editor di Visual Studio, che Xamarin aveva portato anche in Visual Studio per Mac (*.NET 传奇*, volume 1, capitolo 16), è compilata dai sorgenti di Microsoft con licenza MIT; una [nota tecnica][editor-gap] elenca che cosa manca ancora. Le finestre ancorabili usano [AvalonDock][avalondock], creato da Adolfo Marinucci, in un fork mantenuto separatamente.

## Una piattaforma aperta più ampia {#a-broader-open-platform}

Mantenere il workbench WPF è stato solo l'inizio. OpenAvalon ora pubblica un `OpenAvalon.Sdk` e pacchetti in anteprima corrispondenti, e aggiunge un generatore di codice sorgente XAML facoltativo. Tra i suoi esempi c'è un'applicazione Native AOT per macOS ARM64. Il progetto documenta sia i risultati sia le funzionalità che restano fuori da quel sottoinsieme AOT ([README di OpenAvalon][openavalon]).

OpenDevelop riutilizza lavoro di MonoDevelop, come i componenti T4, e si basa su progetti Microsoft aperti: Roslyn, l'API dell'editor di Visual Studio e il [sistema di progetto .NET con gli shim CPS](https://github.com/lextudio/cps-shims). Collega i debugger tramite il Debug Adapter Protocol. Il suo [server di linguaggio HTML](../manual/html-intellisense.md) facoltativo proviene dalla famiglia di VS Code e si installa separatamente. Sono progetti distinti, con autori, versioni e licenze propri, non un'affermazione che tutto Visual Studio sia open source. Insieme al workbench di SharpDevelop, hanno dato al progetto una base molto più ampia di quella del solo porting del vecchio IDE ([note sui componenti di terze parti][notices]; [lavoro sull'API dell'editor][editor-gap]).

Il lavoro è andato oltre il desktop. Come documentato a dicembre 2026, OpenDevelop ha un'[anteprima per il browser Chromium](../features/mobile-and-web.md), mentre le build dell'IDE per iPad e tablet Android sono in fase di sviluppo. È una cosa diversa dall'usare l'IDE desktop per compilare app *per* iOS e Android e farne il debug ([sviluppo per dispositivi mobili](../features/mobile.md)). Lo sviluppo ha portato anche C# e XAML Hot Reload e il [debug misto gestito/nativo](../manual/debugging.md#native-code); quest'ultimo è documentato per Windows x64 e in quella modalità disabilita Hot Reload. Hot Reload dipende dalla destinazione e dalla configurazione; l'anteprima per il browser non lo supporta. Le versioni per tablet e browser hanno propri limiti di rilascio e di test, riportati nelle pagine collegate.

Lex Li guida anche l'evoluzione di OpenAvalon, mantenendo il fork di LibreWPF e coordinando le release insieme a OpenDevelop. Ciò permette di modificare insieme l'IDE e la sua base UI. Per Li è una scelta di apertura: gli sviluppatori dovrebbero poter esaminare, adattare e mantenere i livelli da cui dipendono i loro strumenti. A suo parere, questo offre all'ecosistema di OpenDevelop più libertà e flessibilità rispetto all'affidarsi all'ecosistema commerciale di Avalonia. Avalonia stessa ha licenza MIT, mentre il suo ecosistema comprende strumenti commerciali; i singoli prodotti hanno licenze proprie. La risposta di OpenDevelop è riunire un IDE, un debugger e una base UI aperti, assumendosi la responsabilità della loro manutenzione continua.

La combinazione colma una lacuna di lunga data nell'ecosistema .NET. Componenti open source esistevano prima di OpenDevelop: [netcoredbg](https://github.com/Samsung/netcoredbg) di Samsung forniva un debugger .NET, e progetti come MonoDevelop e dotdevelop portavano avanti la linea degli IDE. Ma costruire e mantenere un IDE .NET completo, moderno e multipiattaforma, con un debugger e una base UI ispezionabili, restava difficile, e il debugger di Microsoft è, come detto sopra, solo per prodotti specifici. SharpDbg e OpenDevelop si basano su quel lavoro precedente e insieme contribuiscono a colmare la lacuna: uno fornisce un debugger che può evolvere in modo indipendente, l'altro lo porta in un IDE accanto all'editor, al sistema di progetto e ai designer.

Anche il ritmo di netcoredbg è diventato una preoccupazione. Secondo la valutazione di Lex Li il suo sviluppo era rallentato; quando alla fine del 2026 sono state controllate le cronologie dei branch predefiniti, l'ultimo commit elencato di netcoredbg era datato 19 giugno, mentre quello di SharpDbg era datato 15 dicembre ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Quelle date descrivono i commit pubblici a quel momento, non le ragioni della differenza né la dichiarazione che uno dei due progetti sia terminato. Il fork di SharpDbg di LeXtudio ha proseguito separatamente per supportare OpenDevelop.

Quell'apertura risponde a un'esigenza concreta. A un team che dipende da un IDE non basta poterlo eseguire: quando una piattaforma cambia o un difetto blocca il lavoro, serve un modo per capire il problema e mantenere lo strumento utilizzabile. Con OpenDevelop e le sue basi aperte, gli sviluppatori possono esaminare il codice, proporre una correzione o mantenere le proprie modifiche secondo le licenze applicabili. Il lavoro richiede comunque persone e test, e un manutentore upstream non è obbligato ad accettare ogni contributo. Ma la possibilità di agire fa parte del valore dello strumento, non è una funzionalità in più.

Visual Studio, Rider e C# Dev Kit hanno condizioni di prodotto proprie; C# Dev Kit è separato dal codice sorgente open source di VS Code e dall'estensione C# di Microsoft ([domande frequenti su C# Dev Kit](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop esiste perché un IDE .NET mantenibile apertamente, sostenuto da un debugger e una base UI aperti, resta un'esigenza per lo sviluppo desktop, mobile e nel browser.

## Release {#releases}

| Versione | Data | Principali novità |
|---|---|---|
| 5.2 | 13 agosto 2026 | macOS e Linux, Roslyn, la nuova piattaforma di test, integrazione di ILSpy |
| 5.3 | 21 agosto 2026 | HTML, CSS, JavaScript e TypeScript; designer in processi propri; l'API dell'editor di Visual Studio |
| 5.4 | 28 agosto 2026 | Un SDK per componenti aggiuntivi; designer per MewUI e GTK 4 |
| 5.5 | 2 settembre 2026 | Build sperimentali per Windows |
| 5.6 | 17 ottobre 2026 | Miglioramenti ai designer, un parser XAML migliore per WPF |
| 5.7 | 30 ottobre 2026 | Un terminale integrato; pacchetti Linux per x64 e ARM64 |
| 5.8 | 12 novembre 2026 | Profili di avvio, debug di app Android e iOS, Gestione dispositivi, una nuova finestra NuGet |
| 5.9 | 15 novembre 2026 | Funziona su .NET 11; gli aggiornamenti successivi hanno aggiunto Razor, `.editorconfig` e i caratteri OpenMono |
| 6.0 | Dicembre 2026 | Una nuova [API per le estensioni](../extensibility/README.md); l'API per componenti aggiuntivi ereditata da SharpDevelop è deprecata |

La [pagina delle release](https://github.com/lextudio/OpenDevelop/releases) riporta le note di ogni release.

La 6.0 ha cambiato il modo in cui OpenDevelop usa ILSpy: un assembly si apre come progetto di sola lettura nel riquadro **Progetti**, e puoi impostare punti di interruzione nel codice decompilato ([note di rilascio][rc10] di una release candidate). Queste note ne elencano anche i limiti. Richiede il runtime .NET 11, e un progetto .NET 10 richiede un .NET 10 SDK scelto nelle opzioni. Su Linux "there can be many issues". Un progetto salvato da un assembly .NET Standard decompilato può richiedere modifiche manuali prima di compilarsi. Il riquadro **Progetti** elenca gli spazi dei nomi, i tipi e i membri dell'assembly ([Leggere un assembly senza il suo codice sorgente](../manual/assemblies.md)). Il README dice che OpenDevelop "is not yet a complete replacement for Visual Studio or Rider" ([README][readme]).

## Persone e strumenti {#people-and-tools}

Lex Li ha avviato OpenDevelop presso LeXtudio, ma la maggior parte di ciò su cui si basa è opera di altri: il team di SharpDevelop, gli sviluppatori di MonoDevelop e Visual Studio per Mac, il team di ILSpy, Wiesław Šoltés per LibreWPF, LibreWinForms e ProGPU, Matt Parker per SharpDbg e il team di Roslyn. Ogni progetto mantiene la propria licenza e i propri manutentori.

Il lavoro si avvale di strumenti di programmazione basati su IA. Lo sviluppo è sostenuto da Anthropic tramite il programma Claude for Open Source ([README][readme]), e alcuni commit indicano Claude come coautore, come una correzione di ProGPU che ha fatto rispondere ai clic le schede a scomparsa automatica ruotate di AvalonDock ([commit][pg-claude]). Una riga del genere mostra che uno strumento ha aiutato; non mostra chi ha scritto ogni riga. Gli strumenti rendono più rapido leggere codice sconosciuto e provare modifiche; sono le persone a decidere la direzione e a rivedere e testare il risultato.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
