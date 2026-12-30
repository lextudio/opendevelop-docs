<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# F# leren

Probeer meteen een regel en schrijf daarna een klein programma met een union, twee bestanden en een onderbrekingspunt.

Dit is de rondleiding **F# leren** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. F# Interactive openen {#interactive}

F# Interactive voert code uit zodra u die invoert, zonder project. Het wordt geopend in het venster "Terminal".

Knop in de IDE: **F# Interactive**

## 2. Enkele regels proberen {#try}

Voer deze regels in F# Interactive in en druk na elke regel op Enter:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

De antwoorden zijn 3 en 55. Twee puntkomma's sluiten uw invoer af en \|> geeft een waarde door aan de volgende functie. Markeer deze stap daarna als voltooid.

## 3. Een F#-programma maken {#create}

Kies "Bestand > Nieuw > Oplossing". Kies in het venster "Console App", stel de taal in op F#, voer een naam in en maak de oplossing.

## 4. Schrijf het programma {#write}

Open Program.fs vanuit het venster "Projecten" en vervang de tekst door deze regels:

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

Shape is een union: een waarde ervan is een cirkel of een rechthoek. match heeft een regel voor elk geval.

## 5. Het programma uitvoeren {#run}

Druk op F5. Het venster "Terminal" toont de twee vormen en hun oppervlakten, 3.1 en 6.0.

## 6. De compiler laten vinden wat ontbreekt {#case}

Voeg deze regel toe onder de regel met Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop geeft nu een waarschuwing bij match: het geval Square ontbreekt. Voeg deze regel toe onder de regel met \| Circle radius en de waarschuwing verdwijnt:

```fsharp
    | Square side -> side * side
```

Markeer deze stap daarna als voltooid.

## 7. Twee bestanden gebruiken {#files}

Klik met de rechtermuisknop op het project, kies "Toevoegen > Nieuw item" en maak een leeg bestand met de naam Shapes.fs. Verplaats alles boven de regel met for daarheen en zet dit bovenaan:

```fsharp
module Shapes
```

De eerste regel van Program.fs wordt:

```fsharp
open Shapes
```

F# compileert de bestanden in de volgorde van het venster "Projecten", dus Shapes.fs moet boven Program.fs staan. Met "Omhoog" en "Omlaag" in het contextmenu van een bestand wijzigt u de volgorde. Markeer deze stap daarna als voltooid.

## 8. Stoppen bij een onderbrekingspunt {#breakpoint}

Klik in de marge links van de regel met \| Circle radius om een onderbrekingspunt in te stellen en druk op F5. Wijs radius aan als het programma stopt, of kijk in het venster "Lokale variabelen" ("Weergave > Foutopsporing > Lokale variabelen"). F10 gaat naar de volgende regel, F5 gaat door.

## 9. Verder leren {#more}

De handleiding vertelt wat er in F#-projecten werkt en hoe u de code test en opmaakt.

[Handleiding openen](../../../manual/fsharp.md)

## Meer lezen {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
