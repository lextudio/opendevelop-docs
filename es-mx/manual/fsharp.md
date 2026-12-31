---
description: F# en OpenDevelop. Finalización de código, el orden de los archivos, referencias de C#, F# Interactive, scripts, pruebas y depuración, y lo que no funciona.
---

# Proyectos de F#

OpenDevelop abre, edita, compila, ejecuta y depura proyectos de F#. La compatibilidad con F# viene incluida y solo necesita el SDK de .NET. Esta página indica qué funciona y qué no.

| Parte | Compatibilidad |
|---|---|
| Proyectos y [plantillas](#create-a-project) | Sí |
| [Orden de los archivos](#file-order) | Sí, se muestra y se cambia en el panel **Proyectos** |
| [Finalización, errores, navegación, cambio de nombre](#edit-code) | Sí |
| [Referencias a proyectos de C#](#use-a-csharp-project) | Sí. El editor ve los cambios del código de C# después de compilar |
| [Formato](#format-code) | Con Fantomas, que instala usted |
| [F# Interactive](#interactive) | Sí |
| [Scripts (`.fsx`)](#scripts) | Parcialmente: se editan como otros archivos de F# y se envían a F# Interactive. F5 no los ejecuta |
| [Pruebas unitarias](#test) | Sí, con Microsoft.Testing.Platform |
| [Depuración](#debug) | Sí. Las expresiones se escriben en C#, con [tres operadores de F#](#expressions) |
| [Ventanas de WPF](vb-fsharp-desktop.md#events-in-an-f-window) | Sí, con el diseñador |
| Diseñador de Windows Forms | No. Escriba el formulario en código |
| [Analizadores](#analyzers) de otros paquetes | No en el editor |
| [Proveedores de tipos](#type-providers) | No probado con uno real |
| Recarga activa de código F# | No |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Aprender F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Crear un proyecto {#create-a-project}

Elija **Archivo > Nuevo > Solución** y ponga el cuadro de lenguaje en F#. La lista procede del SDK de .NET. El SDK 11 tiene estas plantillas para F#: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** y los proyectos de prueba de xUnit, NUnit y MSTest. OpenAvalon agrega una [aplicación de WPF y otra de Windows Forms](vb-fsharp-desktop.md#templates).

La página **Compilación** de las opciones del proyecto tiene las opciones del compilador de F#; consulte [Compilar](building.md#project-options).

## El orden de los archivos {#file-order}

F# compila los archivos de un proyecto en el orden del archivo de proyecto. Un archivo solo puede usar lo que hay en los archivos anteriores.

- El panel **Proyectos** enumera los archivos en este orden.
- Para cambiarlo, haga clic con el botón derecho en un archivo y elija **Mover arriba** o **Mover abajo**. Un archivo pasa por delante de su vecino, y de toda una carpeta si el vecino es una. Un archivo de una carpeta permanece en ella.
- Para crear un archivo, haga clic con el botón derecho en el proyecto y elija **Agregar > Nuevo elemento**, después **F# Source File (.fs)** o **F# Script (.fsx)**.
- Un archivo nuevo va por encima de los demás archivos de su carpeta. Muévalo hacia abajo si necesita alguno de ellos.

Si un nombre de otro archivo "no está definido", mire primero el orden. El editor sigue el orden nuevo sin necesidad de reiniciar.

## Editar código {#edit-code}

| Funciona | Notas |
|---|---|
| Finalización de código y ayuda de parámetros | También para tipos de proyectos y paquetes de C#. En una lista que se abrió sola, Espacio y Entrar no toman nada hasta que escriba una letra; Tabulador sí |
| Errores y advertencias mientras escribe | |
| Información al pasar el mouse | Tipo, documentación y ensamblado de un nombre |
| Ir a la definición, al tipo o a la implementación | También a FSharp.Core |
| Buscar referencias, resaltar, cambiar nombre | En todos los archivos del proyecto de F# |
| Llamadores de una función | |
| Tipos en la línea, como `: float` después de un nombre | [Sugerencias en línea](editor.md#hints-while-you-read) |
| Plegado, y código atenuado que `#if` excluye | |
| Líneas `open` sin usar y nombres sin usar en gris | |
| Bombilla | Agrega la línea `open` para un nombre desconocido, como `open System.Text` para `StringBuilder`, o sustituye el nombre por uno parecido. Agrega los casos que faltan de un `match`, los campos que faltan de un registro y los miembros de una interfaz. Quita los paréntesis innecesarios |
| Entrar | Después de una línea que termina en `=`, `->`, `then`, `do` o un corchete de apertura, la línea siguiente empieza un paso más a la derecha |

**Buscar símbolos base** y **Buscar símbolos derivados** no funcionan.

El conocimiento que el editor tiene de F# procede de un servidor de lenguaje, FsAutoComplete, que OpenDevelop incluye. No se inicia mientras la carpeta está en [Modo restringido](workspace-trust.md).

## Usar un proyecto de C# {#use-a-csharp-project}

Un proyecto de F# puede hacer referencia a un proyecto de C#. En un archivo de F#, la finalización de código, la información al pasar el mouse, la ayuda de parámetros y los errores conocen los tipos de C#. **Ir a definición** en un tipo o miembro así abre el archivo de C# de su solución, y lo mismo funciona con un proyecto de Visual Basic. **Paso a paso por instrucciones** también va de F# al archivo de C#.

**Compile después de cambiar el código de C#.** El editor lee la biblioteca compilada del proyecto de C#. Un método nuevo de C# "no está definido" en el archivo de F# hasta que compile.

## Dar formato al código {#format-code}

**Editar > Formato > Volver a dar formato** (Ctrl+K, Ctrl+D) necesita [Fantomas](https://fsprojects.github.io/fantomas/), el formateador de F#. Sin él no cambia nada, y un mensaje ofrece instalarlo. También puede instalarlo usted para una solución, en la carpeta de la solución:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Para tenerlo en todas las soluciones, use en su lugar `dotnet tool install --global fantomas`. Probé la primera forma, pero no la segunda, ni los botones del mensaje.

## F# Interactive {#interactive}

**Ver > F# Interactive** abre `dotnet fsi` en el panel **Terminal**. Seleccione código en un archivo de F# y presione Alt+Entrar para ejecutarlo allí. [C# y F# Interactive](interactive.md) tiene los detalles.

F# Interactive no conoce su proyecto. Cargue primero lo que necesite:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Scripts {#scripts}

Un archivo `.fsx` tiene finalización de código, información al pasar el mouse y marcas de errores, también fuera de un proyecto, y Alt+Entrar envía sus líneas a F# Interactive. F5 no lo inicia: el panel **Lista de errores** indica que no se admiten archivos sueltos. Para ejecutar todo el script, use el panel **Terminal**:

```bash
dotnet fsi script.fsx
```

No puede detenerse en un punto de interrupción en un script. Para eso, ponga el código en un proyecto de consola. C# ofrece más aquí: consulte [Aplicaciones de C# basadas en archivos](projects.md#file-based-apps).

## Probar {#test}

El panel **Pruebas unitarias** funciona con F# igual que con C#, si el proyecto de prueba usa [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform). Para un proyecto nuevo, elija **xUnit Test Project** y, en sus opciones, xUnit **v3**. Las pruebas son funciones de un módulo o miembros de una clase, y el panel muestra nombres como este tal como los escribió:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Dé al módulo un nombre distinto del proyecto. Con xUnit v3, un módulo `Tests` en un proyecto `Tests` detiene la compilación con el error FS0247.

## Depurar {#debug}

La [depuración](debugging.md) funciona como en C#: puntos de interrupción, puntos de interrupción en funciones, mensajes de registro, ejecución paso a paso, la pila de llamadas, el cambio de una variable y las excepciones. Las variables locales muestran los valores de F# como los escribe F#, por ejemplo:

| Valor | Se muestra como |
|---|---|
| Un registro | `{ Name = "Ada" Age = 36 }`, con sus campos debajo |
| Un caso de una unión | `Circle 1.0` |
| Una opción | `Some(Circle 1.0)` |
| Una lista | `Length = 2` |

Después de salir de una función paso a paso, también ve el valor que devolvió.

### Escribir expresiones en C# {#expressions}

**Inspección**, **Inspección rápida**, **Consola** y las condiciones de los puntos de interrupción leen C#, no F#. Hay tres operadores que son los de F# mientras el programa está en pausa en código de F#:

| Operador | Significado |
|---|---|
| `n = 2` | Compara, como en F#. `n == 2` también funciona |
| `n <> 2` | Distinto de. `n != 2` también funciona |
| `n <- 2` | Da a `n` el valor 2 |

Escriba todo lo demás en C#:

| En lugar de F# | Escriba |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` o <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Otros límites {#debug-limits}

- En un bloque `async` solo ve los valores que el resto del bloque todavía usa. En un bloque `task`, mire debajo de `this` en **Variables locales**, o escriba el nombre en **Inspección**.
- Los valores al final de cada línea, que C# tiene mientras el programa está en pausa, faltan en F#.

## Analizadores {#analyzers}

El editor marca los paréntesis innecesarios y el código que `#if` excluye. No carga analizadores de F# de paquetes, como los creados con el SDK de FSharp.Analyzers, y no tiene ninguna opción para activar más comprobaciones propias. Todavía puede ejecutar la herramienta `fsharp-analyzers` en el panel **Terminal** o en su compilación; no lo probé.

## Proveedores de tipos {#type-providers}

Tanto el compilador como el servidor de lenguaje cargan un proveedor de tipos al que hace referencia un proyecto. No probé uno real, como FSharp.Data, así que no puedo decir lo bien que funciona con él la finalización de código. Un proveedor de tipos ejecuta código del paquete mientras edita. Abra un proyecto así solo si [confía en él](workspace-trust.md).

## Qué se probó {#what-was-tried}

En macOS con Apple silicon y el SDK de .NET 11, con el servidor de lenguaje y el depurador de una versión de prueba de 6.0.0, pero fuera de la ventana del IDE: todas las partes de esta página sobre edición, proyectos de C#, formato, depuración y expresiones, con una aplicación de consola de tres archivos y una biblioteca de C#, y una ejecución de un proyecto de prueba de xUnit v3. Las pruebas del propio proyecto cubren el orden de los archivos, los nombres de las pruebas, el camino de F# a archivos de C# y Visual Basic, las teclas que toman una entrada de la lista de finalización y el envío de código a F# Interactive con .NET 10 y 11.

En la ventana del IDE en Ubuntu, con teclado y mouse: finalización de código, información al pasar el mouse, sugerencias y marcas de errores en un proyecto y en un script, la línea `open` de la bombilla, **Ir a definición** en F# y hacia un archivo de C#, buscar referencias, cambiar nombre, mover un archivo, el mensaje sobre Fantomas, enviar una línea a F# Interactive, un punto de interrupción, variables locales, las comparaciones en **Inspección**, la ejecución paso a paso hacia C# y una ejecución de pruebas de xUnit v3, también con el depurador. Las demás entradas de la bombilla, los archivos de **Agregar > Nuevo elemento**, los nombres en gris, el paso adicional después de Entrar y `<-` son posteriores a la ejecución en macOS y no se probaron en la ventana. Las pruebas cubren los dos últimos.
