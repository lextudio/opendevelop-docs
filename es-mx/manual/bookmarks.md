# Marcadores

Un marcador señala una línea a la que quiere volver. El panel **Marcadores** los enumera todos, y sus botones saltan de uno al siguiente.

Estos pasos se probaron en macOS en OpenDevelop 5.9.8 con el ejemplo TipCalculator de [Su primer programa de OpenAvalon](../ui-framework/first-program.md). Donde el texto dice 6.0, lo volví a probar en una versión de prueba de 6.0.0.

## Poner un marcador {#set-a-bookmark}

Ponga el cursor en una línea y presione Ctrl+K, Ctrl+K, o elija **Buscar > Alternar marcador**. Aparece un icono de marcador en el margen a la izquierda del número de línea. Vuelva a presionar las dos teclas en la misma línea para quitarlo.

![Dos marcadores en Tip.cs y el panel Marcadores](../../manual/images/bookmarks.png)

En la prueba, se pusieron marcadores en las líneas 10 y 21 de `Tip.cs` con Ctrl+M, la tecla de la 6.0.0. El icono apareció en la línea 10 y el panel **Marcadores** mostró `Tip.cs @line 10` y `Tip.cs @line 21`.

## El panel Marcadores {#the-bookmarks-pad}

El panel se abre desde el elemento **Herramientas** del menú Ventana. Su barra de herramientas tiene cinco botones, de izquierda a derecha:

| Botón | Qué hace |
|---|---|
| Crear/eliminar marcador en línea actual | Lo mismo que Ctrl+K, Ctrl+K. |
| Ir al marcador anterior | Mueve el cursor al marcador anterior. |
| Ir al marcador siguiente | Mueve el cursor al marcador siguiente. |
| Borrar marcador | Quita el marcador seleccionado. |
| Delete all bookmarks in all buffers | Quita todos los marcadores, en todos los archivos abiertos. |

Con el cursor en la línea 1, **Ir al marcador siguiente** lo llevó a la línea 10 y después a la línea 21, e **Ir al marcador anterior** lo devolvió a la línea 10. La barra de estado mostraba la línea. **Borrar marcador** quitó el marcador seleccionado y conservó el otro. **Delete all bookmarks in all buffers** vació la lista. La tecla, en una línea que ya tenía un marcador, lo quitó.

Cuando agregué tres líneas al principio del archivo en la 6.0, el icono del margen bajó con su línea. El panel **Marcadores** lo siguió: los marcadores que estaban en las líneas 12 y 21 figuraban como `@line 15` y `@line 24` después de la edición. En 5.9.8, el panel conservaba los números de línea antiguos. En la prueba, el panel mostraba primero la línea posterior, `@line 21` antes de `@line 12`, y `@line 24` antes de `@line 15`. No se probó a hacer doble clic en una entrada del panel después de una edición así.

El menú **Buscar** tiene los mismos comandos: **Alternar marcador**, **Marcador anterior**, **Siguiente marcador** y **Quitar todos los marcadores**. Con el esquema de teclado predeterminado de la 6.0.1, el marcador anterior es Ctrl+K, Ctrl+P y el siguiente Ctrl+K, Ctrl+N. No he probado estas dos teclas.
