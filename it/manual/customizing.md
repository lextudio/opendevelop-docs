# Menu e barre degli strumenti

Puoi mostrare e nascondere le barre degli strumenti, crearne di tue e cambiare il contenuto dei menu, delle barre e dei menu di scelta rapida. È una novità di OpenDevelop 6.0.1. Vale per la versione desktop; le versioni web, Android e iPad non l'hanno.

## Aprire la finestra Personalizza {#open}

Ci sono tre modi:

- Scegli **Strumenti > Personalizza**.
- Fai clic con il pulsante destro su una barra degli strumenti o sulla riga dei menu e scegli **Personalizza**.
- Fai clic sulla freccia alla fine di una barra degli strumenti della finestra principale, scegli **Aggiungi o rimuovi pulsanti** e poi **Personalizza**.

Con la tastiera, premi Alt per passare alla barra dei menu, poi Shift+F10 o il tasto del menu di scelta rapida. Si apre l'elenco delle barre degli strumenti.

Ogni modifica viene applicata subito, quindi non c'è **Annulla**. Chiudi la finestra con **Chiudi**.

## Mostrare, nascondere e aggiungere barre degli strumenti {#toolbars}

La scheda **Barre degli strumenti** elenca le barre. La casella di controllo di una barra la mostra o la nasconde.

- **Nuova** crea una barra degli strumenti tua.
- **Rinomina** ed **Elimina** sono per le tue barre.
- **Reimposta** ripristina una barra dell'IDE che hai modificato. Chiede prima conferma.

Le barre degli strumenti nei riquadri non sono in questo elenco e non le puoi modificare.

## Modificare menu e barre degli strumenti {#commands}

Nella scheda **Comandi**, scegli che cosa modificare: **Barra dei menu** con la barra dei menu o uno dei suoi sottomenu, **Barra degli strumenti** con una barra, oppure **Menu di scelta rapida** con un menu di scelta rapida. L'elenco mostra che cosa contiene.

| Pulsante | Che cosa fa |
|---|---|
| **Aggiungi comando** | Inserisce un comando davanti alla voce selezionata. Sceglilo da una categoria o cercalo. |
| **Elimina** | Toglie la voce selezionata. |
| **Sposta su**, **Sposta giù** | Sposta la voce selezionata. |
| **Inizia un gruppo** | Inserisce una linea di separazione davanti alla voce selezionata, oppure la toglie. |
| **Modifica selezione** | Cambia il nome o l'aspetto della voce selezionata. Vedi [sotto](#modify). |
| **Reimposta tutto** | Ripristina tutti i menu e le barre ed elimina le tue barre. Chiede prima conferma. |

Anche il tasto Canc toglie la voce selezionata, e Alt con la freccia su o giù la sposta.

Puoi aggiungere i comandi del menu principale, delle barre della finestra principale e delle finestre degli strumenti. Un comando che esiste solo in un menu di scelta rapida può essere aggiunto solo a quel menu.

Un sottomenu o un elenco che togli torna solo con **Reimposta tutto**.

Un comando che togli da un menu o da una barra mantiene la sua scorciatoia da tastiera. Per cambiare le scorciatoie, scegli **Tastiera**, che apre **Strumenti > Opzioni > Tastiera**. Vedi [Scorciatoie da tastiera](shortcuts.md).

### Menu di scelta rapida {#context-menus}

L'elenco dei menu di scelta rapida contiene quelli dell'editor di testo, delle schede dei documenti, dei tipi di voci nel riquadro **Progetti**, del riquadro **Output**, dell'**Elenco errori** e di altri riquadri, con i relativi sottomenu. Puoi aggiungere, rimuovere, spostare e raggruppare le voci come nella barra dei menu. I menu di scelta rapida del riquadro **Thread**, delle descrizioni comandi del debugger e della finestra di progettazione di Windows Forms non sono nell'elenco.

Un'altra finestra dell'IDE già aperta mostra una modifica dopo un riavvio, oppure dopo che vi cambi di nuovo qualcosa.

### Nomi e aspetto {#modify}

Seleziona una voce e premi **Modifica selezione**:

- **Nome...** dà un altro nome alla voce. Una `&` nel nome indica la lettera che è il suo tasto di scelta.
- **Stile predefinito**, **Solo testo (sempre)**, **Solo testo (nei menu)** e **Immagine e testo** scelgono che cosa viene mostrato. Un menu ha solo un nome.
- **Reimposta** ripristina il nome e l'aspetto.

Non puoi cambiare l'immagine di una voce.

## Pulsanti di una barra degli strumenti {#add-or-remove-buttons}

Per modificare velocemente una barra, fai clic sulla freccia alla sua estremità e scegli **Aggiungi o rimuovi pulsanti**. Un segno di spunta mostra che cosa c'è nella barra. L'elenco resta aperto, così puoi modificare più pulsanti.

## Spostare una barra degli strumenti {#move}

Trascina una barra per la maniglia alla sua estremità sinistra. Puoi metterla ovunque in una riga, anche per prima, oppure in una riga a sé.

## Se è tutto nascosto {#get-back}

Fai clic con il pulsante destro sulla riga della barra dei menu e scegli **Personalizza**. Funziona anche quando tutte le barre sono nascoste e tutti i menu sono vuoti.

## Dove vengono conservate le modifiche {#where}

Le tue modifiche si trovano nel file `CommandBars.xml` nella [cartella delle impostazioni](windows.md#where-layouts-are-stored). Contiene solo ciò che è diverso dall'IDE originale, così una versione successiva può aggiungere i propri comandi.
