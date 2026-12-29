<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Learn F#

Try a line at once, then write a small program with a union, two files and a breakpoint.

This is the walkthrough **Learn F#** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Open F# Interactive {#interactive}

F# Interactive runs code as you enter it, without a project. It opens in the Terminal pad.

Button in the IDE: **F# Interactive**

## 2. Try some lines {#try}

Enter these lines in F# Interactive and press Enter after each one:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

The answers are 3 and 55. Two semicolons end what you enter, and \|> passes a value on to the next function. Then mark this step as done.

## 3. Create an F# program {#create}

Choose File > New > Solution. In the window, choose Console App, set the language to F#, enter a name and create the solution.

## 4. Write the program {#write}

Open Program.fs from the Projects pad and replace its text with these lines:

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

Shape is a union: a value of it is either a circle or a rectangle. match has a line for each case.

## 5. Run the program {#run}

Press F5. The Terminal pad shows the two shapes and their areas, 3.1 and 6.0.

## 6. Let the compiler find what is missing {#case}

Add this line below the one with Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop now warns at match: the case Square is missing. Add this line below the one with \| Circle radius, and the warning goes away:

```fsharp
    | Square side -> side * side
```

Then mark this step as done.

## 7. Use two files {#files}

Right-click the project, choose Add > New Item and create an empty file named Shapes.fs. Move everything above the for line into it, and put this at its top:

```fsharp
module Shapes
```

The first line of Program.fs becomes:

```fsharp
open Shapes
```

F# compiles the files in the order of the Projects pad, so Shapes.fs has to be above Program.fs. Move Up and Move Down in the context menu of a file change the order. Then mark this step as done.

## 8. Stop at a breakpoint {#breakpoint}

Click in the margin to the left of the line with \| Circle radius to set a breakpoint, and press F5. When the program stops, point at radius or look in the Local variables pad (View > Debug > Local variables). F10 goes to the next line, F5 continues.

## 9. Go on learning {#more}

The manual says what works in F# projects, and how to test and format the code.

[Open the manual](../fsharp.md)

## Read more {#read-more}

- [C# and F# Interactive](../interactive.md)
