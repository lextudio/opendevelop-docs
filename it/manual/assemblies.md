# Leggere un assembly senza il suo codice sorgente {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop mostra un programma o una libreria .NET compilati come codice C#. Usalo per vedere come funziona una libreria che usi, o per esaminare un programma che hai compilato. Il decompilatore è il motore di [ILSpy](https://github.com/icsharpcode/ILSpy).

Un assembly si apre come progetto di sola lettura nel riquadro **Progetti**. Il riquadro **Assembly** delle versioni precedenti non c'è più. Per altre funzioni del decompilatore, come **Analizza**, le tabelle dei metadati e il confronto, vedi [Usare OpenDevelop al posto di ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Guarda dentro il codice senza sorgente](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Aprire un assembly {#open-an-assembly}

1. Scegli **File > Apri > Assembly**.
2. Seleziona uno o più file `.dll` o `.exe`, un pacchetto NuGet (`.nupkg`) o un programma pubblicato come file singolo.

Per questo non serve una soluzione. Se ne è aperta una, l'assembly compare accanto ai suoi progetti.

Un pacchetto può contenere la stessa libreria per più versioni di .NET. In tal caso OpenDevelop chiede quali **assembly aprire**, e quello per il .NET più recente è già selezionato. Se ne apri due, entrambi hanno lo stesso nome nel riquadro **Progetti**; le prime righe di ogni file dicono da quale proviene.

### Altri modi di accedere {#other-ways-in}

- **File > Apri > Apri da processo in esecuzione** elenca i programmi .NET in esecuzione con il tuo account. Selezionane uno per vedere i suoi assembly, poi aggiungi quelli che vuoi, oppure scegli **Aggiungi assembly di ingresso**.
- **File > Apri > Apri assembly dalla GAC** è disponibile solo su Windows.
- **Vai alla definizione** su un tipo o membro di una libreria ne apre il codice quando non c'è il sorgente.
- Durante il debug, apri un frame privo di sorgente. Vedi [Fare il debug di codice senza sorgente](debugging.md#decompiled-code).

Gli assembly che hai aperto tu si riaprono al successivo avvio. Quelli che OpenDevelop ha aperto per una definizione no. Per chiuderne uno, fai clic con il pulsante destro su di esso nel riquadro **Progetti** e scegli **Chiudi**.

## Trovare un tipo o un membro {#find-a-type}

Espandi l'assembly nel riquadro **Progetti** per vedere i suoi spazi dei nomi. Espandi uno spazio dei nomi per vedere i suoi tipi, e un tipo per vedere i suoi membri. Un tipo ha anche **Tipi di base** e, se altri tipi possono derivarne, **Tipi derivati**.

- Fai clic una volta su un tipo o membro per vedere quale file ne contiene il codice. Si apre la cartella **Codice sorgente** e una cornice contrassegna il file. Ciò su cui hai fatto clic resta selezionato, e non si apre alcun file.
- Fai doppio clic su un tipo o membro per aprirne il codice alla riga giusta.
- Fai clic con il pulsante destro su di esso e scegli **Mostra nel codice sorgente** per andare al file nel riquadro. Lo stesso menu ha **Analizza**, **Decompila in una nuova scheda** e **Salva codice**.

La cartella **Codice sorgente** contiene tutti i file C# dell'assembly, uno per ciascun tipo, ed è inizialmente chiusa. Vi è contrassegnato anche il file che hai nell'editor.

<a id="the-toolbar"></a>

## Leggere il codice {#read-the-code}

Apri un tipo, o un file in **Codice sorgente**. La sua scheda ha un lucchetto e **[decompiled]** dopo il nome. Puoi leggere e copiare il codice, ma non modificarlo.

Le prime righe dicono da dove proviene il codice: l'assembly e la sua versione, il file o il pacchetto, e le versioni del motore del decompilatore e di OpenDevelop. Quando l'assembly ha un PDB, le variabili locali mantengono i nomi del suo codice sorgente.

- **Vai alla definizione** e **Trova riferimenti** funzionano come nel tuo codice. **Trova riferimenti** passa anche dal tuo codice a un assembly aperto e viceversa.
- **Trova simboli di base** e **Trova simboli derivati** elencano i tipi sopra e sotto un tipo.
- **Cerca in Microsoft Docs** apre nel browser la documentazione di un tipo o membro .NET.
- **Mostra IL** apre l'[IL](ilspy.md#read-il) di un tipo o metodo.

Queste voci si trovano nel menu che si apre con un clic con il pulsante destro su un nome. La prima volta, nel menu possono mancare **Vai alla definizione**, **Trova riferimenti** e le due successive, perché OpenDevelop sta ancora cercando il nome. Apri di nuovo il menu.

## Salvarlo come progetto {#save-as-a-project}

Fai clic con il pulsante destro sull'assembly nel riquadro **Progetti** e scegli **Salva come progetto C#**, poi seleziona una cartella. OpenDevelop vi crea una cartella con il nome dell'assembly. Se quella cartella esiste e non è vuota, non viene salvato nulla. Per salvare insieme più assembly, selezionali e scegli **Salva come soluzione**.

Un messaggio indica quante parti non è stato possibile decompilare. Vengono salvate anche le risorse, e lo XAML compilato torna a essere file `.xaml`.

Il codice salvato è un punto di partenza e potrebbe non compilarsi senza modifiche. Il progetto di una libreria .NET Standard può fare riferimento a file del runtime .NET sul tuo computer. Se non si compila, sostituisci questi riferimenti con i pacchetti NuGet usati dalla libreria.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Opzioni {#options}

**Strumenti > Opzioni > Decompilatore** imposta la versione di C# e lo stile del codice. Dopo **OK**, gli assembly aperti vengono decompilati di nuovo. Vedi [le opzioni del decompilatore](ilspy.md#options).

Deseleziona **Decompila il codice senza simboli durante il debug** se non vuoi codice decompilato durante una sessione di debug.

## Provato e non provato {#tried-and-not-tried}

Ho provato questi passaggi su macOS e Linux con Newtonsoft.Json, Serilog, le librerie di .NET e programmi miei, soprattutto tramite l'automazione dell'IDE. Su Windows gli sviluppatori hanno provato l'apertura dalla GAC e da un processo in esecuzione.

Ho provato i tipi e i membri nel riquadro **Progetti** con Newtonsoft.Json in una versione di prova della 6.0.0 su macOS, tramite l'automazione, non con un vero mouse.
