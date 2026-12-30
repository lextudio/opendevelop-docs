<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Naučte se F#

Hned vyzkoušejte jeden řádek a potom napište malý program se sjednocením, dvěma soubory a zarážkou.

Toto je průvodce **Naučte se F#** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali. Ve webové verzi není.

## 1. Otevřete F# Interactive {#interactive}

F# Interactive spouští kód hned po zadání, bez projektu. Otevře se v panelu „Terminál“.

Tlačítko v IDE: **F# Interactive**

## 2. Vyzkoušejte několik řádků {#try}

Zadejte tyto řádky do F# Interactive a po každém stiskněte Enter:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Odpovědi jsou 3 a 55. Dva středníky ukončují zadání a \|> předává hodnotu další funkci. Potom tento krok označte jako hotový.

## 3. Vytvořte program v F# {#create}

Vyberte Soubor > Nový > Řešení. V okně vyberte „Konzolová aplikace“ (Console App), nastavte jazyk na F#, zadejte název a vytvořte řešení.

## 4. Napište program {#write}

Otevřete Program.fs z panelu „Projekty“ a nahraďte jeho text těmito řádky:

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

Shape je sjednocení: jeho hodnota je buď kruh, nebo obdélník. match má řádek pro každý případ.

## 5. Spusťte program {#run}

Stiskněte F5. Panel „Terminál“ ukáže oba tvary a jejich obsahy, 3.1 a 6.0.

## 6. Nechte kompilátor najít, co chybí {#case}

Přidejte tento řádek pod řádek s Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop teď u match varuje: chybí případ Square. Přidejte tento řádek pod řádek s \| Circle radius a varování zmizí:

```fsharp
    | Square side -> side * side
```

Potom tento krok označte jako hotový.

## 7. Použijte dva soubory {#files}

Klikněte pravým tlačítkem na projekt, vyberte Přidat > Nová položka a vytvořte prázdný soubor s názvem Shapes.fs. Přesuňte do něj všechno nad řádkem s for a na jeho začátek dejte toto:

```fsharp
module Shapes
```

První řádek Program.fs bude:

```fsharp
open Shapes
```

F# kompiluje soubory v pořadí panelu „Projekty“, takže Shapes.fs musí být nad Program.fs. Pořadí mění „Posunout nahoru“ a „Posunout dolů“ v místní nabídce souboru. Potom tento krok označte jako hotový.

## 8. Zastavte se na zarážce {#breakpoint}

Kliknutím na okraj vlevo od řádku s \| Circle radius nastavte zarážku a stiskněte F5. Až se program zastaví, ukažte na radius nebo se podívejte do panelu „Lokální proměnné“ (Zobrazení > Ladění > Lokální proměnné). F10 přejde na další řádek, F5 pokračuje.

## 9. Učte se dál {#more}

Manuál říká, co funguje v projektech F# a jak kód testovat a formátovat.

[Otevřít manuál](../../../manual/fsharp.md)

## Další informace {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
