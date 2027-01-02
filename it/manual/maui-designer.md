# Designer .NET MAUI

Il designer .NET MAUI mostra una pagina MAUI come un'immagine che puoi modificare, su macOS, Windows e Linux.

> **Nuovo e in anteprima.** Il componente aggiuntivo fa parte della release `v6.0.2` di [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funziona con OpenDevelop 6.0.0 e versioni successive. Installalo da **Gestione componenti aggiuntivi**, come descritto in [Componenti aggiuntivi extra](extra-addins.md). I programmi che disegnano le pagine sono programmi separati sotto GPL 3.0; il pacchetto indica dove si trova il loro codice sorgente.

## Che cosa serve {#what-you-need}

- **macOS:** nient'altro.
- **Windows:** il [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 o versione successiva.

Senza il Windows App Runtime o GTK puoi modificare lo XAML di una pagina, ma questa non viene disegnata.

## Progettare una pagina {#design-a-page}

Apri il file `.xaml` di una pagina MAUI e scegli la visualizzazione **Progettazione**.

- Fai clic su un elemento per selezionarlo. Il riquadro **Proprietà** e la **Struttura** lo seguono.
- Trascina un elemento dalla **Casella degli strumenti** nella pagina.
- Trascina un elemento per spostarlo. Trascina un quadratino per cambiarne le dimensioni. In un layout a stack, lo spostamento cambia l'ordine.
- Elimina, taglia, copia, incolla e annulla funzionano con i tasti e con il menu di scelta rapida.
- Fai doppio clic su un testo per modificarlo sul posto.
- L'elenco sopra l'immagine contiene le dimensioni di un telefono, un tablet e un desktop, e i temi chiaro e scuro.

Ogni modifica viene scritta nello XAML della pagina.

## Problemi noti {#known-issues}

- Con l'immagine e lo XAML affiancati, lo XAML mostra una modifica solo dopo che vi hai fatto clic. La modifica non va persa.
- Lo XAML di MAUI non ha il completamento.
- Le anteprime nell'emulatore Android e nel simulatore iOS non sono incluse.
- Su due schermi con scala diversa, l'immagine può apparire sfocata su uno di essi.

## Che cosa è stato provato {#what-was-tried}

Gli sviluppatori hanno installato il componente aggiuntivo con Gestione componenti aggiuntivi in OpenDevelop 6.0.2 su Ubuntu (ARM64). La pagina è stata disegnata con GTK, un pulsante è stato selezionato, il suo testo modificato e il file salvato. Su Windows hanno usato il mouse per selezionare, spostare e ridimensionare un pulsante, e per annullare, con una build realizzata poco prima della release. Su macOS hanno provato una build precedente in OpenDevelop 6.0.1. Io non ho provato questo componente aggiuntivo.
