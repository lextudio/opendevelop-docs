---
title: 'Decompilatore e debugger .NET gratuito per Windows, macOS e Linux'
description: Apri una DLL o un pacchetto NuGet come progetto C# di sola lettura, orientati tra i suoi tipi e fai il debug del codice decompilato con i punti di interruzione. Gratuito e open source.
---

# Decompilare e fare il debug di una libreria .NET

Apri una libreria compilata in OpenDevelop e diventa un progetto C# di sola lettura accanto ai tuoi. La leggi con lo stesso editor, la esplori con gli stessi comandi di ricerca e ti ci fermi con lo stesso debugger. Il decompilatore è il motore di [ILSpy](https://github.com/icsharpcode/ILSpy).

![Il programma è fermo a un punto di interruzione nel codice decompilato di Newtonsoft.Json, con i suoi tipi a sinistra e le variabili in basso](../../features/images/decompiled-debugging.jpg)

Questa pagina riguarda la versione 6.0.0 e successive.

## Aprire una DLL come progetto {#open}

Scegli **File > Apri > Assembly** e seleziona un `.dll`, un `.exe` o un pacchetto NuGet. Non serve una soluzione, e non c'è nulla da esportare o configurare. L'assembly compare nel riquadro **Progetti**.

Vi vedi i suoi spazi dei nomi, tipi e membri, con i tipi di base e derivati di ciascun tipo. Fai doppio clic su uno per aprirne il codice.

I passaggi sono in [Leggere un assembly senza il suo codice sorgente](../manual/assemblies.md).

## Fare il debug di codice di cui non hai il sorgente {#debug}

Quando il programma si ferma, apri un frame di una libreria nella finestra **Stack di chiamate**. OpenDevelop decompila la libreria e mostra l'istruzione in esecuzione. Da lì funziona come nel tuo codice:

- Imposta punti di interruzione nel file decompilato. Vengono raggiunti di nuovo la volta successiva che avvii il programma.
- Esegui le istruzioni passo passo.
- Esamina le variabili locali.

Se il debugger trova i simboli e il codice sorgente originali della libreria, mostra invece quelli. [Fare il debug di codice senza sorgente](../manual/debugging.md#decompiled-code) spiega come, e che cosa fare quando non si apre alcun codice.

## Usare il resto dell'IDE {#in-the-ide}

- **Vai alla definizione** su un tipo di una libreria ne apre il codice.
- **Trova riferimenti** porta dal tuo codice a un assembly aperto, e viceversa.
- **Analizza** mostra dove viene usato un tipo o un membro.
- **Mostra IL** apre l'IL, anche con le istruzioni C# intercalate alle istruzioni IL.
- **Salva come progetto C#** scrive il codice in una cartella.

Ci sono anche la ricerca, le tabelle dei metadati, le risorse e il confronto di due assembly del decompilatore. Se conosci ILSpy, vedi [Usare OpenDevelop al posto di ILSpy](../manual/ilspy.md).

## Da sapere {#good-to-know}

- Il codice è ricavato dal file compilato. Può apparire diverso dal sorgente originale, e un progetto salvato potrebbe non compilarsi senza modifiche.
- La prima volta che ne fai il debug, una libreria grande richiede tempo. La libreria principale di .NET ha richiesto da 20 a 25 secondi sul mio computer.
- I programmi per .NET Framework si possono leggere, ma non se ne può fare il debug.

L'ho provato su macOS e Linux, soprattutto tramite l'automazione dell'IDE, e gli sviluppatori hanno provato il debug su Windows. Le pagine del manuale dicono che cosa non è stato provato.

Passo successivo: [installare OpenDevelop](../manual/installation.md).
