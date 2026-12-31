# OpenWharf {#openwharf}

OpenWharf gestisce i contenitori. È il componente aggiuntivo Container Manager di OpenDevelop da solo, senza l'IDE. Leggi prima [Strumenti autonomi](README.md) per sapere in che stato è: è stato compilato e provato solo su macOS con Apple silicon, e non c'è ancora nulla da scaricare.

## Che cosa puoi fare {#what-you-can-do}

- Vedere e gestire contenitori, immagini, volumi e reti.
- Vedere quanto spazio usano e ripulire ciò che non ti serve più.
- Aprire una cartella con Dockerfile e file Compose e modificarli nell'editor di codice. L'editor accetta gli stessi nomi di file [dell'IDE](../manual/dockerfile.md#which-files).
- Seguire le righe di un Dockerfile o di un file Compose fino alle immagini e ai contenitori che nominano. Lo si fa con CodeLens sopra le righe.

## Che cosa non ha {#what-it-does-not-have}

OpenWharf mostra solo le finestre necessarie a queste attività: l'editor, la visualizzazione della cartella, un terminale, le opzioni e i temi. Non ci sono progetti, compilazioni né debugger.

## Non provato {#not-tried}

- Windows e Linux.
- Come si comporta con un motore per contenitori diverso da quello che ho usato. Questa pagina non indica ancora un requisito.

## Vedi anche {#see-also}

- [Evidenziazione e completamento dei Dockerfile](../manual/dockerfile.md): lo stesso supporto dell'editor all'interno dell'IDE.
