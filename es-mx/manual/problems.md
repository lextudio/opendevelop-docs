# Errores y tareas

Dos paneles enumeran los problemas y el trabajo pendiente de su código: **Lista de errores** para lo que encontró el compilador, y **Lista de tareas** para comentarios como `TODO`. Para la compilación en sí, consulte [Compilar](building.md).

Estos pasos se probaron en macOS en OpenDevelop 5.9.8 con el ejemplo TipCalculator de [Su primer programa de OpenAvalon](../ui-framework/first-program.md). Donde el texto dice 6.0, lo volví a probar en una versión de prueba de 6.0.0.

## Lista de errores {#error-list}

![El panel Lista de errores con sus tres botones](../../manual/images/error-list-pad.png)

El panel tiene tres botones arriba. Cada uno muestra cuántas entradas hay: **Errores**, **Warnings** y **Messages**. La tabla que hay debajo tiene las columnas `!` (el tipo de entrada), **Línea**, **Descripción**, **Archivo** y **Ruta**.

Dos listas desplegables acotan la lista:

| Lista desplegable | Opciones |
|---|---|
| **Ámbito** | Toda la solución, Documentos abiertos, Proyecto actual, Documento actual |
| **Origen** | Compilación + análisis en vivo, Solo compilación, Solo análisis en vivo |

Las entradas de compilación proceden de la última compilación. Las de análisis en vivo proceden del servicio de lenguaje mientras escribe. Un error del que reportan ambos aparece una sola vez. En la 6.0 comprobé el filtro mediante la automatización del IDE con un error de compilación, no eligiendo en las listas desplegables.

Puse una línea incorrecta en `Tip.cs`:

```csharp
int broken = "text";
```

El editor la subraya en rojo mientras escribe. Después de compilar, el panel mostraba en la 6.0 "1 Errors, 0 Warnings, 0 Messages" y una fila: "Cannot implicitly convert type 'string' to 'int' (CS0029)" con su línea y columna. En 5.9.8 el mismo error aparecía dos veces, porque `dotnet build` vuelve a imprimir todos los diagnósticos en su resumen final y el IDE leía ambas líneas; la 6.0 lo muestra una vez. El primer intento usó un proyecto cuyo destino es Windows en macOS; allí la compilación se detuvo pronto con una advertencia NETSDK1100, y agregué `<EnableWindowsTargeting>true</EnableWindowsTargeting>` al proyecto para llegar al compilador.

Abra el panel con **Ver > Lista de errores**. Al hacer doble clic en una entrada se va al código, como en [Compilar](building.md#errors-and-output). En la 6.0, un doble clic en el error anterior abrió `Tip.cs` con el cursor en la línea 7, columna 18; el primer clic solo seleccionó la fila. En la Lista de tareas también funcionó, como se muestra más abajo.

## Lista de tareas {#task-list}

![El panel Lista de tareas con un TODO y un HACK](../../manual/images/task-list.png)

El panel **Lista de tareas** recoge los comentarios que empiezan con una etiqueta. Puse estas dos líneas en `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

El panel mostró las dos con su línea (7 y 8), el texto y el archivo. Las columnas son `!`, **Línea**, **Descripción**, **Archivo** y **Ruta**. Un doble clic en la fila `TODO` puso el cursor en la línea 7, columna 5, en el editor.

### Etiquetas {#tags}

Hay un botón para cada etiqueta en la parte superior del panel: `TODO`, `HACK`, `FIXME`, `UNDONE` y `NOTE`. Un botón presionado muestra los comentarios de esa etiqueta. Con `TODO` desactivado, la lista conservó solo la entrada `HACK`. **Herramientas > Opciones** tiene una página **Lista de tareas** para las propias etiquetas; consulte [Opciones](options.md). Esa página enumera las cinco etiquetas en su **Lista de tokens**, con el cuadro **Nombre** y los botones **Agregar**, **Cambiar** y **Quitar**. Para agregar una etiqueta propia, escríbala en el cuadro y haga clic en **Agregar**. En la 6.0 agregué `MYTAG`, y un comentario `// MYTAG: three` apareció en el panel. La agregué mediante la automatización del IDE y no reinicié el IDE para ver si se conserva.

### Qué comentarios se encuentran {#which-comments-are-found}

En la 6.0 probé estos comentarios en un archivo de C#, en un archivo con la extensión `.vb`, en un archivo con la extensión `.txt` y en un archivo XAML. El panel estaba configurado en el archivo actual:

| Comentario | Aparece |
|---|---|
| `// TODO: text` y `//TODO no space` | Sí |
| `int a; // TODO: text` después de código | Sí |
| `//   TODO: text` con varios espacios | Sí |
| `// TODO` sin texto | Sí, con el texto `TODO` |
| `var u = "http://x"; // TODO: y` | Sí |
| `// todo: text` en minúsculas | No |
| `/* TODO: text */` | No |
| `/// <summary>TODO: text</summary>` | No |
| `// not a TODO: text`, con la etiqueta en medio | No |
| `"TODO: text"` en una cadena | No |
| `<!-- TODO: text -->` en XAML | No |
| `' TODO: text` y `REM TODO: text` en Visual Basic | Sí |
| `' HACK: text` en Visual Basic | Sí |
| `// TODO: text` en un archivo `.txt` | Sí |

Así que la etiqueta debe iniciar el comentario, en mayúsculas. En 5.9.8 no se encontraban los comentarios de Visual Basic y no aparecía una línea con `//` en una cadena antes del comentario; ambas cosas funcionan en la 6.0. No se volvió a probar una tabulación antes de la etiqueta.

### La lista no sigue todas las ediciones {#the-list-does-not-follow-every-edit}

Cuando escribí `// TODO: live` en un archivo y al final presioné Entrar, la entrada apareció enseguida. Cuando después deshice la escritura, la entrada permaneció en la lista y su texto era incorrecto: mostraba `TODO: liveusing System.ComponentModel;`, que une el comentario antiguo con la línea que le seguía. Desapareció cuando se volvieron a analizar los archivos, lo que hice con un comando de prueba. En 5.9.8 un archivo se volvía a analizar al abrirlo, al presionar Entrar en él y en algunos otros casos; no comprobé qué otros casos siguen contando en la 6.0. Esta vez no se probó a guardar el archivo. Si una entrada está desactualizada, vuelva a abrir el archivo. En 5.9.8, presionar Entrar en el archivo también funcionaba.

### Ámbito {#scope}

El cuadro situado a la izquierda de los botones indica dónde busca el panel. Mostraba **Solution**. El panel conoce estos ámbitos: solución, proyecto, todos los archivos abiertos, el archivo actual, el espacio de nombres y la clase actual. Al poner el ámbito en el archivo actual se conservaron las dos entradas, ya que ambos comentarios están en el archivo que estaba abierto. Lo establecí con un comando de prueba. Abrir la lista con un clic y elegir una entrada no cambió el ámbito en mi prueba, así que no puedo decir cómo se comporta con el mouse.
