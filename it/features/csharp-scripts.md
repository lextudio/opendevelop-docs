---
title: 'Eseguire e fare il debug di un singolo file C# senza progetto'
description: Apri un file .cs, premi F5 e viene eseguito con i punti di interruzione. Non serve alcun progetto. Con le finestre C# e F# Interactive, su Windows, macOS e Linux.
---

# File C# senza progetto

Per un piccolo strumento o una prova veloce non servono né una soluzione né un progetto. Apri un file `.cs` in OpenDevelop e premi F5. Il programma si avvia e si ferma ai tuoi punti di interruzione.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Questa pagina riguarda la versione 6.0.0 e successive.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [C# in un solo file](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Eseguire e fare il debug di un file {#run}

Apri la cartella del file, poi il file.

| Per fare questo | Premi |
|---|---|
| Fare il debug del file, con punti di interruzione e variabili | F5 |
| Eseguirlo nel riquadro **Terminale** | Ctrl+F5 (Alt+F5 su macOS) |

Il file deve contenere istruzioni di primo livello o un metodo statico `Main`, e non deve esserci alcun progetto C# nella sua cartella o in una cartella superiore. Viene eseguito come `dotnet run` esegue un file, quindi serve il .NET SDK 10 o successivo.

### Passare argomenti {#arguments}

Scegli **Debug > Impostazioni di avvio dell'app basata su file**. OpenDevelop scrive un file accanto al programma, ad esempio `hello.run.json` per `hello.cs`, e lo apre. Inserisci gli argomenti in `commandLineArgs`. Li usano sia F5 sia Ctrl+F5, e anche `dotnet run`.

### Senza una cartella {#no-folder}

Senza una cartella aperta, o mentre è aperta una soluzione, fai clic con il pulsante destro nell'editor e scegli **Esegui debug app basata su file** o **Esegui app basata su file**.

## Provare qualche riga {#interactive}

**Visualizza > C# Interactive** e **Visualizza > F# Interactive** aprono una finestra che esegue il codice man mano che lo immetti. Puoi anche restare nel tuo file: premi **Alt+Enter** e la riga del cursore viene eseguita nella finestra. Premi di nuovo per la riga successiva.

```text
> var a = 20;
> a + 1
21
```

[C# e F# Interactive](../manual/interactive.md) elenca i comandi.

## Quale usare {#choose}

| Se vuoi | Usa |
|---|---|
| Provare un'espressione o qualche riga | C# o F# Interactive |
| Scrivere un piccolo programma e fermarti ai punti di interruzione | Un file `.cs` e F5 |
| Lavorare con più file, test o un'interfaccia utente | [Un progetto](../manual/first-project.md) |

Quando un file diventa troppo grande, scegli **Compila > Converti app basata su file in progetto**. OpenDevelop scrive un progetto in una cartella accanto al file e conserva il file.

## Da sapere {#good-to-know}

- C# Interactive non conosce il tuo progetto né i suoi pacchetti.
- F# ha la finestra interattiva, ma un singolo file F# non si avvia con F5.
- Ho provato il programma precedente con un punto di interruzione e un argomento, ed entrambe le finestre interattive, su macOS con Apple silicon, tramite l'automazione dell'IDE. Non ho provato Windows e Linux.

I dettagli sono in [App C# basate su file](../manual/projects.md#file-based-apps) nel manuale. Passo successivo: [installare OpenDevelop](../manual/installation.md).
