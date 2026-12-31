# Fuentes, colores y temas

## Tema del IDE {#theme-of-the-ide}

Elija el tema de las ventanas y los menús en **Herramientas > Opciones > General > Tema del IDE**: Visual Studio claro, oscuro o azul.

En Windows, las barras de título de la ventana y de los cuadros de diálogo siguen el tema. En Windows 10 solo son claras u oscuras. En Linux lo siguen cuando el escritorio permite que el programa elija. No lo probé.

En macOS, la barra de título de un cuadro de diálogo también es clara u oscura según el tema.

En macOS, **Herramientas > Opciones > General > Ventana de macOS** decide si el menú está en la barra de menús de macOS y si la ventana es translúcida.

## Preguntas y advertencias {#message-boxes}

Los cuadros con preguntas y advertencias siguen el tema. Pulse Y o N para responder a una pregunta de sí o no, y Ctrl+C para copiar el texto, por ejemplo para un informe de errores. Escape cancela, pero una pregunta que solo tiene **Sí** y **No** permanece abierta. Todavía no he probado esto.

## Fuente del editor {#editor-font}

Elija la fuente y su tamaño en **Herramientas > Opciones > Editor de Texto > General**. La misma página activa las ligaduras. La fuente del editor no cambia los menús ni los paneles.

La predeterminada es OpenMono, que viene con OpenDevelop, así que no hace falta instalarla. El terminal tiene su propia fuente, en **Herramientas > Opciones > General > Terminal**.

Para usar otra fuente, instálela primero en el sistema operativo:

- Windows: elija **Instalar** en el menú contextual del archivo de la fuente.
- macOS: abra el archivo en Catálogo Tipográfico.
- Linux: copie el archivo en `~/.local/share/fonts` y ejecute `fc-cache`.

Reinicie OpenDevelop si la fuente no está en la lista. Elija una fuente monoespaciada; de lo contrario, las columnas del código no se alinean. Los caracteres que la fuente no tiene, como los chinos o los emojis, se muestran con otra fuente.

Tenga en cuenta que

- En Windows, OpenDevelop usa ClearType.
- En macOS, OpenDevelop usa Core Text para el texto pequeño del editor, los menús y los paneles.
- En Linux, OpenDevelop usa FreeType. Si falta la biblioteca FreeType del sistema, OpenDevelop usa el representador integrado.

## Colores del código {#colors-of-the-code}

**Herramientas > Opciones > Editor de Texto > Tema de sintaxis** elige los colores del código en todos los archivos que tienen colores, C# incluido. Se elige un tema para los temas claros del IDE y otro para los oscuros. El editor cambia entre ellos junto con el IDE, y una nueva elección se aplica de inmediato.

| Para | Temas |
|---|---|
| Temas claros del IDE | AtomOneLight, HighContrastLight, Light, LightPlus (el predeterminado), QuietLight, SolarizedLight, VisualStudioLight |
| Tema oscuro del IDE | Abbys, AtomOneDark, Dark, DarkPlus (el predeterminado), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

El tema también colorea los nombres que conoce el servicio de lenguaje, como clases, métodos, parámetros y campos.

### Sus propios temas de sintaxis {#your-own-syntax-themes}

Los temas de sintaxis personalizados son una novedad de la versión 6.0.0. Están en la página **Herramientas > Opciones > Editor de Texto > Temas de sintaxis personalizados**. Cada tema tiene un nombre y se conserva hasta que lo elimine. Aparece en **Tema de sintaxis** como "*name* (custom)", en el lado claro o en el oscuro.

Para cambiar algunos colores de un tema que le gusta:

1. Elija el tema en **Tema de sintaxis**.
2. En **Temas de sintaxis personalizados**, elija **Copiar el actual...** y dé un nombre a la copia.
3. Elija **Editar colores...**. Cada elemento, como Comment, Keyword o class name, tiene un color (`#RRGGBB`), una casilla **Negrita** y **Restablecer**. Un color vacío conserva el color del tema.
4. Elija la copia en **Tema de sintaxis**.

Para traer un tema de otro editor, elija **Importar...** en **Temas de sintaxis personalizados** y dé un nombre al tema. Cada importación crea un tema nuevo. La importación admite:

| Archivo | Notas |
|---|---|
| `.vssettings` de Visual Studio | Los colores del código. El fondo de Plain Text decide si es claro u oscuro. Los colores configurados como automáticos proceden del tema Visual Studio claro u oscuro. |
| `.vstheme` de Visual Studio | Solo los colores de Text Editor. El formato no tiene negrita, así que nada está en negrita. |
| Tema de color `.json` de VS Code | Su `type` decide si es claro u oscuro. Un tipo de código que el tema deja sin color recibe el color de Light+ o Dark+, no el color del texto normal. |

No se lee una extensión de VS Code (`.vsix`). Descomprímala e importe el archivo `.json` de su carpeta `themes`. Tampoco se lee un archivo `.tmTheme`.

**Cambiar nombre** y **Eliminar** están en la misma página; Eliminar pregunta antes. Si elimina el tema que está en uso, el editor vuelve a LightPlus o DarkPlus.

Estos pasos se comprobaron en una versión de prueba de 6.0.0 en macOS mediante la automatización del IDE, no a mano. La propia ventana **Editar colores** no se abrió.

**Herramientas > Opciones > Editor de Texto > Resaltado de texto** cambia los colores que rodean el código: el fondo y el texto normal, la selección, los números de línea, los marcadores y la regla de columnas. Su botón de importación toma estos colores de un archivo `.vssettings` de Visual Studio y omite los colores del código. La importación no se probó.

Estos ajustes solo cambian colores. La finalización de código, los errores y la navegación no dependen de ellos.

## Si un archivo no tiene colores {#if-a-file-has-no-colors}

El lenguaje de un archivo se reconoce por su extensión, así que compruébelo primero. Una solución en Modo restringido solo tiene un resaltado básico; consulte [Su primer proyecto](first-project.md#open-a-project-you-already-have).
