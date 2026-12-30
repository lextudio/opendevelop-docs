<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Il tuo primo programma console

Scrivi un gioco in cui si indovina un numero, gioca e guardaci dentro.

Questa è la guida passo passo **Il tuo primo programma console** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato.

## 1. Crea un programma console {#create}

Scegli "App console" (Console App), inserisci un nome e crea la soluzione.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Scrivi il gioco {#write}

Apri Program.cs dal riquadro "Progetti" e sostituisci il testo con queste righe:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Un numero da 1 a 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Troppo piccolo" : guess > secret ? "Troppo grande" : "Giusto!");
}
```

## 3. Esegui il programma {#run}

Premi F5. Il programma chiede un numero nel riquadro "Terminale". Fai clic lì, scrivi un numero e premi Invio, finché non è quello giusto.

Pulsante nell’IDE: **Avvia debug**

## 4. Fermati a un punto di interruzione {#breakpoint}

Fai clic nel margine a sinistra della riga con int.TryParse per impostare un punto di interruzione e premi F5. Il programma si ferma su questa riga. Punta su secret e conoscerai il numero prima di indovinare. F5 continua, F10 passa alla riga successiva.

## Altre informazioni {#read-more}

- [Il tuo primo progetto](../first-project.md)
- [Debug](../debugging.md)
