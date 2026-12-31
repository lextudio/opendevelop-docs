# Buscar

**Buscar > Buscar...** (Ctrl+Mayús+F) abre la ventana **Buscar en archivos**. Busca texto en los archivos de su solución y muestra las coincidencias en el panel **Resultados de la búsqueda**. Para cambiar el nombre de un símbolo, consulte [Editar código](editor.md).

Estos pasos se probaron en macOS con el ejemplo TipCalculator de [Su primer programa de OpenAvalon](../ui-framework/first-program.md). La ventana y las opciones se volvieron a probar en una versión de prueba de 6.0.0, como se indica más abajo; las pruebas anteriores se hicieron en 5.9.8.

## La ventana Buscar en archivos {#the-find-in-files-window}

![La ventana Buscar en archivos](../../manual/images/find-in-files.png)

| Campo | Qué hace |
|---|---|
| **Buscar** | El texto que se busca. La lista recuerda las búsquedas anteriores. |
| **Buscar en** | Dónde buscar: **Documento actual**, **Selección actual**, **Todos los documentos abiertos**, **Proyecto completo** o **Solución completa**. |
| **Tipos de archivo** | Un patrón de nombre de archivo, `*.*` al principio. |
| **Coincidir mayúsculas y minúsculas** | Distingue `Percent` de `percent`. Sin ello, coinciden ambos. |
| **Coincidir palabra completa** | Encuentra el texto solo como palabra completa. |
| **Usar expresiones regulares** | Lee el texto como una expresión regular. |

**Buscar todo** ejecuta la búsqueda y enumera todas las coincidencias. **Buscar siguiente** no está disponible hasta que haya escrito texto. En la 6.0 escribí `Percent` e hice clic en **Buscar siguiente** tres veces. Cada vez, el editor seleccionó la coincidencia siguiente, sin Coincidir mayúsculas y minúsculas: `percent` en la línea 8, `Percent` en la línea 18 y `percent` en la línea 20 de `Tip.cs`. La ventana permaneció abierta mientras tanto. Envié F3 una vez desde una herramienta de pruebas después de cerrar la ventana; la selección no se movió, pero es posible que la herramienta no envíe la tecla como lo hace un teclado, así que F3 y **Buscar > Buscar siguiente** no están confirmados.

Los nombres de **Buscar en** proceden del código fuente de OpenDevelop; la ventana mostraba cinco entradas y se probó la búsqueda en toda la solución. Las opciones se probaron con un comando de prueba que ejecuta la misma búsqueda en los archivos abiertos, con una copia del ejemplo que tenía un archivo `Words.cs` cuya primera línea es `// Percent percent PERCENT PercentX xPercent`:

- Sin **Coincidir mayúsculas y minúsculas**, una búsqueda de `Percent` encontró todas las grafías, incluidas `PercentX` y `xPercent`. Con la opción, solo la grafía exacta.
- **Coincidir palabra completa** excluyó `PercentX` y `xPercent`. Con **Coincidir mayúsculas y minúsculas** también activada, solo se encontró la palabra completa exacta.
- Con **Usar expresiones regulares**, `a.b` encontró `a.b`, `a1b` y `a+b`. Sin ella, solo `a.b`. Un patrón con un paréntesis sin cerrar, `(`, dio el error "Invalid pattern '(' at offset 1. Not enough )'s." y ningún resultado.
- **Tipos de archivo**: en 5.9.8 este campo no tuvo ningún efecto en la prueba. En la 6.0, el mismo comando de prueba, ejecutado para toda la solución y para los archivos abiertos, encontró coincidencias en archivos `.cs` y `.xaml` con `*.*` y con `*.cs;*.xaml`, solo en archivos `.cs` con `*.cs`, solo en archivos `.xaml` con `*.xaml`, y nada con `*.txt`. Después puse los mismos patrones en el campo **Tipos de archivo** de la propia ventana e hice clic en **Buscar todo**. El panel Resultados de la búsqueda mostró 6 coincidencias con `*.cs`, 2 con `*.xaml`, 8 con `*.cs;*.xaml` y ninguna con `*.txt`.


## El panel Resultados de la búsqueda {#the-search-results-pad}

Haga clic en **Buscar todo** y el panel **Resultados de la búsqueda** se abre en la parte inferior de la ventana.

![El panel Resultados de la búsqueda con las coincidencias de Percent](../../manual/images/search-results.png)

La línea superior indica qué se buscó y cuántas coincidencias hay en cuántos archivos, por ejemplo "Occurrences of 'Percent' (8 occurrences in 2 files)". Cada coincidencia es una línea con su línea y columna entre corchetes, el texto de la línea con la coincidencia en negrita y el archivo. Sin **Coincidir mayúsculas y minúsculas**, la búsqueda de `Percent` encontró también `percent`.

El elemento **Herramientas** del menú Ventana enumera el panel Resultados de la búsqueda (no probado en esta versión). Los dos botones con una flecha del extremo de la barra de herramientas del panel expanden y contraen todos los grupos. Los dos botones con un icono de búsqueda del principio no se probaron.

## Reemplazar {#replace}

**Buscar > Reemplazar...** (Ctrl+H) es la misma ventana para cambiar texto. Probé el reemplazo con un comando de prueba, que hace el mismo trabajo sobre el texto del editor abierto y no guarda el archivo:

- Una expresión regular con un grupo, `foo\((\d+)\)` reemplazada por `bar[$1]`, cambió `foo(1)` por `bar[1]` y `foo(22)` por `bar[22]`.
- Con **Coincidir mayúsculas y minúsculas** y **Coincidir palabra completa**, reemplazar `Percent` por `Q` cambió solo el único `Percent` aislado, no `percent`, `PERCENT`, `PercentX` ni `xPercent`.

La propia ventana, con sus botones **Reemplazar** y **Reemplazar todo**, no se abrió para esta página.
