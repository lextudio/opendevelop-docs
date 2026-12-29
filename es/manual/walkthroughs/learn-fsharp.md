<!-- Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE. -->

# Aprender F#

Pruebe una línea al momento y después escriba un programa pequeño con una unión, dos archivos y un punto de interrupción.

Esta es la guía paso a paso **Aprender F#** del IDE. En él, **Ayuda > Guías paso a paso** muestra los mismos pasos y marca lo que ya ha hecho. No está en la versión web.

## 1. Abrir F# Interactive {#interactive}

F# Interactive ejecuta el código a medida que lo escribe, sin proyecto. Se abre en el panel «Terminal».

Botón en el IDE: **F# Interactive**

## 2. Probar algunas líneas {#try}

Escriba estas líneas en F# Interactive y pulse Entrar después de cada una:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Las respuestas son 3 y 55. Dos signos de punto y coma terminan lo que escribe, y \|> pasa un valor a la función siguiente. Después marque este paso como hecho.

## 3. Crear un programa en F# {#create}

Elija Archivo > Nuevo > Solución. En la ventana, elija «Aplicación de consola» (Console App), ponga el lenguaje en F#, escriba un nombre y cree la solución.

## 4. Escriba el programa {#write}

Abra Program.fs desde el panel «Proyectos» y sustituya su texto por estas líneas:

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

Shape es una unión: un valor suyo es un círculo o un rectángulo. match tiene una línea para cada caso.

## 5. Ejecutar el programa {#run}

Pulse F5. El panel «Terminal» muestra las dos formas y sus áreas, 3.1 y 6.0.

## 6. Dejar que el compilador encuentre lo que falta {#case}

Añada esta línea debajo de la que contiene Circle of radius:

```fsharp
    | Square of side: float
```

OpenDevelop advierte ahora en match: falta el caso Square. Añada esta línea debajo de la que contiene \| Circle radius y la advertencia desaparecerá:

```fsharp
    | Square side -> side * side
```

Después marque este paso como hecho.

## 7. Usar dos archivos {#files}

Haga clic con el botón derecho en el proyecto, elija Agregar > Nuevo elemento y cree un archivo vacío llamado Shapes.fs. Mueva a él todo lo que está encima de la línea del for y ponga esto al principio:

```fsharp
module Shapes
```

La primera línea de Program.fs pasa a ser:

```fsharp
open Shapes
```

F# compila los archivos en el orden del panel «Proyectos», así que Shapes.fs tiene que estar encima de Program.fs. «Mover Arriba» y «Mover Abajo», en el menú contextual de un archivo, cambian el orden. Después marque este paso como hecho.

## 8. Detenerse en un punto de interrupción {#breakpoint}

Haga clic en el margen a la izquierda de la línea con \| Circle radius para poner un punto de interrupción y pulse F5. Cuando el programa se detenga, señale radius o mire en el panel «Variables locales» (Ver > Depurar > Variables locales). F10 pasa a la línea siguiente y F5 continúa.

## 9. Seguir aprendiendo {#more}

El manual explica qué funciona en los proyectos de F# y cómo probar y dar formato al código.

[Abrir el manual](../../../manual/fsharp.md)

## Más información {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
