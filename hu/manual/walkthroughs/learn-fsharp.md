<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Ismerkedés az F# nyelvvel

Próbáljon ki azonnal egy sort, majd írjon egy kis programot unióval, két fájllal és egy törésponttal.

Ez az IDE **Ismerkedés az F# nyelvvel** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Az F# Interactive megnyitása {#interactive}

Az F# Interactive projekt nélkül, azonnal futtatja a beírt kódot. A „Terminál” panelen nyílik meg.

Gomb az IDE-ben: **F# Interactive**

## 2. Néhány sor kipróbálása {#try}

Írja be ezeket a sorokat az F# Interactive ablakába, és mindegyik után nyomja le az Entert:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

A válasz 3 és 55. Két pontosvessző zárja le a bevitelt, a \|> pedig továbbad egy értéket a következő függvénynek. Ezután jelölje késznek ezt a lépést.

## 3. F#-program létrehozása {#create}

Válassza a Fájl > Új > Megoldás parancsot. Az ablakban válassza a „Console App” sablont, állítsa a nyelvet F#-ra, adjon meg egy nevet, és hozza létre a megoldást.

## 4. Írja meg a programot {#write}

Nyissa meg a Program.fs fájlt a „Projektek” panelről, és cserélje le a szövegét ezekre a sorokra:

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

A Shape egy unió: egy értéke vagy kör, vagy téglalap. A match minden esethez tartalmaz egy sort.

## 5. A program futtatása {#run}

Nyomja le az F5 billentyűt. A „Terminál” panel mutatja a két alakzatot és a területüket: 3.1 és 6.0.

## 6. A hiányzó eset megtalálása a fordítóval {#case}

Írja be ezt a sort a Circle of radius sora alá:

```fsharp
    | Square of side: float
```

Az OpenDevelop most figyelmeztet a match szónál: hiányzik a Square eset. Írja be ezt a sort a \| Circle radius sora alá, és a figyelmeztetés eltűnik:

```fsharp
    | Square side -> side * side
```

Ezután jelölje késznek ezt a lépést.

## 7. Két fájl használata {#files}

Kattintson a jobb gombbal a projektre, válassza a Hozzáadás > Új elem parancsot, és hozzon létre egy üres fájlt Shapes.fs néven. Helyezzen át bele mindent, ami a for sora fölött van, és írja ezt az elejére:

```fsharp
module Shapes
```

A Program.fs első sora ez lesz:

```fsharp
open Shapes
```

Az F# a „Projektek” panel sorrendjében fordítja a fájlokat, ezért a Shapes.fs fájlnak a Program.fs fölött kell lennie. A sorrendet a fájl helyi menüjének „Fel” és „Le” parancsa módosítja. Ezután jelölje késznek ezt a lépést.

## 8. Álljon meg egy töréspontnál {#breakpoint}

Kattintson a margóra a \| Circle radius sorától balra, hogy töréspontot állítson be, és nyomja le az F5 billentyűt. Amikor a program megáll, mutasson a radius szóra, vagy nézze meg a „Helyi változók” panelt (Nézet > Hibakeresés > Helyi változók). Az F10 a következő sorra lép, az F5 folytatja.

## 9. További tanulás {#more}

A kézikönyv leírja, mi működik az F#-projektekben, és hogyan tesztelheti és formázhatja a kódot.

[Kézikönyv megnyitása](../../../manual/fsharp.md)

## További információ {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
