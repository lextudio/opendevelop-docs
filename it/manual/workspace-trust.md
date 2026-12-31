# Perché OpenDevelop chiede se consideri attendibile una cartella

Quando apri una soluzione da una cartella nuova per OpenDevelop, l'IDE chiede se la consideri attendibile. Questa pagina spiega perché. Come rispondere è spiegato in [Il tuo primo progetto](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Apri un progetto che hai già](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Aprire un progetto può eseguirne il codice {#opening-a-project-can-run-its-code}

Una soluzione è più che testo. Diverse cose che un IDE ne fa eseguono codice arrivato con la soluzione:

| Attività | Esegue codice della cartella perché |
|---|---|
| Ripristino e compilazione | MSBuild esegue le destinazioni e le attività indicate dai file di progetto |
| Analisi del codice | Gli analizzatori Roslyn e i generatori di codice sorgente vengono caricati nell'IDE |
| Esecuzione, debug e test | Vengono avviati il programma e i suoi test |
| Designer | La vista di progettazione carica gli assembly del progetto ed esegue i costruttori dei suoi controlli |
| Servizi di linguaggio | Completamento ed errori richiedono i riferimenti, il che avvia gli host dei linguaggi |
| Terminale | Una shell si avvia nella cartella |

Una cartella di origine sconosciuta può quindi fare qualsiasi cosa sul tuo computer non appena una di queste attività parte.

## Modalità con restrizioni {#restricted-mode}

Se non consideri attendibile la cartella, OpenDevelop apre la soluzione in Modalità con restrizioni. Nessuna delle attività sopra viene eseguita: puoi leggere e modificare i file, con i soli colori della grammatica, e nulla viene compilato o avviato. Il Terminale lo segnala nella barra di stato. Anche **Ripristina pacchetti** ed **Esegui senza debugger** controllano l'attendibilità.

Una decisione di attendibilità vale per la cartella e tutto ciò che contiene. OpenDevelop non ti permette di considerare attendibile un'intera unità o la tua cartella utente, perché coprirebbe decisamente troppo.
