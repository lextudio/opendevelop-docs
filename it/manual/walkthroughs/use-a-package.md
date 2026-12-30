<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Usa un pacchetto NuGet

Trova una libreria scritta da altri, aggiungila al tuo programma e usala.

Questa è la guida passo passo **Usa un pacchetto NuGet** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato.

## 1. Crea un programma {#create}

Scegli File > Nuovo > Soluzione. Nella finestra, scegli "App console" (Console App), inserisci un nome e crea la soluzione.

## 2. Aggiungi un pacchetto {#add}

Cerca Humanizer.Core nella scheda "Disponibili" e seleziona la riga "Humanizer Locale (en)". A destra vedi l'ID Humanizer.Core, chi ha scritto il pacchetto e la sua licenza. Scegli "Aggiungi" nella riga.

Pulsante nell’IDE: **Gestisce i Pacchetti**

## 3. Guarda che cosa è cambiato {#look}

Fai clic con il pulsante destro sul progetto e scegli "Modifica file di progetto". Una riga con PackageReference indica il pacchetto e la sua versione. Chiunque compili il progetto ottiene lo stesso pacchetto.

Poi segna questo passaggio come completato.

## 4. Usalo {#use}

Sostituisci il testo di Program.cs (Program.vb) con queste righe:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Poi segna questo passaggio come completato.

## 5. Esegui il programma {#run}

Premi F5. Il programma stampa "3 hours ago" e "5 cases".

## 6. Tienilo aggiornato {#update}

"Gestisce i Pacchetti" elenca i pacchetti del progetto nella scheda "Installati", dove puoi rimuoverne uno. La scheda "Aggiornamenti" mostra le versioni più recenti.

Poi segna questo passaggio come completato.

## Altre informazioni {#read-more}

- [NuGet packages](../../../manual/packages.md)
