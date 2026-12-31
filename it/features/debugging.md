---
title: 'Debugger C# e .NET gratuito e open source in un IDE'
description: Fai il debug dei programmi .NET su Windows, macOS e Linux con punti di interruzione condizionali, messaggi di log, collegamento a un processo, codice sorgente decompilato e più programmi insieme.
---

# Fare il debug dei programmi .NET

OpenDevelop fa il debug dei programmi .NET su Windows, macOS e Linux. Il suo debugger è [SharpDbg](https://github.com/MattParkerDev/sharpdbg), un progetto open source di Matt Parker scritto in C#. OpenDevelop usa [un fork](https://github.com/lextudio/sharpdbg) con modifiche proprie.

![Un programma fermo a un punto di interruzione, con le sue variabili](../../manual/images/debugging.png)

## Che cosa puoi fare {#what-you-can-do}

- Fermarti su una riga, solo a una certa condizione o dopo un numero di passaggi. Un punto di interruzione può anche scrivere un messaggio senza fermarsi.
- Eseguire passo passo, eseguire fino al cursore e impostare la riga successiva da eseguire.
- Esaminare variabili, espressioni di controllo, stack di chiamate e thread, e valutare un'espressione.
- Collegarti a un programma .NET già in esecuzione.
- Aprire il codice sorgente decompilato quando una libreria non ha simboli.
- Avviare con i profili di `launchSettings.json`.

## Trovare lo strumento giusto {#jobs}

| Se vuoi | Usa |
|---|---|
| Vedere i valori mentre leggi il codice | Il programma è in pausa: compaiono dopo le righe che li usano, e un valore cambiato ha un altro colore |
| Fermarti solo quando conta | Un punto di interruzione con una condizione, un conteggio dei passaggi o in attesa di un altro punto di interruzione |
| Guardare dentro una libreria senza il suo codice sorgente | [Codice decompilato](decompiler.md), con punti di interruzione |
| Seguire un programma già in esecuzione | **Debug > Collega al processo** |
| Fare il debug di un client e del suo server | [Più progetti di avvio](../manual/several-projects.md) |
| Scoprire perché un programma si è arrestato in modo anomalo | **Debug > Debug di un dump di memoria** |
| Fare il debug di un solo file | [File C# senza progetto](csharp-scripts.md) |
| Fare il debug su un telefono | [App Android e iOS](mobile.md) |

Le prime due, il dump di memoria e il codice decompilato richiedono la versione 6.0.0 o successiva.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Novità della 6.0.0 {#new-in-6-0-0}

Ho provato la maggior parte di queste funzionalità su versioni di prova della 6.0.0 su macOS. [Debug](../manual/debugging.md#more-debugger-windows) dice che cosa ha funzionato e che cosa no. Su Linux è verificato solo il debug di base.

- Fare il debug di più programmi insieme, ad esempio [più progetti di avvio](../manual/several-projects.md).
- Fermarsi nel codice di una pagina Blazor WebAssembly, in un browser Chromium.
- Fare il debug dei servizi di un'app [Aspire](../manual/aspire.md), con il componente aggiuntivo Aspire.

- Altre finestre del debugger: Auto, Attività, Stack in parallelo, Espressioni di controllo in parallelo, Memoria, Registri, Disassembly, Controllo immediato ed Esplora analisi dello stack.
- La Struttura ad albero visuale attiva di un programma WPF in esecuzione.
- Modificare un valore durante il debug, nelle finestre delle variabili e nella descrizione comando.
- Punti di interruzione di funzione, temporanei e dipendenti, gruppi di punti di interruzione, snapshot point, Esegui istruzione specifica, Run to Click e Forza esecuzione fino al cursore.
- Collegarsi di nuovo all'ultimo programma con Ricollega al processo.
- Una scheda dell'eccezione sotto la riga, PerfTips, suggerimenti dati bloccati e visualizzatori per JSON e immagini.
- I simboli e il codice sorgente originali di una libreria, prima del decompilatore.
- Aprire un dump di memoria da **Debug > Debug di un dump di memoria**.
- [Fare il debug di codice senza sorgente](../manual/debugging.md#decompiled-code): impostare punti di interruzione ed eseguire passo passo in una libreria decompilata.

I comandi e le scorciatoie sono in [Debug](../manual/debugging.md) nel manuale.

## Non supportato {#not-supported}

I programmi per .NET Framework.
