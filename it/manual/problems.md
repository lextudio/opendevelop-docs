# Errori e attività

Due riquadri elencano i problemi e il lavoro in sospeso nel codice: **Elenco errori** per ciò che ha trovato il compilatore, ed **Elenco attività** per commenti come `TODO`. Per la compilazione vera e propria, vedi [Compilazione](building.md).

Questi passaggi sono stati provati su macOS in OpenDevelop 5.9.8 con l'esempio TipCalculator di [Il tuo primo programma OpenAvalon](../ui-framework/first-program.md). Dove il testo dice 6.0, l'ho riprovato in una versione di prova della 6.0.0.

## Elenco errori {#error-list}

![Il riquadro Elenco errori con i suoi tre pulsanti](../../manual/images/error-list-pad.png)

Il riquadro ha tre pulsanti in alto. Ciascuno mostra quante voci ci sono: **Errori**, **Avvisi** e **Messaggi**. La tabella sottostante ha le colonne `!` (il tipo di voce), **Riga**, **Descrizione**, **File** e **Percorso**.

Due elenchi a discesa restringono l'elenco:

| Elenco a discesa | Scelte |
|---|---|
| **Ambito** | Intera soluzione, Documenti aperti, Progetto corrente, Documento corrente |
| **Origine** | Compilazione + analisi in tempo reale, Solo compilazione, Solo analisi in tempo reale |

Le voci di compilazione provengono dall'ultima compilazione. Le voci dell'analisi in tempo reale provengono dal servizio di linguaggio mentre digiti. Un errore segnalato da entrambi è elencato una sola volta. Nella 6.0 ho controllato il filtro tramite l'automazione dell'IDE con un errore di compilazione, non scegliendo dagli elenchi a discesa.

Ho inserito una riga sbagliata in `Tip.cs`:

```csharp
int broken = "text";
```

L'editor la sottolinea in rosso mentre digiti. Dopo una compilazione il riquadro mostrava nella 6.0 "1 Errors, 0 Warnings, 0 Messages" e una riga: "Cannot implicitly convert type 'string' to 'int' (CS0029)" con riga e colonna. Nella 5.9.8 lo stesso errore era elencato due volte, perché `dotnet build` stampa di nuovo ogni diagnostica nel riepilogo finale e l'IDE leggeva entrambe le righe; la 6.0 lo elenca una volta. Il primo tentativo usava un progetto destinato a Windows su macOS; lì la compilazione si fermava presto con un avviso NETSDK1100, e ho aggiunto `<EnableWindowsTargeting>true</EnableWindowsTargeting>` al progetto per arrivare al compilatore.

Apri il riquadro con **Visualizza > Elenco errori**. Il doppio clic su una voce porta al codice, come in [Compilazione](building.md#errors-and-output). Nella 6.0 un doppio clic sull'errore sopra ha aperto `Tip.cs` con il cursore alla riga 7, colonna 18; il primo clic ha solo selezionato la riga. Ha funzionato anche nell'Elenco attività, come mostrato più avanti.

## Elenco attività {#task-list}

![Il riquadro Elenco attività con un TODO e un HACK](../../manual/images/task-list.png)

Il riquadro **Elenco attività** raccoglie i commenti che iniziano con un tag. Ho inserito queste due righe in `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Il riquadro le ha elencate entrambe con la riga (7 e 8), il testo e il file. Le colonne sono `!`, **Riga**, **Descrizione**, **File** e **Percorso**. Un doppio clic sulla riga `TODO` ha messo il cursore alla riga 7, colonna 5, nell'editor.

### Tag {#tags}

In cima al riquadro c'è un pulsante per ogni tag: `TODO`, `HACK`, `FIXME`, `UNDONE` e `NOTE`. Un pulsante premuto mostra i commenti di quel tag. Con `TODO` disattivato, l'elenco conservava solo la voce `HACK`. **Strumenti > Opzioni** ha una pagina **Elenco attività** per i tag stessi; vedi [Opzioni](options.md). Quella pagina elenca i cinque tag nel suo **Elenco dei token**, con la casella **Nome** e i pulsanti **Aggiungi**, **Cambia** e **Rimuovi**. Per aggiungere un tag tuo, digitalo nella casella e premi **Aggiungi**. Nella 6.0 ho aggiunto `MYTAG`, e un commento `// MYTAG: three` è comparso nel riquadro. L'ho aggiunto tramite l'automazione dell'IDE e non ho riavviato l'IDE per verificare che rimanga.

### Quali commenti vengono trovati {#which-comments-are-found}

Nella 6.0 ho provato questi commenti in un file C#, in un file con estensione `.vb`, in un file con estensione `.txt` e in un file XAML. Il riquadro era impostato sul file corrente:

| Commento | Elencato |
|---|---|
| `// TODO: text` e `//TODO no space` | Sì |
| `int a; // TODO: text` dopo il codice | Sì |
| `//   TODO: text` con diversi spazi | Sì |
| `// TODO` senza testo | Sì, con il testo `TODO` |
| `var u = "http://x"; // TODO: y` | Sì |
| `// todo: text` in minuscolo | No |
| `/* TODO: text */` | No |
| `/// <summary>TODO: text</summary>` | No |
| `// not a TODO: text`, con il tag in mezzo | No |
| `"TODO: text"` in una stringa | No |
| `<!-- TODO: text -->` in XAML | No |
| `' TODO: text` e `REM TODO: text` in Visual Basic | Sì |
| `' HACK: text` in Visual Basic | Sì |
| `// TODO: text` in un file `.txt` | Sì |

Quindi il tag deve iniziare il commento, in lettere maiuscole. Nella 5.9.8 i commenti Visual Basic non venivano trovati e una riga con `//` in una stringa prima del commento non veniva elencata; nella 6.0 funzionano entrambi i casi. Una tabulazione prima del tag non è stata riprovata.

### L'elenco non segue ogni modifica {#the-list-does-not-follow-every-edit}

Quando ho digitato `// TODO: live` e un Invio finale in un file, la voce è comparsa subito. Quando poi ho annullato la digitazione, la voce è rimasta nell'elenco e il suo testo era sbagliato: mostrava `TODO: liveusing System.ComponentModel;`, che unisce il vecchio commento alla riga che lo seguiva. È sparita quando i file sono stati analizzati di nuovo, cosa che ho fatto con un comando di test. Nella 5.9.8 un file veniva analizzato di nuovo quando lo aprivi, premevi Invio al suo interno e in pochi altri casi; non ho verificato quali altri casi valgano ancora nella 6.0. Questa volta non è stato provato il salvataggio del file. Se una voce non è aggiornata, apri di nuovo il file. Nella 5.9.8 funzionava anche premere Invio nel file.

### Ambito {#scope}

La casella a sinistra dei pulsanti indica dove cerca il riquadro. Mostrava **Soluzione**. Il riquadro conosce questi ambiti: soluzione, progetto, tutti i file aperti, il file corrente, lo spazio dei nomi e la classe corrente. Impostando l'ambito sul file corrente sono rimaste entrambe le voci, perché i due commenti si trovano nel file che era aperto. L'ho impostato con un comando di test. Nella mia prova, aprire l'elenco con un clic e scegliere una voce non ha cambiato l'ambito, quindi non posso dire come si comporti con il mouse.
