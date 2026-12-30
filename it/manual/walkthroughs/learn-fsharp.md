<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Impara F#

Prova subito una riga, poi scrivi un piccolo programma con un'unione, due file e un punto di interruzione.

Questa è la guida passo passo **Impara F#** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato. Non è disponibile nella versione web.

## 1. Apri F# Interactive {#interactive}

F# Interactive esegue il codice man mano che lo inserisci, senza un progetto. Si apre nel riquadro "Terminale".

Pulsante nell’IDE: **F# Interactive**

## 2. Prova alcune righe {#try}

Inserisci queste righe in F# Interactive e premi Invio dopo ognuna:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Le risposte sono 3 e 55. Due punti e virgola terminano ciò che inserisci, e \|> passa un valore alla funzione successiva. Poi segna questo passaggio come completato.

## 3. Crea un programma F# {#create}

Scegli File > Nuovo > Soluzione. Nella finestra, scegli "App console" (Console App), imposta il linguaggio su F#, inserisci un nome e crea la soluzione.

## 4. Scrivi il programma {#write}

Apri Program.fs dal riquadro "Progetti" e sostituisci il testo con queste righe:

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape è un'unione: un suo valore è un cerchio oppure un rettangolo. match ha una riga per ogni caso.

## 5. Esegui il programma {#run}

Premi F5. Il riquadro "Terminale" mostra le due forme e le loro aree, 3.1 e 6.0.

## 6. Lascia che il compilatore trovi ciò che manca {#case}

Aggiungi questa riga sotto quella con Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop ora mostra un avviso su match: manca il caso Square. Aggiungi questa riga sotto quella con \| Circle radius e l'avviso scompare:

```fsharp
    | Square side -> side * side
```

Poi segna questo passaggio come completato.

## 7. Usa due file {#files}

Fai clic con il pulsante destro sul progetto, scegli Aggiungi > Nuovo elemento e crea un file vuoto chiamato Shapes.fs. Spostaci tutto ciò che sta sopra la riga con for e metti questo all'inizio:

```fsharp
module Shapes
```

La prima riga di Program.fs diventa:

```fsharp
open Shapes
```

F# compila i file nell'ordine del riquadro "Progetti", quindi Shapes.fs deve stare sopra Program.fs. "Sposta su" e "Sposta giù", nel menu di scelta rapida di un file, cambiano l'ordine. Poi segna questo passaggio come completato.

## 8. Fermati a un punto di interruzione {#breakpoint}

Fai clic nel margine a sinistra della riga con \| Circle radius per impostare un punto di interruzione e premi F5. Quando il programma si ferma, punta su radius o guarda nel riquadro "Variabili locali" (Visualizza > Debug > Variabili locali). F10 passa alla riga successiva, F5 continua.

## 9. Continua a imparare {#more}

Il manuale dice che cosa funziona nei progetti F# e come testare e formattare il codice.

[Apri il manuale](../../../manual/fsharp.md)

## Altre informazioni {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
