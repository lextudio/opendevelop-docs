# Come il codice riceve i colori

Questa pagina spiega da dove vengono i colori dell'editor. Per cambiarli, vedi [Tipi di carattere, colori e temi](appearance.md#colors-of-the-code).

## Due livelli {#two-layers}

I colori di un file provengono da due livelli, uno sopra l'altro.

**La grammatica.** Ogni linguaggio che ha i colori, C# compreso, è colorato da una grammatica TextMate: lo stesso tipo di grammatica che usa VS Code. La grammatica legge il testo e assegna un tipo a parole chiave, stringhe, commenti e altre parti. Il tema di sintassi selezionato trasforma ogni tipo in un colore. L'editor sceglie la grammatica in base all'estensione del file, quindi un file con un'estensione sconosciuta non ha colori.

**Il servizio di linguaggio.** Per C# e alcuni altri linguaggi, il servizio di linguaggio sa più della grammatica: sa quale nome è una classe, una struct, un metodo o un campo. Colora questi nomi sopra i colori della grammatica.

Il servizio di linguaggio ha bisogno del progetto e dei suoi riferimenti. In una soluzione in Modalità con restrizioni non viene eseguito, quindi restano solo i colori della grammatica; vedi [Perché OpenDevelop chiede se consideri attendibile una cartella](workspace-trust.md).

## Che cosa cambia ogni impostazione {#what-each-setting-changes}

| Impostazione | Cambia |
|---|---|
| **Editor di testo > Tema di sintassi** | I colori di entrambi i livelli |
| **Editor di testo > Evidenziazione** | I colori intorno al codice: sfondo, testo normale, selezione, numeri di riga, marcatori |
| **Editor di testo > Temi di sintassi personalizzati** | I tuoi temi per entrambi i livelli, creati da una copia o un'importazione |

Entrambi i livelli prendono i colori dal tema di sintassi. Per un nome come quello di una classe o di un parametro, l'editor usa il primo colore che trova: il colore impostato in un tema personalizzato per quel tipo di nome, poi il colore del tema per il tipo di codice corrispondente, poi un colore fisso.

## Se arrivi da SharpDevelop {#coming-from-sharpdevelop}

SharpDevelop colorava il codice con le proprie definizioni `.xshd`. OpenDevelop non le usa più e non legge i file `.xshd`. Un linguaggio senza una grammatica TextMate non ha colori.
