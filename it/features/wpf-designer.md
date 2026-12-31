---
title: 'Designer WPF per Windows, macOS e Linux'
description: Un designer visuale WPF gratuito e open source che funziona anche su macOS e Linux. Trascina i controlli, imposta proprietà ed eventi e mantieni uno XAML pulito.
---

# Designer WPF per Windows, macOS e Linux

OpenDevelop ha un designer visuale per le finestre WPF. L'immagine e lo XAML sono affiancati, e una modifica nel designer è una modifica nel file XAML.

![Una finestra WPF nel designer, con accanto il riquadro Casella degli strumenti](../../manual/images/designer-tools.png)

## Che cosa puoi fare {#what-you-can-do}

- Trascinare i controlli dal riquadro **Casella degli strumenti** sulla finestra.
- Digitare XAML e vedere il design [aggiornarsi mentre scrivi](../manual/designers.md#live-design).
- Selezionare un elemento nell'immagine o nella **Struttura** e modificarlo nel riquadro **Proprietà**.
- Aggiungere un gestore di eventi: il designer scrive l'attributo nello XAML e il metodo vuoto nel codice. Funziona in C#, Visual Basic e F#.
- Vedere una modifica in un programma in esecuzione con XAML Hot Reload.

[Designer visuali](../manual/designers.md) nel manuale riporta i passaggi.

## Quali progetti funzionano e dove {#which-projects-work-where}

| Il tuo progetto usa | Windows | macOS e Linux |
|---|---|---|
| Microsoft WPF | Disegnato da Microsoft WPF stesso | Non disegnato: Microsoft WPF funziona solo su Windows |
| [OpenAvalon](../ui-framework/README.md) | Sì | Sì |

OpenAvalon è un framework open source che esegue programmi WPF su tutti e tre i sistemi. Per molti programmi la modifica è la prima riga del file di progetto, e i file XAML e C# restano invariati. [Migrare un programma WPF](../ui-framework/migrating.md) lo mostra con un esempio ed elenca che cosa richiede più lavoro.

![La stessa finestra nella visualizzazione di progettazione su macOS dopo la modifica](../../ui-framework/images/wpf-after.png)

## Domande {#questions}

### Il designer è gratuito? {#is-the-designer-free}

Sì. OpenDevelop ha la licenza MIT, anche per il lavoro commerciale.

### Posso progettare una finestra WPF su un Mac? {#can-i-design-a-wpf-window-on-a-mac}

Sì, se il progetto usa OpenAvalon. [Il tuo primo programma OpenAvalon](../ui-framework/first-program.md) parte da zero.

Passo successivo: [installare OpenDevelop](../manual/installation.md).
