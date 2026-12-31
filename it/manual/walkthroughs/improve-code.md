<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Leggi e migliora il codice

Orientati nel codice, rinomina un metodo ovunque e lascia che l'editor modifichi il codice per te.

Questa è la guida passo passo **Leggi e migliora il codice** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato.

## 1. Crea un programma {#create}

Crea un programma console in C# e sostituisci il testo di Program.cs con queste righe:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Vai alla definizione {#definition}

Tieni premuto Ctrl e fai clic su Sum nella riga che inizia con Console. Il cursore va al metodo. F12 fa la stessa cosa.

Poi segna questo passaggio come completato.

## 3. Trova dove viene usato qualcosa {#references}

Metti il cursore su items e premi Maiusc+F12. Il riquadro "Risultati della ricerca" elenca ogni uso nella soluzione. Un doppio clic ti porta lì.

Poi segna questo passaggio come completato.

## 4. Rinomina un metodo {#rename}

Metti il cursore su Sum, premi Ctrl+R, Ctrl+R e inserisci Total. Cambia anche la chiamata, in ogni file della soluzione.

Poi segna questo passaggio come completato.

## 5. Usa la lampadina {#bulb}

Metti il cursore su foreach. Appare una lampadina; fai clic su di essa per vedere che cosa l'editor può modificare per te, per esempio trasformare il ciclo in un ciclo for. Ctrl+Z annulla la modifica.

Poi segna questo passaggio come completato.

## 6. Metti in ordine {#format}

Togli alcuni spazi all'inizio delle righe e premi Ctrl+K, Ctrl+D. L'editor li rimette. Strumenti > Opzioni > Editor di testo > Comportamento può farlo a ogni salvataggio.

Poi segna questo passaggio come completato.

## Altre informazioni {#read-more}

- [Modificare il codice](../editor.md)
