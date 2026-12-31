# C# y F# Interactive

Una ventana interactiva ejecuta el código a medida que lo escribe, sin un proyecto. Úsela para probar una expresión o unas líneas de un archivo. OpenDevelop tiene **C# Interactive** y **F# Interactive**, ambos en el panel [**Terminal**](terminal.md).

Ambos forman parte de OpenDevelop a partir de la versión 6.0.0. Las versiones anteriores no tienen C# Interactive, y su F# Interactive necesita el `fsi.exe` de .NET Framework, así que no funciona en macOS ni en Linux.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Probar C# al momento](walkthroughs/csharp-interactive.md), [Aprender F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Abrir uno {#open}

Elija **Ver > C# Interactive** o **Ver > F# Interactive**. Se ejecuta con el SDK de .NET seleccionado en **Herramientas > Opciones > .NET SDK**; consulte [SDK de .NET](dotnet-sdks.md). Funciona en la carpeta de la solución abierta, o en la carpeta abierta.

Esto ejecuta código, así que no se inicia mientras la carpeta está en Modo restringido. Consulte [Confianza del área de trabajo](workspace-trust.md).

## Escribir código {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- En C#, omita el último punto y coma para ver el valor de una expresión. Una línea con punto y coma no muestra nada.
- Lo que define sigue disponible para las entradas siguientes.
- Una entrada que no está completa continúa en la línea siguiente, que empieza por un punto. Se ejecuta cuando está completa.
- C# Interactive conoce los espacios de nombres de un proyecto de consola nuevo, así que `List<int>` o `File` no necesitan `using`.
- En F#, termine una entrada con `;;`.

## Enviar código desde el editor {#send-code}

Seleccione código en un archivo de C# o F# y presione **Alt+Entrar**, o elija **Enviar a C# Interactive** o **Enviar a F# Interactive** en el menú contextual del editor o en el menú **Editar**. En una Mac, Alt es la tecla Opción.

Sin ninguna selección, OpenDevelop envía la línea del cursor y mueve el cursor a la línea siguiente, así que puede presionar la tecla repetidamente para recorrer un archivo. La ventana se abre si todavía no está abierta, y el teclado permanece en el editor. Para F#, OpenDevelop agrega el `;;`.

C# Interactive no conoce su proyecto: no tiene referencias a los tipos propios del proyecto ni a sus paquetes.

## Comandos de C# Interactive {#commands}

| Comando o tecla | Qué hace |
|---|---|
| `#help` | Enumera los comandos y muestra la carpeta y la versión de .NET |
| `#reset` | Olvida todo y empieza de nuevo |
| `#clear` | Vacía la pantalla |
| `#r "path.dll"` | Agrega una referencia |
| `#load "file.csx"` | Ejecuta un archivo en la ventana |
| `#exit` | Lo finaliza |
| Tabulador | Completa un nombre |
| Alt+Arriba, Alt+Abajo | Entradas anteriores y posteriores |
| Ctrl+C | Detiene el código en ejecución |

Si el código no se detiene en dos segundos después de Ctrl+C, C# Interactive vuelve a iniciarse y se pierden sus variables. Un bucle sin fin provoca esto.

F# Interactive es `dotnet fsi` del SDK. `#help;;` enumera sus comandos y `#quit;;` lo finaliza. Vuelva a enviar código para iniciar uno nuevo.

Para detenerse en puntos de interrupción, depure el archivo: consulte [Aplicaciones de C# basadas en archivos](projects.md#file-based-apps).

## Lo que probé {#what-i-tried}

En macOS con Apple silicon y el SDK de .NET 11, con una versión de prueba de 6.0.0: las dos ventanas, Alt+Entrar por línea en los dos lenguajes, un error de C# y una excepción, `#help`, Ctrl+C en un bucle sin fin y volver a iniciar F# Interactive después de `#quit;;`. No probé `#r`, `#load`, `#reset`, la finalización de código, ni Windows ni Linux.
