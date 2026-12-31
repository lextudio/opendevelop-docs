# Menu e barre degli strumenti

Puoi mostrare e nascondere le barre degli strumenti, crearne di tue e cambiare il contenuto dei menu e delle barre. È una novità di OpenDevelop 6.0.1. Vale per la versione desktop; le versioni web, Android e iPad non l'hanno.

## Aprire la finestra Personalizza {#open}

Ci sono tre modi:

- Scegli **Strumenti > Personalizza**.
- Fai clic con il pulsante destro su una barra degli strumenti o sulla riga dei menu e scegli **Personalizza**.
- Fai clic sulla freccia alla fine di una barra degli strumenti della finestra principale, scegli **Aggiungi o rimuovi pulsanti** e poi **Personalizza**.

Ogni modifica viene applicata subito, quindi non c'è **Annulla**. Chiudi la finestra con **Chiudi**.

## Mostrare, nascondere e aggiungere barre degli strumenti {#toolbars}

La scheda **Barre degli strumenti** elenca le barre. La casella di controllo di una barra la mostra o la nasconde.

- **Nuova** crea una barra degli strumenti tua.
- **Rinomina** ed **Elimina** sono per le tue barre.
- **Reimposta** ripristina una barra dell'IDE che hai modificato. Chiede prima conferma.

Le barre degli strumenti nei riquadri non sono in questo elenco e non le puoi modificare.

## Modificare menu e barre degli strumenti {#commands}

Nella scheda **Comandi**, scegli che cosa modificare: **Barra dei menu** con la barra dei menu o uno dei suoi sottomenu, oppure **Barra degli strumenti** con una barra. L'elenco mostra che cosa contiene.

| Pulsante | Che cosa fa |
|---|---|
| **Aggiungi comando** | Inserisce un comando davanti alla voce selezionata. Sceglilo da una categoria o cercalo. |
| **Elimina** | Toglie la voce selezionata. |
| **Sposta su**, **Sposta giù** | Sposta la voce selezionata. |
| **Inizia un gruppo** | Inserisce una linea di separazione davanti alla voce selezionata, oppure la toglie. |
| **Reimposta tutto** | Ripristina tutti i menu e le barre ed elimina le tue barre. Chiede prima conferma. |

Anche il tasto Canc toglie la voce selezionata, e Alt con la freccia su o giù la sposta.

Puoi aggiungere i comandi del menu principale, delle barre della finestra principale e delle finestre degli strumenti. I comandi dei menu contestuali non sono proposti.

Un comando che togli da un menu o da una barra mantiene la sua scorciatoia da tastiera. Per cambiare le scorciatoie, scegli **Tastiera**, che apre **Strumenti > Opzioni > Tastiera**. Vedi [Scorciatoie da tastiera](shortcuts.md).

## Pulsanti di una barra degli strumenti {#add-or-remove-buttons}

Per modificare velocemente una barra, fai clic sulla freccia alla sua estremità e scegli **Aggiungi o rimuovi pulsanti**. Un segno di spunta mostra che cosa c'è nella barra. L'elenco resta aperto, così puoi modificare più pulsanti.

## Spostare una barra degli strumenti {#move}

Trascina una barra per la maniglia alla sua estremità sinistra. Puoi metterla ovunque in una riga, anche per prima, oppure in una riga a sé.

## Se è tutto nascosto {#get-back}

Fai clic con il pulsante destro sulla riga della barra dei menu e scegli **Personalizza**. Funziona anche quando tutte le barre sono nascoste e tutti i menu sono vuoti.

## Dove vengono conservate le modifiche {#where}

Le tue modifiche si trovano nel file `CommandBars.xml` nella [cartella delle impostazioni](windows.md#where-layouts-are-stored). Contiene solo ciò che è diverso dall'IDE originale, così una versione successiva può aggiungere i propri comandi.
