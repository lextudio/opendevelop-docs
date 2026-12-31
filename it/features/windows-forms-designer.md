---
title: 'Designer Windows Forms per Windows, macOS e Linux'
description: Un designer visuale Windows Forms gratuito e open source che funziona anche su macOS e Linux. Trascina i controlli su un form e mantieni il codice nel file Designer.cs.
---

# Designer Windows Forms per Windows, macOS e Linux

OpenDevelop ha un designer visuale per Windows Forms. Legge e scrive il file `.Designer.cs` del form, quindi non ha un formato proprio.

![Un form nel designer con un nuovo pulsante selezionato e le sue proprietà](../../manual/images/designer-properties.png)

## Che cosa puoi fare {#what-you-can-do}

- Trascinare i controlli dal riquadro **Casella degli strumenti** su un form.
- Modificarli nel riquadro **Proprietà**; ogni modifica diventa una riga di codice in `InitializeComponent`.
- Aggiungere gestori di eventi dall'elenco degli eventi.
- Impostare il carattere, la sua dimensione e i suoi stili in un unico posto.
- Scegliere un'immagine dalle risorse del progetto. Il form la mostra senza compilare.
- Spostare e incollare controlli tra contenitori e form.
- Impostare il testo che un `ToolTip` o un `ErrorProvider` assegna a un controllo.

[Designer visuali](../manual/designers.md#windows-forms) nel manuale riporta i passaggi e dice che cosa è stato provato su quale sistema.

## Su macOS e Linux {#on-macos-and-linux}

Windows Forms di Microsoft funziona solo su Windows. Su macOS e Linux il designer richiede un progetto che usa OpenAvalon, un framework open source che vi esegue Windows Forms. Per molti programmi basta una riga nel file di progetto. Vedi [Migrare un programma Windows Forms](../ui-framework/migrating.md#windows-forms), che elenca anche che cosa richiede più lavoro.

![Il form del programma di esempio nella visualizzazione di progettazione su macOS](../../ui-framework/images/winforms-after.png)

## Da sapere {#good-to-know}

Una modifica tocca solo le proprie istruzioni, nell'ordine in cui le scrive Visual Studio. Esegui il commit del tuo lavoro prima di provarlo su un form esistente.

Passo successivo: [installare OpenDevelop](../manual/installation.md).
