# Cercare

**Cerca > Trova** (Ctrl+Maiusc+F) apre la finestra **Trova nei file**. Cerca il testo nei file della soluzione e mostra le corrispondenze nel riquadro **Risultati della ricerca**. Per rinominare un simbolo, vedi [Modificare il codice](editor.md).

Questi passaggi sono stati provati su macOS con l'esempio TipCalculator di [Il tuo primo programma OpenAvalon](../ui-framework/first-program.md). La finestra e le opzioni sono state riprovate in una versione di prova della 6.0.0, come indicato più avanti; le prove precedenti sono state fatte nella 5.9.8.

## La finestra Trova nei file {#the-find-in-files-window}

![La finestra Trova nei file](../../manual/images/find-in-files.png)

| Campo | Che cosa fa |
|---|---|
| **Trova** | Il testo da cercare. L'elenco ricorda le ricerche precedenti. |
| **Cerca in** | Dove cercare: **Documento corrente**, **selezione corrente**, **tutti i documenti aperti**, **intero progetto** o **intera soluzione**. |
| **Tipi di file** | Un modello di nome di file, `*.*` all'inizio. |
| **Maiuscole/minuscole** | Distingue `Percent` da `percent`. Senza, corrispondono entrambi. |
| **Parola intera** | Trova il testo solo come parola intera. |
| **Usa espressioni regolari** | Interpreta il testo come espressione regolare. |

**Trova tutto** esegue la ricerca ed elenca tutte le corrispondenze. **Trova successivo** non è disponibile finché non digiti del testo. Nella 6.0 ho digitato `Percent` e premuto **Trova successivo** tre volte. Ogni volta l'editor ha selezionato la corrispondenza successiva, senza Maiuscole/minuscole: `percent` alla riga 8, `Percent` alla riga 18 e `percent` alla riga 20 di `Tip.cs`. Nel frattempo la finestra è rimasta aperta. Ho inviato F3 una volta da uno strumento di test dopo aver chiuso la finestra; la selezione non si è spostata, ma lo strumento potrebbe non inviare il tasto come fa una tastiera, quindi F3 e **Cerca > Trova successivo** non sono confermati.

I nomi in **Cerca in** vengono dal codice sorgente di OpenDevelop; la finestra mostrava cinque voci ed è stata provata la ricerca nell'intera soluzione. Le opzioni sono state provate con un comando di test che esegue la stessa ricerca nei file aperti, con una copia dell'esempio che aveva un file `Words.cs` la cui prima riga è `// Percent percent PERCENT PercentX xPercent`:

- Senza **Maiuscole/minuscole**, la ricerca di `Percent` ha trovato tutte le grafie, comprese `PercentX` e `xPercent`. Con l'opzione, solo la grafia esatta.
- **Parola intera** ha escluso `PercentX` e `xPercent`. Con attiva anche **Maiuscole/minuscole**, è stata trovata solo la parola intera esatta.
- Con **Usa espressioni regolari**, `a.b` ha trovato `a.b`, `a1b` e `a+b`. Senza, solo `a.b`. Un modello con una parentesi mancante, `(`, ha dato l'errore "Invalid pattern '(' at offset 1. Not enough )'s." e nessun risultato.
- **Tipi di file**: nella 5.9.8 questo campo non ha avuto effetto nella prova. Nella 6.0 lo stesso comando di test, eseguito per l'intera soluzione e per i file aperti, ha trovato corrispondenze nei file `.cs` e `.xaml` con `*.*` e con `*.cs;*.xaml`, solo nei file `.cs` con `*.cs`, solo nei file `.xaml` con `*.xaml`, e nulla con `*.txt`. Ho poi inserito gli stessi modelli nel campo **Tipi di file** della finestra stessa e premuto **Trova tutto**. Il riquadro Risultati della ricerca ha mostrato 6 corrispondenze per `*.cs`, 2 per `*.xaml`, 8 per `*.cs;*.xaml` e nessuna per `*.txt`.


## Il riquadro Risultati della ricerca {#the-search-results-pad}

Premi **Trova tutto** e il riquadro **Risultati della ricerca** si apre in fondo alla finestra.

![Il riquadro Risultati della ricerca con le corrispondenze di Percent](../../manual/images/search-results.png)

La riga in alto dice che cosa è stato cercato e quante corrispondenze ci sono in quanti file, ad esempio "Occurrences of 'Percent' (8 occurrences in 2 files)". Ogni corrispondenza è una riga con riga e colonna tra parentesi, il testo della riga con la corrispondenza in grassetto e il file. Senza **Maiuscole/minuscole** la ricerca di `Percent` ha trovato anche `percent`.

La voce **Strumenti** del menu Finestra elenca il riquadro Risultati della ricerca (non provato in questa versione). I due pulsanti con una freccia alla fine della barra degli strumenti del riquadro espandono e comprimono tutti i gruppi. I due pulsanti con un'icona di ricerca all'inizio non sono stati provati.

## Sostituire {#replace}

**Cerca > Sostituisci** (Ctrl+H) è la stessa finestra per modificare il testo. Ho provato la sostituzione con un comando di test, che fa lo stesso lavoro sul testo aperto nell'editor e non salva il file:

- Un'espressione regolare con un gruppo, `foo\((\d+)\)` sostituita con `bar[$1]`, ha cambiato `foo(1)` in `bar[1]` e `foo(22)` in `bar[22]`.
- Con **Maiuscole/minuscole** e **Parola intera**, sostituendo `Percent` con `Q` è cambiato solo l'unico `Percent` isolato, non `percent`, `PERCENT`, `PercentX` o `xPercent`.

La finestra stessa, con i pulsanti **Sostituisci** e **Sostituisci tutto**, non è stata aperta per questa pagina.
