# Cómo recibe el código sus colores

Esta página explica de dónde vienen los colores del editor. Para cambiarlos, consulte [Fuentes, colores y temas](appearance.md#colors-of-the-code).

## Dos capas {#two-layers}

Los colores de un archivo proceden de dos capas, una encima de la otra.

**La gramática.** Todos los lenguajes que tienen colores, C# incluido, se colorean con una gramática TextMate: el mismo tipo de gramática que usa VS Code. La gramática lee el texto y asigna a las palabras clave, las cadenas, los comentarios y otras partes sus tipos. El tema de sintaxis seleccionado convierte cada tipo en un color. El editor elige la gramática por la extensión del archivo, así que un archivo con una extensión desconocida no tiene colores.

**El servicio de lenguaje.** Para C# y algunos otros lenguajes, el servicio de lenguaje sabe más que la gramática: sabe qué nombre es una clase, una estructura, un método o un campo. Pinta esos nombres encima de los colores de la gramática.

El servicio de lenguaje necesita el proyecto y sus referencias. En una solución en Modo restringido no se ejecuta, así que solo quedan los colores de la gramática; consulte [Por qué OpenDevelop pregunta si confía en una carpeta](workspace-trust.md).

## Qué cambia cada ajuste {#what-each-setting-changes}

| Ajuste | Cambia |
|---|---|
| **Editor de Texto > Tema de sintaxis** | Los colores de ambas capas |
| **Editor de Texto > Resaltado de texto** | Los colores que rodean el código: fondo, texto normal, selección, números de línea, marcadores |
| **Editor de Texto > Temas de sintaxis personalizados** | Sus propios temas para ambas capas, creados a partir de una copia o una importación |

Ambas capas toman sus colores del tema de sintaxis. Para un nombre, como una clase o un parámetro, el editor usa el primer color que encuentra: el color establecido en un tema personalizado para ese tipo de nombre, después el color del tema para el tipo de código correspondiente y, por último, un color fijo.

## Si viene de SharpDevelop {#coming-from-sharpdevelop}

SharpDevelop coloreaba el código con sus propias definiciones `.xshd`. OpenDevelop ya no las usa y no lee archivos `.xshd`. Un lenguaje sin gramática TextMate no tiene colores.
