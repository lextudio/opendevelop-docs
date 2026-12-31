---
description: Crea, compila ed esegui la tua prima app console C# in OpenDevelop e apri un progetto che hai già.
---

# Il tuo primo progetto

In questa pagina crei un'app console, la compili e la esegui.

La pagina riguarda la versione che installi. La [versione web](web.md) esegue meno tipi di progetti e ha [passaggi propri](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Apri un progetto che hai già](walkthroughs/open-existing-project.md), [Impara C#](walkthroughs/learn-csharp.md), [Il tuo primo programma console](walkthroughs/first-console-program.md), [Impara Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Creare il progetto {#create-the-project}

1. Scegli **File > Nuovo > Soluzione**. Si apre la finestra Nuovo progetto. L'elenco dei modelli può richiedere qualche istante per riempirsi.
2. Digita `console` nella casella di ricerca, seleziona **App console** (Console App) e scegli **Avanti**. I modelli provengono dal .NET SDK, quindi l'elenco contiene anche quelli che hai installato con `dotnet new install`.
3. Inserisci il nome del progetto `HelloWorld` e scegli un percorso. La soluzione riceve lo stesso nome, a meno che tu non lo cambi.
4. Lascia selezionata l'opzione **Crea cartella per questa soluzione** e scegli **Crea**.

OpenDevelop crea un file di soluzione, `HelloWorld.slnx`, e una cartella per il progetto, e apre la soluzione. Il riquadro **Progetti** ne mostra il contenuto e `Program.cs` si apre nell'editor. Se non si apre, fai doppio clic sul file nel riquadro; non ho ancora provato questo passaggio nella versione finale.

![La nuova soluzione nel riquadro Progetti e Program.cs nell'editor](../../manual/images/first-project.png)

Un modello può avere opzioni proprie, come il framework di destinazione. Si trovano nel secondo passaggio della finestra, accanto al nome. [Tipi di progetto e linguaggi](templates.md) descrive entrambi i passaggi.

## Compilare ed eseguire {#build-and-run}

1. Scegli **Compila > Compila soluzione**, oppure premi Ctrl+Maiusc+B (Cmd+Maiusc+B su macOS). Il riquadro **Output** mostra che cosa fa la compilazione. Se trova errori nel codice, il riquadro **Elenco errori** li elenca; fai doppio clic su un errore per raggiungerlo.
2. Scegli **Debug > Esegui senza debugger**, oppure premi Ctrl+F5 (Alt+F5 su macOS). Il programma si avvia.
3. Premi F5 per eseguirlo invece nel debugger. [Debug](debugging.md) mostra che cosa puoi fare lì.

## Aprire un progetto che hai già {#open-a-project-you-already-have}

Scegli **File > Apri > Progetto/soluzione** e seleziona una soluzione o un file di progetto. I progetti devono essere [in stile SDK](projects.md#sdk-style); converti prima quelli più vecchi.

Se la cartella è nuova per OpenDevelop, l'IDE chiede prima se la consideri attendibile. Compilare un progetto, aprire un designer o eseguire un analizzatore può eseguire codice di quella cartella, quindi scegli **Considera attendibile la cartella** solo se sai da dove proviene. Altrimenti scegli **Modalità con restrizioni**: puoi leggere e modificare i file, con una colorazione di base, ma non compilare, eseguire, fare il debug o eseguire test.

**Strumenti > Attendibilità area di lavoro** mostra le cartelle che consideri attendibili e ti permette di considerare attendibile la cartella aperta o di revocare l'attendibilità.

Una soluzione che crei in OpenDevelop è attendibile: ho creato un progetto console e l'ho compilato subito.

## Aggiungere elementi alla soluzione {#add-to-the-solution}

- Un nuovo file o una nuova cartella: fai clic con il pulsante destro sul progetto nel riquadro **Progetti** e usa il menu **Aggiungi**.
- Un altro progetto: fai clic con il pulsante destro sulla soluzione e scegli **Aggiungi**.
- Un pacchetto NuGet: scegli **Progetto > Gestisci pacchetti**.

Se la soluzione contiene più progetti eseguibili, seleziona quello da avviare nel riquadro **Progetti** e scegli **Progetto > Imposta come progetto di avvio**.
