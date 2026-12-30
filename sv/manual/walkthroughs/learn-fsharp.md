<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Lär dig F#

Prova en rad direkt och skriv sedan ett litet program med en union, två filer och en brytpunkt.

Det här är genomgången **Lär dig F#** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Öppna F# Interactive {#interactive}

F# Interactive kör koden allteftersom du matar in den, utan något projekt. Det öppnas i panelen "Terminal".

Knapp i IDE:n: **F# Interactive**

## 2. Prova några rader {#try}

Skriv in de här raderna i F# Interactive och tryck på Retur efter var och en:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Svaren är 3 och 55. Två semikolon avslutar det du matar in, och \|> skickar ett värde vidare till nästa funktion. Markera sedan steget som klart.

## 3. Skapa ett F#-program {#create}

Välj "Arkiv > Nytt > Lösning". Välj "Console App" i fönstret, ställ in språket på F#, ange ett namn och skapa lösningen.

## 4. Skriv programmet {#write}

Öppna Program.fs från panelen "Projekt" och ersätt texten med de här raderna:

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

Shape är en union: ett värde av den typen är antingen en cirkel eller en rektangel. match har en rad för varje fall.

## 5. Kör programmet {#run}

Tryck på F5. Panelen "Terminal" visar de två formerna och deras areor, 3.1 och 6.0.

## 6. Låt kompilatorn hitta det som saknas {#case}

Lägg till den här raden under den med Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop varnar nu vid match: fallet Square saknas. Lägg till den här raden under den med \| Circle radius så försvinner varningen:

```fsharp
    | Square side -> side * side
```

Markera sedan steget som klart.

## 7. Använd två filer {#files}

Högerklicka på projektet, välj "Lägg till > Nytt objekt" och skapa en tom fil med namnet Shapes.fs. Flytta allt ovanför raden med for till den och skriv det här överst:

```fsharp
module Shapes
```

Den första raden i Program.fs blir:

```fsharp
open Shapes
```

F# kompilerar filerna i samma ordning som i panelen "Projekt", så Shapes.fs måste ligga ovanför Program.fs. "Flytta upp" och "Flytta ned" på en fils snabbmeny ändrar ordningen. Markera sedan steget som klart.

## 8. Stanna vid en brytpunkt {#breakpoint}

Klicka i marginalen till vänster om raden med \| Circle radius för att sätta en brytpunkt och tryck på F5. När programmet stannar pekar du på radius eller tittar i panelen "Lokala variabler" ("Visa > Felsök > Lokala variabler"). F10 går till nästa rad, F5 fortsätter.

## 9. Lär dig mer {#more}

Handboken berättar vad som fungerar i F#-projekt och hur du testar och formaterar koden.

[Öppna handboken](../../../manual/fsharp.md)

## Läs mer {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
