<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Lær F#

Prøv en linje med en gang, og skriv så et lite program med en union, to filer og et bruddpunkt.

Dette er gjennomgangen **Lær F#** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Åpne F# Interactive {#interactive}

F# Interactive kjører koden etter hvert som du skriver den inn, uten et prosjekt. Det åpnes i panelet "Terminal".

Knapp i IDE-en: **F# Interactive**

## 2. Prøv noen linjer {#try}

Skriv inn disse linjene i F# Interactive og trykk på Enter etter hver av dem:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Svarene er 3 og 55. To semikolon avslutter det du skriver inn, og \|> sender en verdi videre til neste funksjon. Merk deretter trinnet som fullført.

## 3. Opprett et F#-program {#create}

Velg "Fil > Ny > Løsning". I vinduet velger du "Console App", setter språket til F#, skriver inn et navn og oppretter løsningen.

## 4. Skriv programmet {#write}

Åpne Program.fs fra panelet "Prosjekter" og erstatt teksten med disse linjene:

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

Shape er en union: en verdi av denne typen er enten en sirkel eller et rektangel. match har en linje for hvert tilfelle.

## 5. Kjør programmet {#run}

Trykk på F5. Panelet "Terminal" viser de to formene og arealene deres, 3.1 og 6.0.

## 6. La kompilatoren finne det som mangler {#case}

Legg til denne linjen under den med Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop gir nå en advarsel ved match: tilfellet Square mangler. Legg til denne linjen under den med \| Circle radius, så forsvinner advarselen:

```fsharp
    | Square side -> side * side
```

Merk deretter trinnet som fullført.

## 7. Bruk to filer {#files}

Høyreklikk på prosjektet, velg "Legg til > Nytt element" og opprett en tom fil med navnet Shapes.fs. Flytt alt over linjen med for til den, og sett dette øverst:

```fsharp
module Shapes
```

Den første linjen i Program.fs blir:

```fsharp
open Shapes
```

F# kompilerer filene i samme rekkefølge som i panelet "Prosjekter", så Shapes.fs må stå over Program.fs. "Flytt opp" og "Flytt ned" i hurtigmenyen til en fil endrer rekkefølgen. Merk deretter trinnet som fullført.

## 8. Stopp ved et bruddpunkt {#breakpoint}

Klikk i margen til venstre for linjen med \| Circle radius for å sette et bruddpunkt, og trykk på F5. Når programmet stopper, peker du på radius eller ser i panelet "Lokale variabler" ("Vis > Feilsøking > Lokale variabler"). F10 går til neste linje, F5 fortsetter.

## 9. Lær mer {#more}

Håndboken forteller hva som virker i F#-prosjekter, og hvordan du tester og formaterer koden.

[Åpne håndboken](../../../manual/fsharp.md)

## Les mer {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
