<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Învățați F#

Încercați imediat o linie, apoi scrieți un program mic cu o uniune, două fișiere și un punct de întrerupere.

Acesta este ghidul pas cu pas **Învățați F#** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Deschideți F# Interactive {#interactive}

F# Interactive rulează codul pe măsură ce îl introduceți, fără proiect. Se deschide în panoul „Terminal”.

Buton în IDE: **F# Interactive**

## 2. Încercați câteva linii {#try}

Introduceți aceste linii în F# Interactive și apăsați Enter după fiecare:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Răspunsurile sunt 3 și 55. Două caractere punct și virgulă încheie ceea ce introduceți, iar \|> transmite o valoare funcției următoare. Apoi marcați acest pas ca terminat.

## 3. Creați un program în F# {#create}

Alegeți „Fișier > Nou > Soluție”. În fereastră, alegeți „Console App”, setați limbajul la F#, introduceți un nume și creați soluția.

## 4. Scrieți programul {#write}

Deschideți Program.fs din panoul „Proiecte” și înlocuiți textul cu aceste linii:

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

Shape este o uniune: o valoare de acest tip este fie un cerc, fie un dreptunghi. match are câte o linie pentru fiecare caz.

## 5. Rulați programul {#run}

Apăsați F5. Panoul „Terminal” arată cele două forme și ariile lor, 3.1 și 6.0.

## 6. Lăsați compilatorul să găsească ce lipsește {#case}

Adăugați această linie sub cea cu Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop afișează acum un avertisment la match: lipsește cazul Square. Adăugați această linie sub cea cu \| Circle radius, iar avertismentul dispare:

```fsharp
    | Square side -> side * side
```

Apoi marcați acest pas ca terminat.

## 7. Folosiți două fișiere {#files}

Faceți clic dreapta pe proiect, alegeți „Adăugare > Element nou” și creați un fișier gol cu numele Shapes.fs. Mutați în el tot ce se află deasupra liniei cu for și puneți această linie la început:

```fsharp
module Shapes
```

Prima linie din Program.fs devine:

```fsharp
open Shapes
```

F# compilează fișierele în ordinea din panoul „Proiecte”, așa că Shapes.fs trebuie să fie deasupra lui Program.fs. „Mută în sus” și „Mută în jos” din meniul contextual al unui fișier schimbă ordinea. Apoi marcați acest pas ca terminat.

## 8. Opriți-vă la un punct de întrerupere {#breakpoint}

Faceți clic pe marginea din stânga liniei cu \| Circle radius pentru a pune un punct de întrerupere și apăsați F5. Când programul se oprește, indicați radius sau priviți în panoul „Variabile locale” („Vizualizare > Depanare > Variabile locale”). F10 trece la linia următoare, F5 continuă.

## 9. Învățați mai departe {#more}

Manualul spune ce funcționează în proiectele F# și cum se testează și se formatează codul.

[Deschide manualul](../../../manual/fsharp.md)

## Mai multe informații {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
