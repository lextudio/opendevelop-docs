# Editar código

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Leer y mejorar código](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Finalización de código {#completion}

En los archivos de C# y Visual Basic, y en otros lenguajes con compatibilidad de lenguaje, se abre una lista de sugerencias mientras escribe. Siga escribiendo para filtrarla, use las teclas de flecha para desplazarse y presione Tabulador o Entrar para insertar la entrada seleccionada.

![La lista de sugerencias tras escribir plants. en un archivo de C#](../../manual/images/completion.png)

- Ctrl+Espacio abre la lista a petición.
- Ctrl+Mayús+Espacio muestra los parámetros del método al que está llamando.

**Herramientas > Opciones > Editor de texto > Finalización de código** decide cuándo se abre la lista y qué teclas insertan una entrada.

La lista le dice además más cosas, como en la imagen:

- Junto a un nombre ve sus parámetros, y al final de la fila su tipo o espacio de nombres. Las letras que ha escrito están en negrita, y un miembro obsoleto aparece tachado.
- Los botones de debajo de la lista muestran solo algunos tipos de entradas, como métodos o tipos. Ponga el puntero sobre un botón para ver su tipo.
- **No importados** muestra u oculta las entradas cuyo espacio de nombres su archivo todavía no usa. OpenDevelop recuerda esta elección.
- Una tecla como `.` o `(` inserta la entrada solo donde el lenguaje lo permite. Donde usted escribe un nombre nuevo, como el parámetro de una expresión lambda, solo Tabulador y Entrar insertan una.
- En los lenguajes con servidor de lenguaje, Tabulador puede sustituir toda la palabra del cursor, si el servidor lo admite.

Cuánto ve depende del lenguaje. La imagen es de Windows. Todavía no he probado los botones ni las teclas.

## Pistas mientras lee {#hints-while-you-read}

El editor muestra más de lo que sabe el lenguaje. Funciona en C# y en cualquier lenguaje cuyo servidor de lenguaje lo ofrezca.

![Código de C# con sugerencias en línea, un símbolo resaltado y marcas de plegado en el margen](../../manual/images/editor-language.png)

- Las **sugerencias en línea** son pequeños textos grises dentro de la línea. Nombran el parámetro al que va un valor (`scale:`, `label:`) y el tipo que representa `var` (`: double`). Aparecen en la imagen anterior.
- **Apariciones resaltadas**: ponga el cursor en un símbolo y sus demás usos en el archivo reciben un fondo.
- La **ayuda de parámetros** se abre al escribir una coma en una llamada, y el parámetro en el que está aparece en negrita. Las notas de la versión dicen que también se abre con `(` y con Ctrl+Mayús+Espacio, y que enumera las sobrecargas de un método.

  ![Ayuda de parámetros para Square.Area, con el segundo parámetro en negrita](../../manual/images/parameter-help.png)

- El **plegado** sigue la estructura del código; consulte [Plegado](#folding).

Las sugerencias en línea se pueden desactivar en **Herramientas > Opciones > Editor de texto > Marcadores y reglas**, con **Mostrar sugerencias en línea de parámetros y tipos**. **Resaltar símbolos**, en la misma página, desactiva las apariciones.

## Bombilla {#light-bulb}

Cuando OpenDevelop puede corregir o mejorar el código situado en el cursor, muestra una bombilla. Haga clic en ella para ver las sugerencias. Proceden de Roslyn y de los analizadores de su proyecto.

## Desplazarse {#moving-around}

| Ir a | Comando | Método abreviado |
|---|---|---|
| Una línea, un tipo o un archivo | **Buscar > Ir a** | Ctrl+G |
| La definición de un símbolo | **Buscar > Ir a definición** | F12, o Ctrl+clic |
| La implementación de un miembro de interfaz | **Buscar > Ir a implementación** | Ctrl+F12 |
| El tipo de una variable o un miembro | **Buscar > Ir a la definición del tipo** | |
| Todos los usos de un símbolo | **Buscar > Buscar referencias** | Mayús+F12 |
| Los lugares que llaman a un método | **Buscar > Buscar llamadores** | |
| Los métodos a los que llama un método | **Buscar > Buscar funciones llamadas** | |
| Tipos derivados e invalidaciones | **Buscar > Buscar símbolos derivados** | F6 |
| Tipos y miembros base | **Buscar > Buscar símbolos base** | Alt+Home |
| La llave correspondiente | **Buscar > Ir a la llave correspondiente** | Ctrl+] |
| La pestaña siguiente | **Ventana > Siguiente ventana** | Ctrl+Tab |

**Buscar > Ir a** (Ctrl+G) enumera además los símbolos de la solución, como tipos y métodos, un momento después de escribir. Los llamadores y los métodos llamados se muestran en el panel **Resultados de la búsqueda**. Ir a implementación e Ir a la definición del tipo saltan al lugar. No se probó qué hacen cuando hay varios lugares.

En una solución grande, **Buscar referencias** puede tardar un minuto o más. La barra de estado muestra que se está ejecutando, y el botón **Cancelar** que hay allí la finaliza.

### Con qué frecuencia se usa algo {#openlens}

En C# y Visual Basic, una línea sobre cada tipo y miembro indica cuántas veces se usa, como "3 references". Es OpenLens. Haga clic en ella para ver la lista de lugares. El recuento termina en "99+ references", como en Visual Studio. La lista sigue teniéndolos todos, pero en una solución grande puede tardar un minuto o más en abrirse; la barra de estado muestra que se está realizando la búsqueda.

Un marcador señala una línea a la que quiere volver. Ctrl+K, Ctrl+K pone o quita uno, y Ctrl+K, Ctrl+N y Ctrl+K, Ctrl+P van al siguiente y al anterior. El panel **Marcadores** los enumera todos.

## Arrastrar y colocar {#drag-and-drop}

Puede usar el mouse entre OpenDevelop y otros programas:

- Suelte un archivo en el editor para abrirlo.
- Arrastre texto seleccionado a otro programa, o texto de otro programa al editor. Escape cancela el arrastre.

Se probó en Windows, igual que copiar texto al Bloc de notas y de vuelta. No lo probé en macOS ni en Linux.

## Insertar y sobrescribir {#insert-and-overwrite}

La barra de estado muestra **INS** mientras al escribir se inserta texto, y **OVR** mientras se sobrescribe el texto que sigue al cursor. La tecla Insert cambia entre los dos modos, como en Visual Studio. Los teclados de Mac no tienen tecla Insert. Todavía no lo he probado.

## Buscar y reemplazar {#find-and-replace}

**Buscar > Buscar** (Ctrl+Mayús+F) y **Buscar > Reemplazar** (Ctrl+H) buscan en la selección, el documento actual, todos los documentos abiertos, el proyecto o la solución. Aceptan texto sin formato, comodines y expresiones regulares. **Buscar todo** enumera todas las coincidencias en el panel **Resultados de la búsqueda**. F3 va a la siguiente coincidencia.

## Renombrar {#rename}

Ponga el cursor en un símbolo y elija **Buscar > Renombrar**, o presione Ctrl+R, Ctrl+R. Esto cambia el símbolo en toda la solución, a diferencia de buscar y reemplazar, que solo compara texto.

A partir de OpenDevelop 6.0.2, escribe el nombre nuevo en un cuadro sobre el anterior, en el editor. Debajo del cuadro están las opciones **Renombrar sobrecargas** (se muestra en miembros, como los métodos), **Incluir comentarios** e **Incluir cadenas**; al principio están desactivadas. Presione Entrar para renombrar. Presione Esc o haga clic en otro lugar para cancelar. Si un nombre no se puede usar, el cuadro se pone rojo, muestra el motivo y permanece abierto. Las versiones anteriores piden el nombre nuevo en un cuadro de diálogo. Un nombre de .NET o de un paquete, como `Console`, no se puede cambiar, y la barra de estado lo indica.

## Formato {#formatting}

El menú **Editar > Formato** sangra, vuelve a dar formato y convierte código en comentario, cambia las mayúsculas y minúsculas, ordena líneas y convierte entre tabulaciones y espacios. El menú contextual del editor tiene además comandos para comentar, sangrar y volver a dar formato al código.

**Volver a dar formato** (Ctrl+K, Ctrl+D) funciona también en los archivos de proyecto y otros archivos XML. Da formato a la selección, o a todo el archivo si no hay nada seleccionado. Solo cambia el espacio en blanco entre las etiquetas. Un archivo que no sea XML bien formado se queda como está, y el panel Errores explica por qué. Probé el caso del archivo completo desde el menú contextual en un archivo `.xml`, en macOS con Apple silicon, pero no una selección, un archivo de proyecto ni el método abreviado.

El editor puede hacerlo al guardar. En **Herramientas > Opciones > Editor de texto > Comportamiento**, en **Guardado**, elija **Dar formato al documento al Guardar y Guardar todo**. La opción de al lado quita y ordena las directivas `using` al guardar. Las dos están desactivadas al principio. Probé el formato con **Archivo > Guardar** en un archivo de C#; no probé la opción de `using`.

### EditorConfig {#editorconfig}

Si la carpeta de un archivo, o una superior, tiene un archivo `.editorconfig`, el editor toma de él estas opciones:

- el estilo de sangría, el tamaño de sangría y el ancho de tabulación;
- `insert_final_newline` y `trim_trailing_whitespace`, al guardar.

Una opción del archivo prevalece sobre la misma opción de **Herramientas > Opciones**. Después de cambiar un archivo `.editorconfig`, elija **Editar > Formato > EditorConfig: Volver a cargar**. **Editar > Formato > EditorConfig: Mostrar la configuración efectiva** muestra lo que se aplica al archivo abierto.

## Archivos grandes {#large-files}

Un archivo de más de 3.000.000 de caracteres se abre con un aviso de **Archivo grande**. Según el aviso, el coloreado de sintaxis, la búsqueda, la edición y la finalización de código con Ctrl+Espacio siguen funcionando, mientras que el coloreado semántico, los diagnósticos activos, OpenLens, las sugerencias en línea, el plegado y la finalización mientras escribe están desactivados para ese archivo. Solo comprobé que aparece el aviso y que el archivo tiene coloreado de sintaxis.

## Soluciones grandes {#large-solutions}

Después de abrir una solución con muchos proyectos, los errores y los recuentos de referencias tardan un rato en aparecer, sobre todo en una computadora lenta. La finalización de código no los espera: OpenDevelop deja de contar mientras confecciona la lista. Los desarrolladores lo probaron con la solución del propio OpenDevelop en Ubuntu, en una computadora con cuatro procesadores: la lista de finalización apareció al cabo de uno a dos segundos mientras seguía el recuento, y los errores aparecieron y desaparecieron en menos de 20 segundos.

## Escribir en chino, japonés o coreano {#typing-chinese-japanese-or-korean}

El texto que compone con un método de entrada en macOS o Linux está subrayado hasta que lo acepta. Un solo **Deshacer** quita entonces todo el texto. No lo probé.

## Archivos sin guardar {#unsaved-files}

OpenDevelop pregunta por todos los archivos modificados cuando lo cierra, también por uno que no pertenece a ninguna solución abierta. Lo probé con dos archivos de texto, mediante la automatización del IDE en macOS: cancelar mantuvo abierto el IDE, y guardar escribió los dos archivos.

OpenDevelop también copia cada pocos segundos el texto sin guardar. Después de una falla o un corte de luz, el siguiente inicio ofrece restaurarlo. A partir de OpenDevelop 6.0.2, **Restaurar** también vuelve a abrir la solución o la carpeta y después pone el texto en sus archivos.

## Plegado {#folding}

Haga clic en el marcador situado a la izquierda de un bloque para contraerlo. Ctrl+M, Ctrl+M hace lo mismo con el bloque del cursor, y Ctrl+M, Ctrl+L con todos los bloques. **Editar > Plegado > Mostrar solo definiciones** contrae los cuerpos de los métodos.

## Plantillas de código {#code-templates}

Una plantilla de código es una palabra corta que representa un fragmento de código. Escriba la palabra y presione Tabulador para insertar el código. Puede cambiar las plantillas y agregar las suyas en **Herramientas > Opciones > Codificación > Plantillas de código**.

## Opciones de visualización {#display-options}

**Herramientas > Opciones > Editor de texto** tiene las páginas del editor:

- **General**: números de línea, el minimapa, el ajuste de línea, el plegado y los recuentos de referencias sobre los tipos y miembros. El minimapa muestra todo el archivo en el borde derecho, entre el texto y la barra de desplazamiento vertical. Está desactivado de forma predeterminada.
- **Marcadores y reglas**: espacios, tabulaciones, la línea actual, una regla de columnas, los símbolos resaltados y las sugerencias en línea.
- **Comportamiento**: tabulaciones, sangría y la rueda del mouse.

Para las fuentes y los colores, consulte [Fuentes, colores y temas](appearance.md).

## Qué se probó {#what-was-tried}

En una versión de prueba de 6.0.0 en macOS con Apple silicon, mediante la automatización del IDE. Las comprobaciones están en `tests/check-features.py`.

En un proyecto de consola de C#:

- las tres sugerencias en línea de la imagen anterior, los usos resaltados de `area`, y el plegado de las dos clases y de `Main`;
- la ayuda de parámetros tras escribir una coma (`double Square.Area(int scale, string label)`, con `string label` como parámetro activo), y tras escribir `(` en una llamada a un método con dos sobrecargas, que enumeró ambas;
- el símbolo `Square` en **Ir a**;
- **Ir a implementación** desde `IShape.Area` hasta `Square.Area`, **Ir a la definición del tipo** desde una variable hasta su clase, y **Buscar llamadores** (se encontró un lugar);
- **Buscar funciones llamadas** en `Main`: se encontraron dos lugares, `Calc.Add` y el constructor de `Calc`; `Console.WriteLine` no apareció;
- el minimapa estaba desactivado al principio y apareció después de activarlo.

En un proyecto de consola de Visual Basic: la finalización tras `name.` mostró 122 entradas, incluida `Chars`; la información al pasar el mouse sobre `name` decía `(local variable) name As String`; la bombilla ofreció 7 acciones en una línea, como **Extract method**; y el error de compilación `'Len' is not a member of 'String'` también se marcó en el editor. En Visual Basic no aparecieron sugerencias en línea ni usos resaltados.

Con el servidor de lenguaje HTML (`vscode-langservers-extracted`, consulte [IntelliSense de HTML](html-intellisense.md)): se encontraron los vínculos `other.html` y `x.png`, el plegado funcionó, se resaltaron las dos etiquetas de un elemento, la información al pasar el mouse sobre `div` describió el elemento, **Format Document** sangró con tabulaciones y la lista de finalización se abrió tras escribir `<`. El servidor no ofreció correcciones rápidas: el IDE respondió que no atiende acciones de código.

No probado: Ctrl+Mayús+Espacio, desactivar las sugerencias en línea y los resaltados, otros servidores de lenguaje, Windows y Linux. La automatización no tiene forma de presionar ese método abreviado ni de cambiar esas opciones, y no recorrí las ventanas a mano. La bombilla no tiene marco.
