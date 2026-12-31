---
title: 'Editor delle proprietà per WPF e Windows Forms su Windows, macOS e Linux'
description: Imposta tipi di carattere, colori, sfumature, dimensioni e margini nell'IDE gratuito OpenDevelop senza digitare i valori a mano, per le finestre WPF e i form Windows Forms.
---

# Editor delle proprietà per WPF e Windows Forms

Il riquadro **Proprietà** di OpenDevelop mostra che cosa puoi modificare nell'elemento selezionato in un design. Dalla versione 6.0.0, caratteri, colori e layout vi hanno editor propri. Hanno lo stesso aspetto per una finestra WPF e per un form Windows Forms.

## Che cosa puoi fare {#what-you-can-do}

- **Carattere:** scegli la famiglia, la dimensione e gli stili [in un unico posto](../manual/designers.md#font-area).
- **Colore:** scegli un colore, o digitane i numeri, [sotto la proprietà](../manual/designers.md#brush-area). Il design lo mostra subito.
- **Sfumatura:** dai a un elemento WPF un pennello con più colori e spostali in una barra.
- **Dimensioni e posizione:** digita entrambi i numeri [su una sola riga](../manual/designers.md#layout-area). WPF ha pulsanti per l'allineamento invece di una posizione.
- **Margine e spaziatura interna:** usa una casella per ogni lato, oppure digita `8,4` in una sola casella per impostarli tutti e quattro.
- **Eventi:** digita il nome di un gestore accanto a un evento e il designer [scrive il metodo](../manual/designers.md#event-names).

Un **Annulla** annulla una modifica.

## Che cosa succede al tuo codice {#what-becomes-of-your-code}

Il riquadro non ha un formato proprio. Una modifica in una finestra WPF è un attributo o un elemento nello XAML. Una modifica in un form è una riga in `InitializeComponent`, come questa per un colore con un nome:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Da sapere {#good-to-know}

- In questo editor Windows Forms non ha sfumature né immagini, perché i suoi colori sono colori semplici.
- Per WPF e Windows Forms di Microsoft, la visualizzazione di progettazione funziona solo su Windows. Su macOS e Linux, il progetto richiede [OpenAvalon](../ui-framework/migrating.md).
- Ho provato questi editor su macOS con Apple silicon, con una versione di prova della 6.0.0. Il manuale dice [che cosa è stato provato e che cosa no](../manual/designers.md#brush-area).

Vedi anche il [designer WPF](wpf-designer.md) e il [designer Windows Forms](windows-forms-designer.md). Passo successivo: [installare OpenDevelop](../manual/installation.md).
