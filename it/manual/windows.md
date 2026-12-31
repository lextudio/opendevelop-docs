# Finestre, riquadri e layout

La finestra dell'IDE è composta da **riquadri** attorno all'editor. Il riquadro Progetti, il riquadro Proprietà e il riquadro Output sono riquadri. Un **layout** è una loro disposizione.

Alcune parti di questa pagina derivano dalla lettura del codice sorgente di OpenDevelop e non sono state provate nell'IDE. Quelle parti lo dicono.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Scopri OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Mostrare e nascondere un riquadro {#show-and-hide-a-pad}

Il menu **Visualizza** elenca i riquadri: Strumenti, Struttura, Errori, Elenco attività, Output, Proprietà (F4), Progetti, Console di Gestione pacchetti e Anteprima del designer WPF. La voce **Strumenti** sottostante ne contiene altri: Risultati della ricerca, Segnalibri, Visualizzazione definizione, Unit test e Query XPath. La voce **Debug** contiene i riquadri per il debug: Punti di interruzione, Stack di chiamate, Console, Moduli caricati, Variabili locali, Thread ed Espressioni di controllo. Anche **Terminale**, [C# Interactive e F# Interactive](interactive.md) sono nel menu Visualizza.

Un riquadro non aperto non compare nella finestra. Scegli la sua voce nel menu Visualizza per mostrarlo. Il pulsante di chiusura nella barra del titolo di un riquadro lo nasconde di nuovo. Un riquadro che hai nascosto si riapre sul proprio lato, come il Terminale in basso. In una finestra nuova il riquadro Struttura è nascosto sul lato sinistro e i riquadri Risultati della ricerca, Segnalibri e Visualizzazione definizione sono nascosti in basso.

Secondo il codice sorgente, la barra del titolo di un riquadro ha tre pulsanti:

- La freccia apre un menu con i comandi Mobile, Scollega in una finestra, Ancora, Nascondi automaticamente e Nascondi. Controlla i nomi esatti sullo schermo.
- La puntina attiva e disattiva l'occultamento automatico. Un riquadro nascosto automaticamente si comprime sul bordo della finestra.
- La croce chiude il riquadro.

Trascina un riquadro su un altro lato della finestra o rendilo mobile. La libreria di ancoraggio lo supporta e nulla in OpenDevelop lo disattiva; non è stato provato. Non esiste un comando che reimposti un singolo riquadro.

Su macOS e Linux puoi anche trascinare un riquadro o un documento in una finestra mobile, spostare quella finestra tramite la sua unica scheda e ancorarla di nuovo, anche in un'altra finestra mobile. Con Wayland su Linux, un programma non può scegliere dove si trovano le proprie finestre. Perciò un riquadro mobile si riapre in una posizione scelta dal sistema; dimensioni, ancoraggio e occultamento automatico vengono conservati.

Quando chiudi l'ultima scheda di un gruppo o di una finestra, diventa attivo il documento che hai usato prima, così i comandi del menu **Finestra** restano disponibili.

## Layout {#layouts}

Un layout è la disposizione dei riquadri, salvata con un nome. I layout sono nel menu **Finestra** di OpenDevelop 6.0:

| Voce di menu | Che cosa fa |
|---|---|
| **Salva layout finestra** | Salva la disposizione attuale con un nome che digiti. |
| **Applica layout finestra** | Un sottomenu. Elenca **Layout predefinito**, **Layout decompilatore** e **Solo documenti**, poi i layout che hai salvato. |
| **Gestisci layout finestra** | Apre una finestra per i layout salvati. |
| **Reimposta layout finestra** | Torna alla disposizione standard. |

Da 6.0.1, per ritrovare la tua disposizione dopo **Solo documenti** o un layout salvato, scegli di nuovo il layout con il segno di spunta. Le modifiche che hai apportato nel frattempo ai riquadri vanno perse.

Il vecchio elenco nella barra degli strumenti con la dicitura **Layout predefinito**, e la voce **&lt;Edit&gt;** con la sua finestra **Edit layouts**, non ci sono in questa versione.

Questi passaggi sono stati provati con una versione di prova della 6.0.0 su macOS tramite l'automazione dell'IDE, che fa ciò che fanno le voci di menu senza le loro finestre. Non ho aperto con il mouse **Salva layout finestra**, **Gestisci layout finestra** né il sottomenu **Applica layout finestra**; i nomi del sottomenu vengono dall'elenco dei menu dell'automazione:

- Con i riquadri Progetti, Proprietà ed Elenco attività aperti, ho salvato il layout come `Mine`. Poi ho nascosto tutti i riquadri. La finestra mostrava solo le barre degli strumenti e l'area dell'editor. Applicando `Mine` i tre riquadri sono tornati dov'erano.
- **Solo documenti** ha nascosto tutti i riquadri allo stesso modo.
- La ridenominazione e l'eliminazione di un layout hanno funzionato, e l'elenco salvato si è aggiornato di conseguenza. L'applicazione di un nome inesistente ha segnalato un errore e non ha modificato nulla.
- **Reimposta layout finestra** ha riportato le schede Progetti, Unit test e Strumenti a sinistra, il riquadro Proprietà a destra e ha mantenuto l'Elenco attività in basso, come nel Layout predefinito. Il riquadro Elenco attività aperto è rimasto aperto.

Altro, dalla stessa versione:

- Un layout che ho salvato era ancora elencato dopo aver chiuso l'IDE e averlo riavviato con la stessa cartella delle impostazioni, e la sua applicazione ha segnalato esito positivo.
- Il passaggio al **Layout decompilatore** ha messo le schede Progetti, Casella degli strumenti e Unit test a sinistra, il riquadro Cerca sopra l'editor, le schede Proprietà e Chat a destra, e i riquadri Analizza, Elenco errori, Output ed Elenco attività in basso.
- Ho fatto il debug di un piccolo programma console fino a un punto di interruzione. Durante la sessione il layout attivo si chiamava Debug, e dopo aver arrestato la sessione era di nuovo Default.

Che cosa non ho provato: aprire con il mouse **Salva layout finestra** e **Gestisci layout finestra**. Quando ho eseguito quei comandi dall'automazione dell'IDE non è comparsa alcuna finestra, quindi non ho potuto vedere come sono. I menu stessi sono finestre popup su cui il mio strumento di test non può fare clic.

## Schermo intero {#full-screen}

**Visualizza > Schermo intero** fa sì che la finestra copra l'intero schermo principale senza cornice. Scegli di nuovo la voce per uscire. Non ha una scorciatoia. Questo viene dal codice sorgente; non è stato verificato l'aspetto su macOS.

## Dove vengono memorizzati i layout {#where-layouts-are-stored}

I layout salvati sono file nella cartella `layouts/saved` della cartella delle impostazioni. Un file, `Index.xml`, li elenca, e ogni layout è un file con un nome generato, come `27bb7569974c484eadfeae97ace0019a.xml`. La disposizione predefinita incorporata è `layouts/Default.xml`.

| Sistema | Cartella delle impostazioni |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Ho esaminato i file solo nella cartella delle impostazioni di un'esecuzione di prova su macOS; le cartelle di Windows e Linux vengono dal codice sorgente. L'opzione di avvio `-configdir:<folder>` sposta l'intera cartella delle impostazioni.
