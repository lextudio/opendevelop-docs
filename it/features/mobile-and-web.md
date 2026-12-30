---
title: 'OpenDevelop nel browser, sui tablet Android e su iPad'
description: Prova l'IDE gratuito OpenDevelop in Chrome o Edge, senza installare nulla. Le versioni per tablet Android e iPad arriveranno presto. Che cosa può fare ciascuna versione e che cosa manca.
---

# Nel browser, sui tablet Android e su iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop funziona anche **in una pagina web**: su [ide.opendevelop.net](https://ide.opendevelop.net/) trovi un'anteprima della prossima versione. Le versioni per i **tablet Android** e per l'**iPad** arriveranno presto. Tutte sono il vero IDE e non una copia ridotta: lo stesso ambiente di lavoro, lo stesso editor e lo stesso servizio C# del desktop, disegnati da [OpenAvalon](/openavalon/).

::: info Le versioni per Android e iPad non sono ancora disponibili
Oggi non è possibile scaricarle e non c'è ancora una data. Questa pagina descrive che cosa fanno le build di sviluppo. Il contenuto può cambiare prima della prima versione pubblica.
:::

## In breve {#at-a-glance}

| | Desktop | Browser | Tablet Android | iPad |
|---|---|---|---|---|
| Stato | Disponibile: [installalo](../manual/installation.md) | Anteprima: [aprila](https://ide.opendevelop.net/) | In arrivo | In arrivo |
| Requisiti | Windows, macOS su Apple silicon o Ubuntu, con .NET 11 | Chrome o Edge su un computer | Un tablet ARM64 con Android 11 o versione successiva | iPadOS 17 o versione successiva |
| Modificare codice C# con completamento e segnalazione degli errori | Sì, anche Visual Basic | Sì, anche Visual Basic | Sì | Sì |
| Compilare e ripristinare i pacchetti NuGet | Sì | Sì | Sì | Sì |
| Designer WPF | Sì | Sì | Sì | No |
| Designer Windows Forms | Sì | Sì | No | No |
| Eseguire programmi console, WPF e Windows Forms e farne il debug | Sì | Sì | Sì | Sì |
| Eseguire programmi ASP.NET Core e farne il debug | [Sì](../../manual/web-projects.md) | No | Sì | Sì |
| Hot Reload | [Sì](../manual/debugging.md#change-code-while-it-runs) | No | No | No |
| Unit test | [Sì](../../manual/unit-testing.md) | No | xUnit.net v3 e MSTest | No |
| Pubblicare un programma | [Sì](../../manual/publishing.md) | No | Non provato | Non provato |
| Git | Sì, con il Git del computer e qualsiasi server | Sì, Git stesso, con i repository di GitHub | Sì, Git stesso | Sì, un Git che fa parte dell'app |
| Chat con agenti di programmazione | [Sì](../../manual/chat.md) | No | No | No |
| Terminale | Sì, con la shell del sistema | Sì, con un piccolo insieme di comandi | Sì, con la shell di Android | Sì, con un piccolo insieme di comandi |

## Nel browser {#in-the-browser}

Apri [ide.opendevelop.net](https://ide.opendevelop.net/) e l'IDE è pronto. Non c'è nulla da installare, nemmeno .NET: la pagina include un .NET SDK.

- **Prova un'idea in qualsiasi momento** in un nuovo progetto: un programma console, una finestra WPF, un form Windows Forms o una libreria, in C#, Visual Basic o F#. Non servono [né accesso né preparativi](../../manual/web.md#make-a-project).
- **Impara C# senza configurare un computer.** Chi comincia può [scrivere, eseguire ed esaminare con il debugger un primo programma](../../manual/web.md#learn-csharp) senza Visual Studio, senza Visual Studio Code e senza .NET SDK.
- **È open source,** come tutto OpenDevelop, con la licenza MIT. Chiunque può ottenere [il codice](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), modificarlo e gestirne una propria copia.
- **Funziona nella pagina, non su un server.** L'IDE, i compilatori e il tuo programma sono WebAssembly nella sandbox di Chrome o Edge. Il server invia i file e, quando usi Git, inoltra a GitHub le richieste di Git. [Non memorizza nulla](../../manual/web.md#open-source). I pacchetti NuGet arrivano direttamente da nuget.org.
- **È fatto per l'intero lavoro su un programma:** creazione, modifica, progettazione, compilazione, esecuzione e debug.
- **Apri un repository di GitHub dal suo indirizzo:** `https://ide.opendevelop.net/open/<owner>/<repository>` lo clona e ne apre la soluzione. Esegui il commit e il push delle modifiche con Git. Git richiede [l'accesso a GitHub](../../manual/web.md#github-sign-in); tutto il resto funziona senza accesso.
- **Compila ed esegui programmi console e fanne il debug** in C#, Visual Basic e F#. Funzionano i punti di interruzione con condizioni, l'esecuzione passo passo, lo stack delle chiamate, le variabili e le eccezioni.
- **Apri una cartella del computer.** Le modifiche passano in entrambe le direzioni. I file che non tieni in una cartella di questo tipo restano nel browser, anche dopo la chiusura della pagina, finché non cancelli i dati del sito.
- **Progetta finestre WPF e Windows Forms** dei progetti che usano [OpenAvalon](/openavalon/), ed esegui il programma e fanne il debug in una scheda o finestra separata.

Che cosa manca: Chat, Hot Reload, `dotnet publish` e l'esecuzione di programmi ASP.NET Core. I file F# hanno i colori ma non il completamento. Firefox e Safari non sono supportati. La prima visita comporta un download di grandi dimensioni, e l'SDK segue quando apri un progetto; il browser conserva entrambi per la visita successiva.

[OpenDevelop nel browser](../../manual/web.md), nel manuale, spiega come iniziare, quali progetti può eseguire e dove si trovano i tuoi file. Per decidere tu quando la versione cambia, [metti la versione web sul tuo server](../../manual/web-server.md).

## Su un tablet Android {#on-an-android-tablet}

- **Modifica e compila** progetti C# direttamente sul tablet, con i pacchetti NuGet. La compilazione non richiede né un computer né un server.
- **Progetta finestre WPF** con il tocco: trascina un controllo dalla casella degli strumenti, spostalo e modificane le proprietà.
- **Esegui programmi** console, WPF, Windows Forms e ASP.NET Core e unit test di xUnit.net v3 e MSTest, e fanne il debug. Un programma con finestre copre l'IDE mentre è in esecuzione.
- **Usa Git stesso**, nell'IDE e nel terminale.
- **Usa il terminale**, con una riga di tasti come Esc, Tab e Ctrl che mancano nella tastiera su schermo.

Mancano il designer Windows Forms, i progetti F#, Hot Reload, Chat, C# Interactive e F# Interactive.

Questa sezione riguarda l'IDE su un tablet. Per creare app **per** Android con l'IDE desktop, vedi [App Android e iOS](../../features/mobile.md).

## Su iPad {#on-the-ipad}

- **Modifica, compila ed esegui** programmi console, WPF, Windows Forms e ASP.NET Core direttamente sull'iPad. I pacchetti NuGet funzionano e la compilazione non richiede né un computer né un server.
- **Fanne il debug** con punti di interruzione, esecuzione passo passo, stack delle chiamate e variabili. Un programma con finestre si apre in una finestra propria accanto all'IDE.
- **Usa Git** nell'IDE e nel terminale. Fa parte dell'app.
- **Apri cartelle dell'app File** e modifica lì i file.
- **Modifica XAML** con il completamento.

Su un iPad tutto deve funzionare in una sola app. Perciò non ci sono designer, progetti F#, unit test, Hot Reload e Chat, e non puoi installare componenti aggiuntivi.

## Che cosa è stato provato {#what-was-tried}

Le build di sviluppo per Android sono state eseguite in un emulatore, non ancora su un tablet reale, e quelle per iPad su un solo iPad con iPadOS 17. Questi sono i risultati degli sviluppatori; per questa pagina non ho usato le due versioni. Ho provato il sito pubblico della versione web su un Mac con Apple silicon, in un browser basato su Chromium: ho compilato ed eseguito programmi console e WPF in C#, ne ho fatto il debug, e ho progettato un form in C# e uno in Visual Basic.
