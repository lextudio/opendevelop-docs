---
description: F# in OpenDevelop. Completamento, ordine dei file, riferimenti a C#, F# Interactive, script, test e debug, e che cosa non funziona.
---

# Progetti F#

OpenDevelop apre, modifica, compila, esegue e fa il debug di progetti F#. Il supporto di F# è incluso e richiede solo il .NET SDK. Questa pagina dice che cosa funziona e che cosa no.

| Parte | Supporto |
|---|---|
| Progetti e [modelli](#create-a-project) | Sì |
| [Ordine dei file](#file-order) | Sì, mostrato e modificabile nel riquadro **Progetti** |
| [Completamento, errori, navigazione, rinomina](#edit-code) | Sì |
| [Riferimenti a progetti C#](#use-a-csharp-project) | Sì. L'editor vede le modifiche al codice C# dopo una compilazione |
| [Formattazione](#format-code) | Con Fantomas, che installi tu |
| [F# Interactive](#interactive) | Sì |
| [Script (`.fsx`)](#scripts) | In parte: si modificano come gli altri file F# e si inviano a F# Interactive. F5 non li esegue |
| [Unit test](#test) | Sì, con Microsoft.Testing.Platform |
| [Debug](#debug) | Sì. Le espressioni si scrivono in C#, con [tre operatori di F#](#expressions) |
| [Finestre WPF](vb-fsharp-desktop.md#events-in-an-f-window) | Sì, con il designer |
| Progettazione Windows Forms | No. Scrivi il form nel codice |
| [Analizzatori](#analyzers) di altri pacchetti | Non nell'editor |
| [Provider di tipi](#type-providers) | Non provati con uno reale |
| Hot Reload del codice F# | No |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Impara F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Creare un progetto {#create-a-project}

Scegli **File > Nuovo > Soluzione** e imposta la casella del linguaggio su F#. L'elenco proviene dal .NET SDK. L'SDK 11 ha questi modelli per F#: **Console App**, **Libreria di classi**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** e i progetti di test di xUnit, NUnit e MSTest. OpenAvalon aggiunge un'[app WPF e una Windows Forms](vb-fsharp-desktop.md#templates).

La pagina **Compilazione** delle opzioni del progetto contiene le impostazioni del compilatore F#, vedi [Compilazione](building.md#project-options).

## L'ordine dei file {#file-order}

F# compila i file di un progetto nell'ordine del file di progetto. Un file può usare solo ciò che si trova nei file sopra di esso.

- Il riquadro **Progetti** elenca i file in quest'ordine.
- Per cambiarlo, fai clic con il pulsante destro su un file e scegli **Sposta su** o **Sposta giù**. Un file supera il suo vicino, e supera un'intera cartella se il vicino è una cartella. Un file in una cartella vi rimane.
- Per creare un file, fai clic con il pulsante destro sul progetto e scegli **Aggiungi > Nuovo elemento**, poi **F# Source File (.fs)** o **F# Script (.fsx)**.
- Un nuovo file va sopra gli altri file della sua cartella. Spostalo in basso se ha bisogno di uno di essi.

Se un nome proveniente da un altro file risulta "not defined", controlla prima l'ordine. L'editor segue il nuovo ordine senza riavvio.

## Modificare il codice {#edit-code}

| Funziona | Note |
|---|---|
| Completamento e guida dei parametri | Anche per i tipi di progetti C# e pacchetti. In un elenco che si è aperto da solo, Spazio e Invio non accettano nulla finché non digiti una lettera; Tab sì |
| Errori e avvisi mentre digiti | |
| Descrizione al passaggio del mouse | Tipo, documentazione e assembly di un nome |
| Andare alla definizione, al tipo o all'implementazione | Anche in FSharp.Core |
| Trovare riferimenti, evidenziare, rinominare | In tutti i file del progetto F# |
| Chiamanti di una funzione | |
| Tipi nella riga, come `: float` dopo un nome | [Suggerimenti inline](editor.md#hints-while-you-read) |
| Riduzione del codice, e codice sbiadito escluso da `#if` | |
| Righe `open` inutilizzate e nomi inutilizzati in grigio | |
| Lampadina | Aggiunge la riga `open` per un nome sconosciuto, come `open System.Text` per `StringBuilder`, o sostituisce il nome con uno simile. Aggiunge i casi mancanti di un `match`, i campi mancanti di un record e i membri di un'interfaccia. Rimuove le parentesi superflue |
| Invio | Dopo una riga che termina con `=`, `->`, `then`, `do` o una parentesi aperta, la riga successiva inizia un passo più a destra |

**Trova simboli di base** e **Trova simboli derivati** non funzionano.

La conoscenza di F# dell'editor proviene da un server di linguaggio, FsAutoComplete, incluso in OpenDevelop. Non si avvia mentre la cartella è in [Modalità con restrizioni](workspace-trust.md).

## Usare un progetto C# {#use-a-csharp-project}

Un progetto F# può fare riferimento a un progetto C#. In un file F#, completamento, descrizioni al passaggio del mouse, guida dei parametri ed errori conoscono i tipi C#. **Vai alla definizione** su un tipo o membro di questo genere apre il file C# della tua soluzione, e lo stesso vale per un progetto Visual Basic. Anche **Esegui istruzione** passa da F# al file C#.

**Compila dopo aver modificato il codice C#.** L'editor legge la libreria compilata del progetto C#. Un nuovo metodo C# risulta "not defined" nel file F# finché non compili.

## Formattare il codice {#format-code}

**Modifica > Formato > Riformatta** (Ctrl+K, Ctrl+D) richiede [Fantomas](https://fsprojects.github.io/fantomas/), il formattatore di F#. Senza, non cambia nulla e un messaggio propone di installarlo. Puoi anche installarlo tu per una soluzione, nella cartella della soluzione:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Per averlo in tutte le soluzioni, usa invece `dotnet tool install --global fantomas`. Ho provato il primo modo, ma non il secondo, e nemmeno i pulsanti del messaggio.

## F# Interactive {#interactive}

**Visualizza > F# Interactive** apre `dotnet fsi` nel riquadro **Terminale**. Seleziona del codice in un file F# e premi Alt+Invio per eseguirlo lì. I dettagli sono in [C# e F# Interactive](interactive.md).

F# Interactive non conosce il tuo progetto. Carica prima ciò che ti serve:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Script {#scripts}

Un file `.fsx` ha completamento, descrizioni al passaggio del mouse e segnalazioni di errore, anche fuori da un progetto, e Alt+Invio ne invia le righe a F# Interactive. F5 non lo avvia: il riquadro **Elenco errori** dice che i file singoli non sono supportati. Per eseguire l'intero script, usa il riquadro **Terminale**:

```bash
dotnet fsi script.fsx
```

Non puoi fermarti a un punto di interruzione in uno script. Per farlo, metti il codice in un progetto console. In questo C# offre di più: vedi [App C# basate su file](projects.md#file-based-apps).

## Test {#test}

Il riquadro **Unit test** funziona con F# come con C#, se il progetto di test usa [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). Per un nuovo progetto, scegli **xUnit Test Project** e, nelle sue opzioni, xUnit **v3**. I test sono funzioni di un modulo o membri di una classe, e il riquadro mostra nomi come questo così come li hai scritti:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Dai al modulo un nome diverso da quello del progetto. Con xUnit v3, un modulo `Tests` in un progetto `Tests` blocca la compilazione con l'errore FS0247.

## Debug {#debug}

Il [debug](debugging.md) funziona come in C#: punti di interruzione, punti di interruzione di funzione, messaggi di log, esecuzione passo passo, stack di chiamate, modifica di una variabile ed eccezioni. Le variabili locali mostrano i valori F# come li scrive F#, ad esempio:

| Valore | Mostrato come |
|---|---|
| Un record | `{ Name = "Ada" Age = 36 }`, con i suoi campi sotto |
| Un caso di un'unione | `Circle 1.0` |
| Un'opzione | `Some(Circle 1.0)` |
| Un elenco | `Length = 2` |

Dopo essere usciti da una funzione, vedi anche il valore che ha restituito.

### Scrivere le espressioni in C# {#expressions}

**Espressioni di controllo**, **Controllo immediato**, **Console** e le condizioni dei punti di interruzione leggono C#, non F#. Tre operatori sono quelli di F# mentre il programma è in pausa in codice F#:

| Operatore | Significato |
|---|---|
| `n = 2` | Confronta, come in F#. Funziona anche `n == 2` |
| `n <> 2` | Diverso. Funziona anche `n != 2` |
| `n <- 2` | Assegna a `n` il valore 2 |

Tutto il resto si scrive in C#:

| Invece del F# | Scrivi |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` o <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Altri limiti {#debug-limits}

- In un blocco `async`, vedi solo i valori che il resto del blocco usa ancora. In un blocco `task`, guarda sotto `this` in **Variabili locali**, oppure inserisci il nome in **Espressioni di controllo**.
- I valori alla fine di ogni riga, che C# mostra mentre il programma è in pausa, mancano in F#.

## Analizzatori {#analyzers}

L'editor segnala le parentesi superflue e il codice escluso da `#if`. Non carica analizzatori F# dai pacchetti, come quelli realizzati con FSharp.Analyzers SDK, e non ha un'opzione per attivare altri dei propri controlli. Puoi comunque eseguire lo strumento `fsharp-analyzers` nel riquadro **Terminale** o nella tua compilazione; non l'ho provato.

## Provider di tipi {#type-providers}

Sia il compilatore sia il server di linguaggio caricano un provider di tipi a cui un progetto fa riferimento. Non ne ho provato uno reale, come FSharp.Data, quindi non posso dire quanto bene funzioni il completamento. Un provider di tipi esegue codice del pacchetto mentre modifichi. Apri un progetto di questo tipo solo se [lo consideri attendibile](workspace-trust.md).

## Che cosa è stato provato {#what-was-tried}

Su macOS con Apple silicon e .NET SDK 11, con il server di linguaggio e il debugger di una versione di prova della 6.0.0, ma fuori dalla finestra dell'IDE: tutte le parti di questa pagina relative a modifica, progetto C#, formattazione, debug ed espressioni, con un'app console di tre file e una libreria C#, e un'esecuzione di un progetto di test xUnit v3. I test del progetto stesso coprono l'ordine dei file, i nomi dei test, il passaggio da F# ai file C# e Visual Basic, i tasti che accettano una voce dell'elenco di completamento e l'invio di codice a F# Interactive con .NET 10 e 11.

Nella finestra dell'IDE su Ubuntu, con tastiera e mouse: completamento, descrizioni al passaggio del mouse, suggerimenti e segnalazioni di errore in un progetto e in uno script, la riga `open` dalla lampadina, **Vai alla definizione** in F# e in un file C#, ricerca dei riferimenti, rinomina, spostamento di un file, il messaggio su Fantomas, l'invio di una riga a F# Interactive, un punto di interruzione, variabili locali, i confronti in **Espressioni di controllo**, l'ingresso in C# e un'esecuzione di test xUnit v3, anche con il debugger. Le altre voci della lampadina, i file di **Aggiungi > Nuovo elemento**, i nomi in grigio, il passo in più dopo Invio e `<-` sono più recenti dell'esecuzione su macOS e non sono stati provati nella finestra. I test coprono gli ultimi due.
