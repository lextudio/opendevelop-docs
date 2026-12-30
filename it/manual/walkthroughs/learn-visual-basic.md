<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Impara Visual Basic

Scrivi un piccolo programma, guardalo al lavoro e dai al prossimo una finestra.

Questa è la guida passo passo **Impara Visual Basic** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato.

## 1. Crea un programma console {#create}

Scegli "App console" (Console App), imposta il linguaggio su VB, inserisci un nome e crea la soluzione.

Pulsante nell’IDE: **Nuova soluzione**

## 2. Scrivi le prime righe {#write}

Apri Program.vb dal riquadro "Progetti" e sostituisci il testo con queste righe:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Esegui il programma {#run}

Premi F5. Il programma chiede il tuo nome nel riquadro "Terminale". Fai clic lì, scrivi il tuo nome e premi Invio.

Pulsante nell’IDE: **Avvia debug**

## 4. Ripeti qualcosa {#loop}

Aggiungi un ciclo sopra End Sub e premi di nuovo F5:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

Cambia il 3 con un altro numero e guarda cosa succede. Poi segna questo passaggio come completato.

## 5. Osserva il programma al lavoro {#breakpoint}

Fai clic nel margine a sinistra della riga del ciclo per impostare un punto di interruzione e premi F5. Il programma si ferma lì. Punta su i o name per vederne il valore e premi F5 per continuare.

## 6. Crea un programma con una finestra {#window}

Ferma il programma con Maiusc+F5. Poi crea un'altra soluzione: scegli "OpenAvalon Windows Forms App" e il linguaggio VB. Funziona su Windows, macOS e Linux.

Pulsante nell’IDE: **Nuova soluzione**

## 7. Fai fare qualcosa a un pulsante {#button}

Apri Form1.vb e trascina un Button dal riquadro "Casella degli strumenti" sul form. Fai doppio clic su di esso: l'editor apre il metodo per il suo clic. Scrivi questa riga sopra End Sub, premi F5 e fai clic sul tuo pulsante:

```vb
        MessageBox.Show("Hello!")
```

## 8. Continua a imparare {#more}

Il manuale dice di più su Visual Basic con WPF e Windows Forms.

[Apri il manuale](../../../manual/vb-fsharp-desktop.md)

## Altre informazioni {#read-more}

- [Il tuo primo progetto](../first-project.md)
