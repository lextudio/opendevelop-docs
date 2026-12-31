# Framework dell'interfaccia utente

OpenAvalon porta il modello di programmazione WPF che conosci su desktop, dispositivi mobili e browser. OpenDevelop stesso usa OpenAvalon per eseguire il suo IDE basato su WPF su Windows, macOS e Linux. I pacchetti OpenAvalon sono versioni preliminari; testa la tua applicazione su ogni destinazione prima di pianificare una release.

[Esplora OpenAvalon](/it/openavalon/) per scoprire che cosa offre su ogni piattaforma.

## Inizia da qui {#start-here}

1. [Il tuo primo programma OpenAvalon](first-program.md): crea un piccolo programma ed eseguilo sul tuo sistema.
2. [Migrare un programma WPF o Windows Forms](migrating.md): modifica un progetto esistente un passo alla volta.
3. [OpenAvalon](openavalon.md): che cosa offre, tra cui compilazione dello XAML, host per dispositivi mobili e browser, accessibilità e stampa.
4. [Usare i pacchetti OpenAvalon](use-openavalon.md): aggiungi l'origine dei pacchetti e attiva il generatore di codice sorgente XAML.

## Di che cosa è composto {#what-it-is-made-of}

OpenAvalon esegue programmi WPF e programmi Windows Forms su Windows, macOS e Linux, e programmi WPF su iOS, Android e nel browser, in WebAssembly. Un programma può usare WPF, Windows Forms o entrambi. Il motore grafico sottostante disegna con Metal, Vulkan o Direct3D 12, e nel browser con WebGPU. Di norma non scegli tu le parti: le porta `OpenAvalon.Sdk`.

OpenAvalon è mantenuto da LeXtudio, come OpenDevelop. Il suo codice proprio usa la [licenza MIT](https://github.com/lextudio/openavalon/blob/main/LICENSE); le [note sui componenti di terze parti](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) elencano i progetti inclusi e le relative licenze.

## Da dove viene {#where-it-comes-from}

OpenAvalon riunisce il codice di tre progetti open source di Wiesław Šoltés: LibreWPF, LibreWinForms e ProGPU. Hanno licenza MIT e ne siamo grati. LeXtudio aggiunge il proprio lavoro di progettazione e le proprie patch, integra il nuovo lavoro di questi progetti, offre loro le proprie modifiche e pubblica pacchetti adatti gli uni agli altri.

## Confronto con WPF e Windows Forms di Microsoft {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Sistemi | Windows | Windows, macOS e Linux |
| Stato | Prodotto supportato | Versione preliminare |
| Parte del .NET SDK | Sì | No, il file di progetto indica il pacchetto `OpenAvalon.Sdk` |
| Stampa e accessibilità | Sì | Variano in base alla distribuzione e alla piattaforma; vedi [OpenAvalon](openavalon.md) |

OpenDevelop funziona con entrambi. Per un nuovo progetto, valuta di iniziare con `OpenAvalon.Sdk`, anche quando il programma è destinato anzitutto a Windows: funziona al meglio con OpenDevelop. I modelli di progetto sono inclusi, la vista di progettazione funziona su Windows, macOS e Linux, e in seguito il programma può essere eseguito sugli altri sistemi. [Il tuo primo programma OpenAvalon](first-program.md) mostra come iniziare.

Scegli la versione di Microsoft se ti serve un prodotto supportato anziché una versione preliminare. La vista di progettazione di un progetto che la usa è disponibile solo su Windows.

## Ottenere aiuto {#getting-help}

Domande, idee e segnalazioni di bug sono benvenute come [issue GitHub in OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), che riguardino l'IDE o OpenAvalon. Includi la versione del pacchetto, il sistema operativo e l'architettura e un piccolo programma che riproduca il problema.
