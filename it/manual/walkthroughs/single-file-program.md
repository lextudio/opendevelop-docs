<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# C# in un solo file

Scrivi, esegui ed effettua il debug di un programma senza progetto.

Questa è la guida passo passo **C# in un solo file** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Crea il file {#create}

Scegli "C# File-Based App" e salva il file come hello.cs in una cartella vuota.

Pulsante nell’IDE: **Nuovo file**

## 2. Scrivi il programma {#write}

Sostituisci il testo del file con queste righe e salvalo:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Eseguilo {#run}

Fai clic con il pulsante destro nell'editor e scegli "Esegui app basata su file", oppure usa questo pulsante. L'output è nel riquadro "Terminale".

Pulsante nell’IDE: **Esegui app basata su file**

## 4. Fermati a un punto di interruzione {#breakpoint}

Fai clic nel margine a sinistra della riga con Console.WriteLine per impostare un punto di interruzione, poi avvia il debugger con questo pulsante. Quando il programma si ferma, guarda i e name nel riquadro "Variabili locali" (Visualizza > Debug > Variabili locali). F10 passa alla riga successiva, F5 continua.

Pulsante nell’IDE: **Esegui debug app basata su file**

## 5. Passagli un argomento {#arguments}

Scegli Debug > Impostazioni di avvio dell'app basata su file. Nel file che si apre, imposta gli argomenti, salvalo ed esegui di nuovo il programma:

```json
"commandLineArgs": "Ada"
```

## 6. Usa un pacchetto NuGet {#package}

Metti queste due righe all'inizio di hello.cs:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Aggiungi questa riga alla fine ed esegui di nuovo il programma:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Trasformalo in un progetto {#convert}

Quando il programma non sta più in un solo file, questo pulsante scrive un progetto in una cartella accanto. Il tuo file resta com'è.

Pulsante nell’IDE: **Converti app basata su file in progetto**

## Altre informazioni {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Progetti e soluzioni](../projects.md#file-based-apps)
