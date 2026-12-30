<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Impara C#

Scrivi un piccolo programma, eseguilo e osservalo passo passo.

Questa è la guida passo passo **Impara C#** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato.

## 1. Crea un programma console {#create}

Scegli "App console" (Console App), inserisci un nome e crea la soluzione.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Scrivi le prime righe {#write}

Apri Program.cs dal riquadro "Progetti" e sostituisci il testo con queste righe:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Esegui il programma {#run}

Premi F5. Il programma chiede il tuo nome nel riquadro "Terminale". Fai clic lì, scrivi il tuo nome e premi Invio.

Pulsante nell’IDE: **Avvia debug**

## 4. Ripeti qualcosa {#loop}

Aggiungi un ciclo alla fine e premi di nuovo F5:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

Cambia il 3 con un altro numero e guarda cosa succede. Poi segna questo passaggio come completato.

## 5. Osserva il programma al lavoro {#breakpoint}

Fai clic nel margine a sinistra della riga del ciclo per impostare un punto di interruzione e premi F5. Il programma si ferma lì. Punta su i o name per vederne il valore e premi F5 per continuare.

## 6. Continua a imparare {#more}

La panoramica di C# di Microsoft spiega il linguaggio passo passo. Puoi provare gli esempi in questo progetto.

[Apri la panoramica di C#](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Altre informazioni {#read-more}

- [Il tuo primo progetto](../first-project.md)
- [Debug](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
