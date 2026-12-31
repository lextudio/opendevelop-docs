# Git

OpenDevelop mostra lo stato Git dei tuoi file. Ha inoltre due viste per un repository:

- **[Modifiche Git](#stage-and-commit)** aggiunge allo stage ed esegue il commit delle tue modifiche.
- **[Git Workbench](#git-workbench)** mostra il grafo di tutti i commit e lavora con branch, tag e voci di stash.

Usano il `git` del tuo computer, con le tue impostazioni, il tuo accesso e i tuoi hook. Se OpenDevelop non lo trova, [imposta il suo percorso](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Conserva le versioni con Git](walkthroughs/use-git.md), [Unisci i branch in Git](walkthroughs/git-branches.md), [Lavora con GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Che cosa mostra il riquadro Progetti {#what-the-projects-pad-shows}

Quando la cartella di una soluzione è un repository Git, un file che hai modificato ha un piccolo segno sull'icona nel riquadro **Progetti**.

![Un file modificato contrassegnato nel riquadro Progetti](../../manual/images/git.png)

## Righe modificate nell'editor {#changed-lines-in-the-editor}

In un file tracciato da Git, una barra nel margine a sinistra del codice contrassegna le righe diverse dall'ultimo commit:

| Colore | Significato |
|---|---|
| Verde | Righe che hai aggiunto |
| Blu | Righe che hai modificato, e la riga sopra le righe che hai rimosso |
| Giallo | Righe che hai modificato dall'ultimo salvataggio del file |

Una riga aggiunta accanto a una modificata è contrassegnata in blu, come parte della modifica. Le barre compaiono anche per un file che non è nella soluzione aperta.

Posizionando il puntatore su una barra dovrebbe comparire un popup con la versione di quelle righe nell'ultimo commit; non è stato provato.

## Comandi {#commands}

Fai clic con il pulsante destro su una soluzione, un progetto, una cartella o un file nel riquadro **Progetti**. Questi comandi sono alla fine del menu:

| Per fare questo | Comando | Che cosa si apre |
|---|---|---|
| Eseguire il commit delle tue modifiche | **Git Commit** | **Modifiche Git** |
| Vedere che cosa è cambiato | **Git Diff** | Il [confronto](#compare-a-file) di un file, o **Modifiche Git** per una cartella |
| Leggere la cronologia | **Git Show Log** | Il log nel riquadro **Output** |
| Vedere il grafo del repository | **Mostra in Git Workbench** | **Git Workbench** |

## Aggiungere allo stage ed eseguire il commit {#stage-and-commit}

Apri **Visualizza > Modifiche Git**. Il riquadro si trova a destra.

Da 6.0.1, se la soluzione o la cartella aperta non è in un repository Git, scegli **Crea repository Git** nel riquadro. Crea il repository in quella cartella, aggiunge un `.gitignore` per .NET se non ce n'è uno e non esegue alcun commit. Il primo ramo prende il nome indicato dall'impostazione Git `init.defaultBranch`. L'area di lavoro deve essere [attendibile](first-project.md#open-a-project-you-already-have).

1. Posiziona il puntatore su un file in **Non in stage** e scegli **Aggiungi allo stage**, oppure **Aggiungi tutto allo stage** sopra l'elenco.
2. Scrivi il messaggio di commit.
3. Scegli **Commit**, oppure premi Ctrl+Invio nel messaggio.

Per correggere l'ultimo commit, seleziona prima **Amend**. Se il messaggio è vuoto, OpenDevelop inserisce quello dell'ultimo commit.

**Scarta modifiche** elimina ciò che non è in stage. OpenDevelop te lo chiede due volte. I file nuovi vengono eliminati. Non si può annullare.

I pulsanti in alto eseguono fetch, pull, push e stash. Un numero su **Pull** o **Push** dice quanti commit sono in attesa.

Da 6.0.1, dopo un commit il riquadro ne mostra l'hash e l'oggetto. In un repository senza remoto, **Fetch**, **Pull** e **Push** sono in grigio.

Un file compare nell'elenco non appena lo salvi, crei, elimini o rinomini in OpenDevelop.

## Confrontare un file {#compare-a-file}

Fai doppio clic su un file in **Modifiche Git** o nei dettagli di un commit. Una scheda mostra l'intero file prima e dopo, affiancati. Alt+Giù e Alt+Su vanno alla modifica successiva e precedente.

![Modifiche Git a destra, e il confronto di Program.cs](../../manual/images/git-changes.png)

Per le modifiche di cui non è stato eseguito il commit, non è necessario prendere l'intero file:

- **Una modifica:** usa i pulsanti tra i due lati per aggiungerla allo stage, rimuoverla dallo stage o scartarla.
- **Alcune righe:** selezionale, fai clic con il pulsante destro e scegli **Aggiungi righe selezionate allo stage**, **Rimuovi righe selezionate dallo stage** o **Scarta righe selezionate**.

Un file che non è testo UTF-8 può essere aggiunto allo stage solo per intero.

## Git Workbench {#git-workbench}

Apri **Visualizza > Git Workbench**. Una scheda mostra i 300 commit più recenti con i loro branch, tag e voci di stash. **Carica altri** recupera quelli più vecchi.

![Il grafo di un piccolo repository in Git Workbench](../../manual/images/git-workbench.png)

| Per fare questo | Come |
|---|---|
| Vedere un commit e i suoi file | Selezionalo |
| Confrontare due commit | Selezionali entrambi |
| Trovare un commit | Digita un messaggio, autore, branch, tag o hash in **Trova commit** e premi Invio. Cerca solo tra i commit caricati |
| Mostrare un solo branch, o nascondere quelli remoti | Usa l'elenco dei branch e **Mostra branch remoti** nella barra degli strumenti |
| Creare un branch o un tag, eseguire cherry-pick, revert, checkout o reset | Fai clic con il pulsante destro su un commit |
| Eseguire checkout, merge, rebase o push di un branch, rinominarlo o eliminarlo | Fai clic con il pulsante destro sul suo nome nel grafo. Un doppio clic ne esegue il checkout |
| Applicare o eliminare una voce di stash | Fai clic con il pulsante destro su di essa |

Prima che un comando faccia perdere lavoro, riscriva commit o modifichi un remoto, OpenDevelop ti chiede conferma.

Se un file aperto contiene testo che non hai salvato, un checkout e un reset hard chiedono prima conferma. **Annulla** conserva il testo.

Se il repository ha sottomoduli, scegline uno nell'elenco dei repository.

### Vedere quali tag sono stati inviati {#see-which-tags-are-pushed}

| Il grafo mostra | Il tag |
|---|---|
| `v1.0 \| origin` | È sul remoto `origin` |
| `v1.0 \| ↑` | Non è su alcun remoto |
| `v1.0 \| origin ≠` | È su un altro commit in `origin` |
| `v1.0` | Non noto. Scegli **Aggiorna** per interrogare il remoto |

Quando esegui il push di un branch, OpenDevelop propone i tag che il remoto non ha, ma non li seleziona: un tag può avviare una release. Per inviare o eliminare un singolo tag, fai clic con il pulsante destro su di esso.

## Risolvere i conflitti {#resolve-conflicts}

Quando un merge, rebase, cherry-pick o revert si ferma a un conflitto, si apre **Modifiche Git** e mostra **Continua** e **Interrompi**.

1. Fai doppio clic su un file con un conflitto. I due lati sono in alto e il risultato in basso.
2. Per ogni conflitto, scegli **Sinistra**, **Destra** o **Entrambi** a sinistra del risultato, oppure modifica il risultato. Alt+Giù va al conflitto successivo, Alt+Su a quello precedente.
3. Quando **Conflitti rimasti** è 0, scegli **Segna come risolto**. Il file viene salvato, aggiunto allo stage e la scheda chiusa.
4. Quando tutti i file sono risolti, scegli **Continua** in **Modifiche Git**. Dopo un merge, questo crea il commit di merge.

![Tre conflitti in Plant.cs, con Sinistra, Destra ed Entrambi accanto a ciascuno](../../manual/images/git-merge.png)

Per prendere un solo lato di un intero file, fai clic con il pulsante destro su di esso in **Modifiche Git** e scegli **Usa un solo lato**. È il modo anche per le immagini e per un file che uno dei due lati ha eliminato.

**Interrompi** torna allo stato precedente. I conflitti che hai risolto vanno persi.

## Opzioni {#options}

In **Strumenti > Opzioni > Git AddIn**:

| Opzione | Predefinito |
|---|---|
| **Aggiungi automaticamente i nuovi file a Git** | Attivata |
| **Rimuovi automaticamente da Git i file eliminati** | Attivata |
| **Percorso di git (vuoto: cercalo)** | Vuoto |
| **Git Workbench: commit da caricare alla volta** | 300 |
| **Git Workbench: ask the remotes for their tags when a repository is opened, to show which are pushed** | Attivata |

## Limiti {#limits}

- In una cartella che non [consideri attendibile](workspace-trust.md), puoi esaminare il repository, ma non modificarlo: `git` può avviare programmi indicati dal repository.
- Non c'è il rebase interattivo, e non puoi aggiungere o modificare remoti.
- Anche la [versione web](web.md) ha queste viste, per i repository di GitHub. Non ha [hook, SSH né Git LFS](web.md#git).

Gli sviluppatori hanno provato queste viste su Windows e macOS, e la scheda che [risolve i conflitti](#resolve-conflicts) solo su Windows. Io non le ho provate.

## Altre operazioni Git {#other-git-work}

Per tutto il resto, apri il riquadro **Terminale** e usa lì `git`. **Git Workbench** mostra il risultato da sé. Il terminale si avvia nella cartella del progetto su cui fai clic con il pulsante destro con **Apri nel terminale**.

Per clonare un repository di GitHub, vedi [GitHub](github.md).
