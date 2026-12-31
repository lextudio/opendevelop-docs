# Più progetti in una soluzione

Un programma reale è spesso più di un progetto: un'app e una libreria di classi che usa. Questa pagina costruisce proprio questo e lo esegue. Per gli altri comandi del riquadro **Progetti**, vedi [Progetti e soluzioni](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Lavora con più progetti](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Iniziare dall'app {#start-with-the-app}

Crea una **Console App** chiamata `App` come in [Il tuo primo progetto](first-project.md). La sua soluzione è `App.slnx`.

## Aggiungere una libreria di classi {#add-a-class-library}

Fai clic con il pulsante destro sulla soluzione nel riquadro **Progetti** e scegli **Aggiungi > Nuovo progetto** per aggiungere un secondo progetto, ad esempio una **Class Library** chiamata `Lib`. **Aggiungi > Progetto esistente** aggiunge un progetto già presente su disco. Per questa pagina la libreria è stata creata fuori dall'IDE e aggiunta ad `App.slnx`; il passaggio **Nuovo progetto** non è stato eseguito.

Dai una classe alla libreria:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

La libreria deve avere come destinazione la stessa versione di .NET dell'app o una precedente. Se ne ha una più recente, la compilazione si ferma con `NU1201: Project Lib is not compatible with net10.0`. Cambia `TargetFramework` nel file di progetto della libreria con la versione dell'app. Il modello di app console propone .NET 10 se il suo runtime è installato, e il modello Class Library può proporre .NET 11, quindi controlla.

## Aggiungere il riferimento {#add-the-reference}

1. Fai clic con il pulsante destro sul progetto `App` e scegli **Aggiungi riferimento**, oppure selezionalo e scegli **Progetto > Aggiungi riferimento**.
2. Nella finestra **Aggiungi riferimento - App**, la scheda **Progetti** elenca gli altri progetti della soluzione. Seleziona la casella di `Lib`.
3. Scegli **Aggiungi**.

Ora `App.csproj` ha una riga `<ProjectReference Include="../Lib/Lib.csproj" />`. La scheda **Sfoglia** aggiunge invece un assembly dal disco. Se la soluzione non ha altri progetti, la scheda **Progetti** lo dice.

## Usarla ed eseguire {#use-it-and-run}

Sostituisci il codice di `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Scegli **Compila > Compila soluzione**. La compilazione crea prima `Lib` e poi `App`, perché `App` vi fa riferimento. Esegui `App` con **Debug > Esegui senza debugger**. Il programma stampa `Hello, OpenDevelop!`.

## Quale progetto si avvia {#which-project-starts}

Esecuzione e debug avviano il progetto di avvio, qui `App`. Una libreria non può essere avviata. Per cambiare il progetto di avvio, o avviare più programmi insieme, vedi [Il progetto di avvio](projects.md#the-startup-project).
