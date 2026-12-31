# Ventanas, paneles y diseños

La ventana del IDE está formada por **paneles** alrededor del editor. El panel Proyectos, el panel Propiedades y el panel Salida son paneles. Un **diseño** es una disposición de ellos.

Partes de esta página proceden de la lectura del código fuente de OpenDevelop y no se probaron en el IDE. Esas partes lo indican.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Conocer OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Mostrar y ocultar un panel {#show-and-hide-a-pad}

El menú **Ver** enumera los paneles: Herramientas, Esquema, Errores, Lista de tareas, Salida, Propiedades (F4), Proyectos, Consola del Administrador de paquetes y Diseñador de Thumbnail WPF. El elemento **Herramientas** que hay debajo contiene más: Resultados de la búsqueda, Marcadores, Vista de definición, Pruebas unitarias y Consulta XPath. El elemento **Depurar** contiene los paneles de depuración: Puntos de interrupción, Pila de llamadas, Consola, Módulos Cargados, Variables locales, Subprocesos e Inspección. **Terminal**, [C# Interactive y F# Interactive](interactive.md) están también en el menú Ver.

Un panel que no está abierto no se ve en la ventana. Elija su elemento en el menú Ver para mostrarlo. El botón de cierre de la barra de título de un panel lo vuelve a ocultar. Un panel que ocultó se vuelve a abrir en su propio lado, como el Terminal en la parte inferior. En una ventana nueva, el panel Esquema está oculto en el lado izquierdo y los paneles Resultados de la búsqueda, Marcadores y Vista de definición están ocultos en la parte inferior.

Según el código fuente, la barra de título de un panel tiene tres botones:

- La flecha abre un menú con los comandos Float, Detach to window, Acoplar, Auto hide y Ocultar. Compruebe los nombres exactos en pantalla.
- El icono de pin activa y desactiva el ocultamiento automático. Un panel que se oculta automáticamente se contrae hacia el borde de la ventana.
- La cruz cierra el panel.

Arrastre un panel a otro lado de la ventana o déjelo flotante. La biblioteca de acoplamiento lo admite y nada en OpenDevelop lo desactiva; no se probó. No hay ningún comando que restablezca un solo panel.

En macOS y Linux, también puede arrastrar un panel o un documento a una ventana flotante, mover esa ventana por su única pestaña y volver a acoplarla, incluso en otra ventana flotante. Con Wayland en Linux, un programa no puede elegir dónde están sus ventanas. Por eso, un panel flotante vuelve a abrirse en un lugar que elige el sistema; se conservan su tamaño, su acoplamiento y su ocultamiento automático.

Cuando cierra la última pestaña de un grupo o de una ventana, se activa el documento que usó antes, por lo que los comandos del menú **Ventana** siguen disponibles.

## Diseños {#layouts}

Un diseño es la disposición de los paneles, guardada con un nombre. Los diseños están en el menú **Ventana** de OpenDevelop 6.0:

| Elemento de menú | Qué hace |
|---|---|
| **Save Window Layout...** | Guarda la disposición actual con un nombre que usted escribe. |
| **Aplicar diseño de ventanas** | Un submenú. Enumera **Diseño predeterminado**, **Diseño del descompilador** y **Solo documentos**, y después los diseños que haya guardado. |
| **Manage Window Layouts...** | Abre una ventana para sus diseños guardados. |
| **Restablecer diseño de ventanas** | Vuelve a la disposición estándar. |

A partir de la 6.0.1, para recuperar su propia disposición después de **Solo documentos** o de un diseño guardado, vuelva a elegir el diseño marcado. Los cambios que haya hecho en los paneles mientras tanto se pierden.

La lista antigua de la barra de herramientas que decía **Diseño predeterminado**, y la entrada **&lt;Edit&gt;** con su ventana **Edit layouts**, no están en esta versión.

Estos pasos se probaron con una versión de prueba de 6.0.0 en macOS mediante la automatización del IDE, que hace lo mismo que los elementos de menú sin sus ventanas. No abrí con el mouse **Save Window Layout...**, **Manage Window Layouts...** ni el submenú **Aplicar diseño de ventanas**; los nombres del submenú proceden de la lista de menús de la automatización:

- Con los paneles Proyectos, Propiedades y Lista de tareas abiertos, guardé el diseño como `Mine`. Después oculté todos los paneles. La ventana mostraba solo las barras de herramientas y el área del editor. Al aplicar `Mine` volvieron los tres paneles a donde estaban.
- **Solo documentos** ocultó todos los paneles del mismo modo.
- Cambiar el nombre de un diseño y eliminarlo funcionó, y la lista guardada se actualizó. Aplicar un nombre que no existe reportó un error y no cambió nada.
- **Restablecer diseño de ventanas** volvió a poner las pestañas Proyectos, Pruebas unitarias y Herramientas a la izquierda, el panel Propiedades a la derecha, y mantuvo la Lista de tareas abajo, como en el diseño predeterminado. El panel Lista de tareas que estaba abierto siguió abierto.

Más de la misma versión:

- Un diseño que guardé seguía en la lista después de cerrar el IDE y volver a iniciarlo con la misma carpeta de configuración, y al aplicarlo reportó que se había hecho correctamente.
- Al cambiar al **Diseño del descompilador**, las pestañas Proyectos, Cuadro de herramientas y Pruebas unitarias quedaron a la izquierda, el panel Buscar encima del editor, las pestañas Propiedades y Chat a la derecha, y los paneles Analizar, Lista de errores, Salida y Lista de tareas abajo.
- Depuré un pequeño programa de consola hasta un punto de interrupción. Durante la sesión, el diseño activo se llamaba Debug, y después de detener la sesión volvió a ser Default.

Lo que no probé: abrir **Save Window Layout...** y **Manage Window Layouts...** con el mouse. Cuando ejecuté esos comandos desde la automatización del IDE no apareció ninguna ventana, así que no pude ver su aspecto. Los propios menús son ventanas emergentes en las que mi herramienta de pruebas no puede hacer clic.

## Pantalla completa {#full-screen}

**Ver > Pantalla completa** hace que la ventana cubra toda la pantalla principal sin marco. Vuelva a elegirlo para salir. No tiene método abreviado. Esto procede del código fuente; no se comprobó qué aspecto tiene en macOS.

## Dónde se guardan los diseños {#where-layouts-are-stored}

Los diseños guardados son archivos de la carpeta `layouts/saved` de la carpeta de configuración. Un archivo, `Index.xml`, los enumera, y cada diseño es un archivo con un nombre generado, como `27bb7569974c484eadfeae97ace0019a.xml`. La disposición integrada es `layouts/Default.xml`.

| Sistema | Carpeta de configuración |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Solo miré los archivos en la carpeta de configuración de una ejecución de prueba en macOS; las carpetas de Windows y Linux proceden del código fuente. La opción de inicio `-configdir:<folder>` mueve toda la carpeta de configuración.
