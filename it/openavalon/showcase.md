---
title: Vetrina di OpenAvalon
description: Applicazioni reali realizzate con OpenAvalon, la distribuzione open source di WPF e Windows Forms, come un IDE e un designer di flussi di lavoro.
---

# Vetrina di OpenAvalon

Queste applicazioni usano OpenAvalon. Entrambe sono nate come programmi WPF per Windows ed entrambe sono open source, quindi puoi leggere come hanno fatto.

| Applicazione | Che cos'è | Prima | Con OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | Un IDE per C# e .NET | SharpDevelop, per Windows | Windows, macOS e Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Un designer per flussi di lavoro | .NET Framework 4.5.2, per Windows | .NET 10, per Linux, macOS e Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/it/) è l'IDE che continua SharpDevelop, sviluppato da LeXtudio. SharpDevelop funzionava solo su Windows. Con OpenAvalon, lo stesso tipo di interfaccia WPF funziona su Windows, macOS e Linux: ancoraggio, editor di codice, designer, debugger, terminale e molte finestre degli strumenti.

![OpenDevelop con il suo designer WPF](../../manual/images/designer.png)

È anche il banco di prova più grande di OpenAvalon: [i suoi test avviano l'IDE vero e lo pilotano](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Funzionalità](../features/README.md) · [Codice sorgente](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) di Andrei Oros mostra come inserire un designer per Windows Workflow Foundation nella propria applicazione. L'originale del 2014 richiede .NET Framework e Windows. Nel dicembre 2026 il suo autore lo ha portato su .NET 10 e OpenAvalon, con [CoreWF](https://github.com/UiPath/CoreWF) come runtime dei flussi di lavoro.

![Rehosted Workflow Designer, fermo a un punto di interruzione in un diagramma di flusso](/openavalon/showcase/rehosted-workflow-designer.png)

*Immagine: Andrei Oros, dal repository del progetto, [licenza MIT](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Più di prima:** la nuova versione può fare il debug di un flusso di lavoro, con punti di interruzione, esecuzione passo passo e stack di chiamate. L'originale non poteva.
- **L'open source aiuta:** il designer di flussi di lavoro di Microsoft non è mai stato portato. Questo si basa sul designer dei [componenti aggiuntivi di OpenDevelop](https://github.com/lextudio/opendevelop-addins).
- **Dove funziona:** Linux, macOS e Windows, come dice il suo autore nella descrizione del progetto.

[Codice sorgente](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Che cosa è cambiato rispetto alla versione Windows](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Mostrare la propria applicazione {#show-your-application}

Usi OpenAvalon, o stai portando un programma su di esso? Sono benvenute le pull request che aggiungono altre applicazioni a questa pagina, anche per lavori non ancora finiti.

Modifica [questa pagina](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) nel [repository della documentazione](https://github.com/lextudio/opendevelop-docs) e indica:

- che cos'è l'applicazione, con un link
- su che cosa funzionava prima, e su quali sistemi l'hai provata con OpenAvalon
- che cosa non funziona ancora, se ne sei a conoscenza

Puoi aggiungere un'immagine che possiamo mostrare, in `public/openavalon/showcase/`. L'inglese è sufficiente; traduciamo noi il testo in cinese.

Se preferisci non fare una pull request, [apri un'issue](https://github.com/lextudio/openavalon/issues) con le stesse informazioni.

Per portare un tuo programma WPF, inizia da [Migrare un programma WPF o Windows Forms](../ui-framework/migrating.md).
