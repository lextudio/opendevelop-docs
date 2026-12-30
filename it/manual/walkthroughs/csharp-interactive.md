<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Prova subito C#

Esegui singole righe di C# senza un progetto e invia codice da un file.

Questa è la guida passo passo **Prova subito C#** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Apri C# Interactive {#open}

C# Interactive si apre nel riquadro "Terminale" ed esegue ogni riga man mano che la inserisci.

Pulsante nell’IDE: **C# Interactive**

## 2. Guarda i valori {#values}

Inserisci queste righe e premi Invio dopo ognuna:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

La seconda riga mostra 55. Senza un punto e virgola alla fine, C# Interactive mostra il valore della riga.

Poi segna questo passaggio come completato.

## 3. Scrivi una funzione {#function}

Inserisci queste righe. Un inserimento incompleto continua nella riga successiva:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

L'ultima riga mostra "cba". Ciò che definisci resta disponibile per le righe successive.

Poi segna questo passaggio come completato.

## 4. Invia codice da un file {#send}

Apri un file C#, seleziona alcune righe e premi Alt+Invio. C# Interactive le esegue. Non conosce gli altri file del progetto, né i suoi pacchetti.

Poi segna questo passaggio come completato.

## 5. Conosci i comandi {#commands}

\#help elenca i comandi, #reset dimentica tutto, Tab completa un nome, Alt+Freccia su richiama un inserimento precedente e Ctrl+C ferma il codice che dura troppo.

Poi segna questo passaggio come completato.

## Altre informazioni {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
