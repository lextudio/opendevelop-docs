# Métodos abreviados de teclado

A partir de la 6.0.1, se elige un esquema de teclas en **Herramientas > Opciones > General > Teclado**, en **Esquema**:

- **Visual Studio** es el predeterminado, también después de una actualización. Sus teclas están en las primeras tablas, a partir de [Archivos](#files).
- **[SharpDevelop](#sharpdevelop)** tiene las teclas de la 6.0.0. Elíjalo para recuperarlas.
- **[Rider](#rider)** tiene las teclas de ese programa.

Los atajos que haya cambiado usted mismo se conservan. Puede cambiar cualquier atajo en la misma página y guardar sus teclas como un esquema propio.

Una coma significa una tecla después de otra, un punto y coma separa dos teclas que hacen lo mismo y `/` separa los comandos de una fila. Un guion significa que no hay tecla. Los teclados y los escritorios pueden capturar algunas teclas: consulte [macOS](#macos), [Linux](#linux) y [Windows](#windows).

## Archivos {#files}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Crear un archivo | **Archivo > Nuevo > Archivo** | Ctrl+N | Cmd+N |
| Crear una solución | **Archivo > Nuevo > Solución** | Ctrl+Mayús+N | Cmd+Mayús+N |
| Agregar un elemento nuevo a un proyecto | **Agregar > Nuevo elemento** | Ctrl+Mayús+A | Cmd+Mayús+A |
| Agregar a un proyecto un archivo existente | **Agregar > Elemento existente** | Alt+Mayús+A | Cmd+Option+A |
| Abrir un archivo | **Archivo > Abrir > Archivo** | Ctrl+O | Cmd+O |
| Abrir un proyecto o una solución | **Archivo > Abrir > Proyecto/Solución** | Ctrl+Mayús+O | Cmd+Mayús+O |
| Guardar | **Archivo > Guardar** | Ctrl+S | Cmd+S |
| Guardar todo | **Archivo > Guardar todos** | Ctrl+Mayús+S | Cmd+Mayús+S |
| Cerrar el archivo | **Archivo > Cerrar > Archivo** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| Cerrar la solución | **Archivo > Cerrar > Solución** | Ctrl+Mayús+F4 | Cmd+Mayús+F4 |
| Volver a cargar el archivo desde el disco | **Archivo > Volver a cargar el archivo** | – | – |
| Imprimir | **Archivo > Imprimir** | Ctrl+P | Cmd+P |

## Edición {#editing}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Deshacer, rehacer | **Editar > Deshacer**, **Editar > Rehacer** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Cortar, copiar, pegar | **Editar > Cortar**, **Copiar**, **Pegar** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Pegar desde el historial del portapapeles | **Editar > Insertar > Pegar desde el anillo del portapapeles** | Ctrl+Mayús+V | Cmd+Mayús+V |
| Insertar un nuevo GUID | **Editar > Insertar > Insertar nuevo GUID** | Ctrl+Mayús+G | Cmd+Mayús+G |
| Seleccionar todo | **Editar > Seleccionar Todo** | Ctrl+A | Cmd+A |
| Eliminar la línea | **Eliminar la línea** | Ctrl+Mayús+L | Cmd+Mayús+L |
| Rodear la selección con código | **Editar > Formato > Rodear con** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| Convertir la selección en comentario | **Editar > Formato > Comentar región** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Sangrar | **Editar > Formato > Indentar** | Ctrl+I | Cmd+I |
| Volver a dar formato | **Editar > Formato > Volver a dar formato** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| Quitar y ordenar las instrucciones using | **Quitar y ordenar instrucciones using** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Mostrar correcciones rápidas | La bombilla | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Contraer o expandir el bloque del cursor | **Editar > Plegado > Alternar el plegado** | Ctrl+M, Ctrl+M | Cmd+Mayús+M |
| Contraer o expandir todos los bloques | **Editar > Plegado > Invertir todos los pliegues** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| Contraer los cuerpos de los métodos | **Editar > Plegado > Mostrar definiciones solamente** | Ctrl+M, Ctrl+O | Cmd+Mayús+P |

## Búsqueda y navegación {#search-and-navigation}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Buscar | **Buscar > Buscar** | Ctrl+Mayús+F | Cmd+Mayús+F |
| Buscar la siguiente coincidencia | **Buscar > Buscar siguiente** | F3 | F3 |
| Reemplazar | **Buscar > Reemplazar** | Ctrl+H; Ctrl+Mayús+H | Cmd+Mayús+H |
| Ir a una línea, un tipo o un archivo | **Buscar > Ir a** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Ir a la definición | **Buscar > Ir a Definición** | F12 | F12 |
| Ir a la definición del tipo | **Ir a la definición del tipo** | – | – |
| Buscar todos los usos | **Buscar > Buscar referencias** | Mayús+F12 | Mayús+F12 |
| Buscar los llamadores | **Buscar llamadores** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Ir a la implementación | **Buscar > Ir a implementación** | Ctrl+F12 | Cmd+F12 |
| Buscar símbolos derivados | **Buscar > Buscar símbolos derivados** | F6 | F6 |
| Buscar símbolos base | **Buscar > Buscar símbolos base** | Alt+Home | Option+Home |
| Ir a la llave correspondiente | **Buscar > Ir a Llave correspondiente** | Ctrl+] | Cmd+] |
| Ir hacia atrás, ir hacia delante | **Navegar Atrás**, **Navegar Adelante** | Ctrl+- / Ctrl+Mayús+- | Cmd+- / Cmd+Mayús+- |
| Cambiar el nombre de un símbolo | **Buscar > Cambiar nombre** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Poner o quitar un marcador | **Buscar > Alternar marcador** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Ir al marcador siguiente o anterior | **Buscar > Próximo Marcador**, **Marcador Previo** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Quitar todos los marcadores | **Buscar > Limpia todos los marcadores** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Compilación y depuración {#building-and-debugging}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilar la solución | **Generar > Generar Solución** | Ctrl+Mayús+B | Cmd+Mayús+B |
| Volver a compilar la solución | **Generar > Re-generar Solución** | Alt+F8 | Option+F8 |
| Compilar o volver a compilar el proyecto seleccionado | Los comandos del proyecto en el menú **Generar** | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Detener una compilación en curso | **Generar > Abortar Generación** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Ejecutar, o continuar tras una parada | **Depurar > Ejecutar**, **Continuar la depuración** | F5 / F5 | F5 / F5 |
| Ejecutar sin el depurador | **Depurar > Ejecutar sin depurador** | Ctrl+F5 | Option+F5 |
| Ejecutar la última compilación | **Depurar > Ejecutar último build** | Ctrl+Mayús+F5 | Cmd+Mayús+F5 |
| Detener el programa | **Depurar > Detener el proceso** | Mayús+F5 | Mayús+F5 |
| Pausar el programa | **Depurar > Interrumpir** | Ctrl+Alt+Break | Cmd+Option+Break |
| Asociarse a un programa en ejecución | **Depurar > Asociar al proceso** | Ctrl+Alt+P | Cmd+Option+P |
| Aplicar cambios de código al programa en ejecución | **Aplicar cambios de Hot Reload** | Alt+F10 | Option+F10 |
| Paso a paso por procedimientos, por instrucciones y para salir | **Depurar > Paso a paso por procedimientos**, **Paso a paso por instrucciones**, **Paso a paso para salir** | F10 / F11 / Mayús+F11 | F10 / F11 / Mayús+F11 |
| Entrar en una sola llamada de la línea | **Paso a paso por instrucciones específico** | Mayús+Alt+F11 | Mayús+Option+F11 |
| Poner o quitar un punto de interrupción | **Depurar > Alternar Punto de Interrupción** | F9 | F9 |
| Ejecutar hasta la línea del punto de inserción al depurar (a partir de la 6.0.1) | **Ejecutar hasta el cursor** | Ctrl+F10 | Cmd+F10 |
| Ejecutar hasta la línea del punto de inserción sin detenerse en los puntos de interrupción | **Forzar ejecución hasta el cursor** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Ejecutar a continuación la instrucción de otra línea | **Establecer la instrucción siguiente** | Ctrl+Mayús+F10 | Cmd+Mayús+F10 |
| Volver a la línea que se ejecutará a continuación | **Mostrar la instrucción siguiente** | Alt+Num * | Option+Num * |
| Examinar un valor mientras el programa está detenido | **Inspección rápida** | Mayús+F9 | Mayús+F9 |
| Enviar código a [C# o F# Interactive](interactive.md) | **Editar > Enviar a C# Interactive**, **Enviar a F# Interactive** | Alt+Enter | Option+Enter |
| Inspeccionar una expresión | **Depurar > Agregar expresión de inspección** | Ctrl+F7 | Cmd+F7 |

A partir de la 6.0.1, Mayús+F10 o la tecla de menú abre el menú contextual en el panel **Proyectos** y en los paneles del depurador. En el editor, el menú se abre en el punto de inserción.

## Ventanas y paneles {#windows-and-pads}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrar el panel Propiedades | **Ver > Propiedades** | F4 | F4 |
| Mostrar el panel Proyectos | **Ver > Proyectos** | Ctrl+Alt+L | Cmd+Option+L |
| Mostrar el panel Herramientas | **Ver > Herramientas** | Ctrl+Alt+X | Cmd+Option+X |
| Mostrar el panel Salida | **Ver > Salida** | Ctrl+Alt+O | Cmd+Option+O |
| Mostrar el panel Esquema | **Ver > Esquema** | Ctrl+Alt+T | Cmd+Option+T |
| Mostrar la Lista de errores | **Ver > Lista de errores** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| Mostrar la Lista de tareas | **Ver > Lista de tareas** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Mostrar el panel Resultados de la búsqueda | **Ver > Herramientas > Resultados de la búsqueda** | – | – |
| Mostrar el panel Marcadores | **Ver > Herramientas > Marcadores** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Mostrar el panel Pruebas unitarias | **Ver > Herramientas > Pruebas unitarias** | – | – |
| Mostrar el panel Cambios de Git | **Ver > Cambios de Git** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Abrir Git Workbench | **Git Workbench** | – | – |
| Mostrar los paneles del depurador: Puntos de interrupción, Pila de llamadas, Subprocesos | **Ver > Depurar** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| Mostrar los paneles del depurador: Módulos cargados, Registros, Desensamblado | **Ver > Depurar** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| Mostrar los paneles del depurador: Procesos, Consola | **Ver > Depurar** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| Mostrar el terminal | **Ver > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Iniciar otro terminal | **Ver > Nuevo terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ir a la pestaña siguiente o anterior | **Ventana > Siguiente ventana**, **Ventana previa** | Ctrl+Tab; Ctrl+F6 / Ctrl+Mayús+Tab; Ctrl+Mayús+F6 | Control+Tab; Cmd+F6 / Control+Mayús+Tab; Cmd+Mayús+F6 |
| Mantener abierta una pestaña de vista previa | **Ventana > Mantener pestaña abierta** | Ctrl+Alt+Home | Cmd+Option+Home |
| Pantalla completa | **Pantalla Completa** | Alt+Mayús+Enter | Option+Mayús+Enter |
| Mostrar el código de un diseño de Windows Forms | **Ver Código** | F7 | F7 |
| Abrir las opciones | **Herramientas > Opciones** | – | – |
| Ayuda contextual | **Ayuda > Ayuda Contextual** | F1 | F1 |
| Temas de ayuda | **Ayuda > Temas de Ayuda** | Alt+F1 | Option+F1 |

## Esquema SharpDevelop {#sharpdevelop}

Estas son las teclas de la 6.0.0.

### Archivos {#sd-files}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Crear un archivo | **Archivo > Nuevo > Archivo** | Ctrl+N | Cmd+N |
| Crear una solución | **Archivo > Nuevo > Solución** | Ctrl+Mayús+N | Cmd+Mayús+N |
| Abrir un archivo | **Archivo > Abrir > Archivo** | Ctrl+O | Cmd+O |
| Abrir un proyecto o una solución | **Archivo > Abrir > Proyecto/Solución** | Ctrl+Mayús+O | Cmd+Mayús+O |
| Guardar | **Archivo > Guardar** | Ctrl+S | Cmd+S |
| Guardar todo | **Archivo > Guardar todos** | Ctrl+Mayús+S | Cmd+Mayús+S |
| Cerrar el archivo | **Archivo > Cerrar > Archivo** | Ctrl+F4 | Cmd+F4 |
| Cerrar la solución | **Archivo > Cerrar > Solución** | Ctrl+Mayús+F4 | Cmd+Mayús+F4 |
| Volver a cargar el archivo desde el disco | **Archivo > Volver a cargar el archivo** | Ctrl+Mayús+U | Cmd+Mayús+U |
| Imprimir | **Archivo > Imprimir** | Ctrl+P | Cmd+P |

### Edición {#sd-editing}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Deshacer, rehacer | **Editar > Deshacer**, **Editar > Rehacer** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Cortar, copiar, pegar | **Editar > Cortar**, **Copiar**, **Pegar** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Pegar desde el historial del portapapeles | **Editar > Insertar > Pegar desde el anillo del portapapeles** | Ctrl+Mayús+V | Cmd+Mayús+V |
| Insertar un nuevo GUID | **Editar > Insertar > Insertar nuevo GUID** | Ctrl+Mayús+G | Cmd+Mayús+G |
| Seleccionar todo | **Editar > Seleccionar Todo** | Ctrl+A | Cmd+A |
| Eliminar la línea | **Eliminar la línea** | Ctrl+D | Cmd+D |
| Rodear la selección con código | **Editar > Formato > Rodear con** | Ctrl+J | Cmd+J |
| Convertir la selección en comentario | **Editar > Formato > Comentar región** | Ctrl+/ | Cmd+/ |
| Sangrar | **Editar > Formato > Indentar** | Ctrl+I | Cmd+I |
| Volver a dar formato | **Editar > Formato > Volver a dar formato** | Ctrl+Mayús+I | Cmd+Mayús+I |
| Mostrar correcciones rápidas | La bombilla | Ctrl+T | Cmd+T |
| Contraer o expandir el bloque del cursor | **Editar > Plegado > Alternar el plegado** | Ctrl+Mayús+M | Cmd+Mayús+M |
| Contraer o expandir todos los bloques | **Editar > Plegado > Invertir todos los pliegues** | Ctrl+Mayús+L | Cmd+Mayús+L |
| Contraer los cuerpos de los métodos | **Editar > Plegado > Mostrar definiciones solamente** | Ctrl+Mayús+P | Cmd+Mayús+P |

### Búsqueda y navegación {#sd-search-and-navigation}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Buscar | **Buscar > Buscar** | Ctrl+Mayús+F | Cmd+Mayús+F |
| Buscar la siguiente coincidencia | **Buscar > Buscar siguiente** | F3 | F3 |
| Reemplazar | **Buscar > Reemplazar** | Ctrl+H | Control+H |
| Ir a una línea, un tipo o un archivo | **Buscar > Ir a** | Ctrl+G | Cmd+G |
| Ir a la definición | **Buscar > Ir a Definición** | Ctrl+Enter | Cmd+Enter |
| Buscar todos los usos | **Buscar > Buscar referencias** | F12 | F12 |
| Ir a la implementación | **Buscar > Ir a implementación** | Ctrl+F12 | Cmd+F12 |
| Buscar símbolos derivados | **Buscar > Buscar símbolos derivados** | F6 | F6 |
| Buscar símbolos base | **Buscar > Buscar símbolos base** | Mayús+F6; Ctrl+F6 | Mayús+F6; Cmd+F6 |
| Ir a la llave correspondiente | **Buscar > Ir a Llave correspondiente** | Ctrl+B | Cmd+B |
| Cambiar el nombre de un símbolo | **Buscar > Cambiar nombre** | Ctrl+R | Cmd+R |
| Poner o quitar un marcador | **Buscar > Alternar marcador** | Ctrl+M | Control+M |
| Ir al marcador siguiente o anterior | **Buscar > Próximo Marcador**, **Marcador Previo** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Compilación y depuración {#sd-building-and-debugging}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilar la solución | **Generar > Generar Solución** | F8 | F8 |
| Volver a compilar la solución | **Generar > Re-generar Solución** | Alt+F8 | Option+F8 |
| Compilar o volver a compilar el proyecto seleccionado | Los comandos del proyecto en el menú **Generar** | F9 / Alt+F9 | F9 / Option+F9 |
| Detener una compilación en curso | **Generar > Abortar Generación** | Pause | Pause |
| Ejecutar, o continuar tras una parada | **Depurar > Ejecutar**, **Continuar la depuración** | F5 / F5 | F5 / F5 |
| Ejecutar sin el depurador | **Depurar > Ejecutar sin depurador** | Ctrl+F5 | Control+F5 |
| Ejecutar la última compilación | **Depurar > Ejecutar último build** | Ctrl+Mayús+F5 | Cmd+Mayús+F5 |
| Detener el programa | **Depurar > Detener el proceso** | Mayús+F5 | Mayús+F5 |
| Paso a paso por procedimientos, por instrucciones y para salir | **Depurar > Paso a paso por procedimientos**, **Paso a paso por instrucciones**, **Paso a paso para salir** | F10 / F11 / Mayús+F11 | F10 / F11 / Mayús+F11 |
| Entrar en una sola llamada de la línea | **Paso a paso por instrucciones específico** | Mayús+Alt+F11 | Mayús+Option+F11 |
| Poner o quitar un punto de interrupción | **Depurar > Alternar Punto de Interrupción** | F7 | F7 |
| Ejecutar hasta la línea del punto de inserción al depurar (a partir de la 6.0.1) | **Ejecutar hasta el cursor** | Ctrl+F10 | Cmd+F10 |
| Ejecutar hasta la línea del punto de inserción sin detenerse en los puntos de interrupción | **Forzar ejecución hasta el cursor** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Examinar un valor mientras el programa está detenido | **Inspección rápida** | Mayús+F9 | Mayús+F9 |
| Enviar código a [C# o F# Interactive](interactive.md) | **Editar > Enviar a C# Interactive**, **Enviar a F# Interactive** | Alt+Enter | Option+Enter |
| Inspeccionar una expresión | **Depurar > Agregar expresión de inspección** | Ctrl+F7 | Cmd+F7 |

### Ventanas y paneles {#sd-windows-and-pads}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrar el panel Propiedades | **Ver > Propiedades** | F4 | F4 |
| Mostrar el terminal | **Ver > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Iniciar otro terminal | **Ver > Nuevo terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ir a la pestaña siguiente o anterior | **Ventana > Siguiente ventana**, **Ventana previa** | Ctrl+Tab / Ctrl+Mayús+Tab | Control+Tab / Control+Mayús+Tab |
| Mantener abierta una pestaña de vista previa | **Ventana > Mantener pestaña abierta** | Ctrl+Alt+Home | Cmd+Option+Home |
| Ayuda contextual | **Ayuda > Ayuda Contextual** | F1 | F1 |
| Temas de ayuda | **Ayuda > Temas de Ayuda** | Alt+F1 | Option+F1 |

## Esquema Rider {#rider}

Solo se indican los comandos que tienen una tecla en este esquema.

### Archivos {#rider-files}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Crear un archivo | **Archivo > Nuevo > Archivo** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Abrir un archivo | **Archivo > Abrir > Archivo** | Ctrl+O | Cmd+O |
| Abrir un proyecto o una solución | **Archivo > Abrir > Proyecto/Solución** | Ctrl+Mayús+O | Cmd+Mayús+O |
| Guardar | **Archivo > Guardar** | Ctrl+S | Cmd+S |
| Guardar todo | **Archivo > Guardar todos** | Ctrl+Mayús+S | Cmd+Mayús+S |
| Cerrar el archivo | **Archivo > Cerrar > Archivo** | Ctrl+F4 | Cmd+F4 |
| Cerrar la solución | **Archivo > Cerrar > Solución** | Ctrl+Mayús+F4 | Cmd+Mayús+F4 |
| Imprimir | **Archivo > Imprimir** | Ctrl+P | Cmd+P |

### Edición {#rider-editing}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Deshacer, rehacer | **Editar > Deshacer**, **Editar > Rehacer** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Cortar, copiar, pegar | **Editar > Cortar**, **Copiar**, **Pegar** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Pegar desde el historial del portapapeles | **Editar > Insertar > Pegar desde el anillo del portapapeles** | Ctrl+Mayús+V | Cmd+Mayús+V |
| Insertar un nuevo GUID | **Editar > Insertar > Insertar nuevo GUID** | Ctrl+Mayús+G | Cmd+Mayús+G |
| Seleccionar todo | **Editar > Seleccionar Todo** | Ctrl+A | Cmd+A |
| Rodear la selección con código | **Editar > Formato > Rodear con** | Ctrl+Alt+T | Cmd+Option+T |
| Convertir la selección en comentario | **Editar > Formato > Comentar región** | Ctrl+/ | Cmd+/ |
| Sangrar | **Editar > Formato > Indentar** | Ctrl+Alt+I | Cmd+Option+I |
| Volver a dar formato | **Editar > Formato > Volver a dar formato** | Ctrl+Alt+L | Cmd+Option+L |
| Mostrar correcciones rápidas | La bombilla | Alt+Enter | Option+Enter |
| Contraer o expandir el bloque del cursor | **Editar > Plegado > Alternar el plegado** | Ctrl+. | Cmd+. |
| Contraer o expandir todos los bloques | **Editar > Plegado > Invertir todos los pliegues** | Ctrl+Mayús+Num - | Cmd+Mayús+Num - |
| Contraer los cuerpos de los métodos | **Editar > Plegado > Mostrar definiciones solamente** | Ctrl+Mayús+P | Cmd+Mayús+P |

### Búsqueda y navegación {#rider-search-and-navigation}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Buscar | **Buscar > Buscar** | Ctrl+Mayús+F | Cmd+Mayús+F |
| Buscar la siguiente coincidencia | **Buscar > Buscar siguiente** | F3 | F3 |
| Reemplazar | **Buscar > Reemplazar** | Ctrl+R; Ctrl+Mayús+R | Cmd+R; Cmd+Mayús+R |
| Ir a una línea, un tipo o un archivo | **Buscar > Ir a** | Ctrl+G; Ctrl+N; Ctrl+Mayús+N | Cmd+G; Cmd+N; Cmd+Mayús+N |
| Ir a la definición | **Buscar > Ir a Definición** | Ctrl+B | Cmd+B |
| Ir a la definición del tipo | **Ir a la definición del tipo** | Ctrl+Mayús+B | Cmd+Mayús+B |
| Buscar todos los usos | **Buscar > Buscar referencias** | Alt+F7 | Option+F7 |
| Ir a la implementación | **Buscar > Ir a implementación** | Ctrl+Alt+B | Cmd+Option+B |
| Buscar símbolos derivados | **Buscar > Buscar símbolos derivados** | F6 | F6 |
| Buscar símbolos base | **Buscar > Buscar símbolos base** | Ctrl+U | Cmd+U |
| Ir a la llave correspondiente | **Buscar > Ir a Llave correspondiente** | Ctrl+Mayús+M | Cmd+Mayús+M |
| Ir hacia atrás, ir hacia delante | **Navegar Atrás**, **Navegar Adelante** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Cambiar el nombre de un símbolo | **Buscar > Cambiar nombre** | Mayús+F6 | Mayús+F6 |
| Poner o quitar un marcador | **Buscar > Alternar marcador** | F11 | F11 |

### Compilación y depuración {#rider-building-and-debugging}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Compilar la solución | **Generar > Generar Solución** | Ctrl+F9 | Cmd+F9 |
| Detener una compilación en curso | **Generar > Abortar Generación** | Pause | Pause |
| Ejecutar, o continuar tras una parada | **Depurar > Ejecutar**, **Continuar la depuración** | Mayús+F9 / F9 | Mayús+F9 / F9 |
| Ejecutar sin el depurador | **Depurar > Ejecutar sin depurador** | Mayús+F10 | Mayús+F10 |
| Ejecutar la última compilación | **Depurar > Ejecutar último build** | Ctrl+Mayús+F5 | Cmd+Mayús+F5 |
| Detener el programa | **Depurar > Detener el proceso** | Ctrl+F2 | Cmd+F2 |
| Asociarse a un programa en ejecución | **Depurar > Asociar al proceso** | Ctrl+Alt+F5 | – |
| Paso a paso por procedimientos, por instrucciones y para salir | **Depurar > Paso a paso por procedimientos**, **Paso a paso por instrucciones**, **Paso a paso para salir** | F8 / F7 / Mayús+F8 | F8 / F7 / Mayús+F8 |
| Entrar en una sola llamada de la línea | **Paso a paso por instrucciones específico** | Mayús+F7 | Mayús+F7 |
| Poner o quitar un punto de interrupción | **Depurar > Alternar Punto de Interrupción** | Ctrl+F8 | Cmd+F8 |
| Ejecutar hasta la línea del punto de inserción al depurar (a partir de la 6.0.1) | **Ejecutar hasta el cursor** | Alt+F9 | Option+F9 |
| Ejecutar hasta la línea del punto de inserción sin detenerse en los puntos de interrupción | **Forzar ejecución hasta el cursor** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Examinar un valor mientras el programa está detenido | **Inspección rápida** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Enviar código a [C# o F# Interactive](interactive.md) | **Editar > Enviar a C# Interactive**, **Enviar a F# Interactive** | Ctrl+\\ | Cmd+\\ |
| Inspeccionar una expresión | **Depurar > Agregar expresión de inspección** | Ctrl+F7 | Cmd+F7 |

### Ventanas y paneles {#rider-windows-and-pads}

| Para hacer esto | Comando | Windows, Linux | macOS |
|---|---|---|---|
| Mostrar el panel Propiedades | **Ver > Propiedades** | F4 | F4 |
| Mostrar el panel Proyectos | **Ver > Proyectos** | Alt+1 | Cmd+1 |
| Mostrar el panel Salida | **Ver > Salida** | Alt+4 | Cmd+4 |
| Mostrar el panel Esquema | **Ver > Esquema** | Alt+7 | Cmd+7 |
| Mostrar la Lista de errores | **Ver > Lista de errores** | Alt+6 | Cmd+6 |
| Mostrar el panel Resultados de la búsqueda | **Ver > Herramientas > Resultados de la búsqueda** | Alt+3 | Cmd+3 |
| Mostrar el panel Marcadores | **Ver > Herramientas > Marcadores** | Mayús+F11 | Mayús+F11 |
| Mostrar el panel Pruebas unitarias | **Ver > Herramientas > Pruebas unitarias** | Alt+Mayús+8 | Cmd+Mayús+8 |
| Mostrar el panel Cambios de Git | **Ver > Cambios de Git** | Alt+0 | Cmd+0 |
| Abrir Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| Mostrar los paneles del depurador: Puntos de interrupción, Pila de llamadas, Subprocesos | **Ver > Depurar** | Ctrl+Mayús+F8 / – / – | Cmd+Mayús+F8 / – / – |
| Mostrar el terminal | **Ver > Terminal** | Alt+F12 | Option+F12 |
| Iniciar otro terminal | **Ver > Nuevo terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Ir a la pestaña siguiente o anterior | **Ventana > Siguiente ventana**, **Ventana previa** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Mayús+Tab | Option+Right; Control+Tab / Option+Left; Control+Mayús+Tab |
| Mantener abierta una pestaña de vista previa | **Ventana > Mantener pestaña abierta** | Ctrl+Alt+Home | Cmd+Option+Home |
| Abrir las opciones | **Herramientas > Opciones** | Ctrl+Alt+S | Cmd+Option+S |
| Ayuda contextual | **Ayuda > Ayuda Contextual** | F1 | F1 |
| Temas de ayuda | **Ayuda > Temas de Ayuda** | Alt+F1 | Option+F1 |

## macOS {#macos}

En las tablas, la columna de macOS nombra las teclas como en un Mac. La tecla Control funciona donde funciona Command, así que una tecla cuya combinación con Command se reserva macOS se escribe con Control.

- Las teclas F controlan el Mac hasta que mantiene pulsada Fn o activa **Usar las teclas F1, F2, etc. como teclas de función estándar** en los ajustes de teclado de macOS.
- macOS muestra el escritorio con F11. Cambie esa tecla en los ajustes de teclado o asigne otra tecla al comando.
- Un teclado de Mac no tiene tecla Pausa ni Interrumpir.

## Linux {#linux}

Linux tiene las mismas teclas que Windows. El escritorio puede quedarse con una tecla antes de que OpenDevelop la reciba. Por ejemplo, en Ubuntu Ctrl+Alt+T abre un terminal, Ctrl+Alt+L puede bloquear la pantalla, Ctrl+Alt+F10 no llega, Ctrl+Alt+Left y Ctrl+Alt+Right pueden cambiar de área de trabajo, y Alt+F7, Alt+F8 y Alt+F10 mueven, cambian de tamaño y maximizan las ventanas. Asigne otra tecla al comando en **Herramientas > Opciones > General > Teclado**, o cambie la tecla del escritorio.

## Windows {#windows}

AltGr con una letra siempre escribe su carácter. Para un atajo con Ctrl+Alt, use la tecla Alt de la izquierda.
