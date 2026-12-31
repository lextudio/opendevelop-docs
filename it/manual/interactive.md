# C# e F# Interactive

Una finestra interattiva esegue il codice man mano che lo immetti, senza un progetto. Usala per provare un'espressione o qualche riga di un file. OpenDevelop ha **C# Interactive** e **F# Interactive**, entrambe nel riquadro [**Terminale**](terminal.md).

Entrambe fanno parte di OpenDevelop dalla 6.0.0. Le versioni precedenti non hanno C# Interactive, e il loro F# Interactive richiede `fsi.exe` di .NET Framework, quindi non funziona su macOS e Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Prova subito C#](walkthroughs/csharp-interactive.md), [Impara F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Aprirne una {#open}

Scegli **Visualizza > C# Interactive** o **Visualizza > F# Interactive**. Viene eseguita con il .NET SDK selezionato in **Strumenti > Opzioni > .NET SDK**, vedi [.NET SDK](dotnet-sdks.md). Lavora nella cartella della soluzione aperta, o nella cartella aperta.

Questo esegue codice, quindi non si avvia mentre la cartella è in Modalità con restrizioni. Vedi [Attendibilità area di lavoro](workspace-trust.md).

## Immettere il codice {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- In C#, ometti l'ultimo punto e virgola per vedere il valore di un'espressione. Una riga con il punto e virgola non mostra nulla.
- Ciò che definisci resta disponibile per le immissioni successive.
- Un'immissione non completa continua nella riga successiva, che inizia con un punto. Viene eseguita quando è completa.
- C# Interactive conosce gli spazi dei nomi di un nuovo progetto console, quindi `List<int>` o `File` non richiedono `using`.
- In F#, termina un'immissione con `;;`.

## Inviare codice dall'editor {#send-code}

Seleziona del codice in un file C# o F# e premi **Alt+Enter**, oppure scegli **Invia a C# Interactive** o **Invia a F# Interactive** nel menu del pulsante destro dell'editor o nel menu **Modifica**. Su un Mac, Alt è il tasto Opzione.

Senza una selezione, OpenDevelop invia la riga del cursore e sposta il cursore alla riga successiva, così puoi premere il tasto ripetutamente per percorrere un file. La finestra si apre se non è già aperta, e la tastiera resta nell'editor. Per F#, OpenDevelop aggiunge il `;;`.

C# Interactive non conosce il tuo progetto: non ha riferimenti ai tipi del progetto né ai suoi pacchetti.

## Comandi di C# Interactive {#commands}

| Comando o tasto | Che cosa fa |
|---|---|
| `#help` | Elenca i comandi e mostra la cartella e la versione di .NET |
| `#reset` | Dimentica tutto e ricomincia |
| `#clear` | Svuota lo schermo |
| `#r "path.dll"` | Aggiunge un riferimento |
| `#load "file.csx"` | Esegue un file nella finestra |
| `#exit` | La termina |
| Tab | Completa un nome |
| Alt+Su, Alt+Giù | Immissioni precedenti e successive |
| Ctrl+C | Arresta il codice in esecuzione |

Se il codice non si arresta entro due secondi dopo Ctrl+C, C# Interactive si riavvia e le sue variabili vanno perse. Succede con un ciclo infinito.

F# Interactive è il `dotnet fsi` dell'SDK. `#help;;` elenca i suoi comandi e `#quit;;` lo termina. Invia di nuovo del codice per avviarne uno nuovo.

Per fermarti ai punti di interruzione, fai invece il debug del file: vedi [App C# basate su file](projects.md#file-based-apps).

## Che cosa ho provato {#what-i-tried}

Su macOS con Apple silicon e .NET SDK 11, con una versione di prova della 6.0.0: entrambe le finestre, Alt+Enter per riga in entrambi i linguaggi, un errore C# e un'eccezione, `#help`, Ctrl+C in un ciclo infinito e il riavvio di F# Interactive dopo `#quit;;`. Non ho provato `#r`, `#load`, `#reset`, il completamento, né Windows e Linux.
