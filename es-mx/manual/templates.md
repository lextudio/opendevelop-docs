# Tipos de proyecto y lenguajes

**Archivo > Nuevo > Solución** abre la ventana Nuevo proyecto. Sus plantillas proceden del SDK de .NET seleccionado en **Herramientas > Opciones > General > .NET SDK**, así que la lista es la que muestra `dotnet new list` para ese SDK. Las plantillas que agregue con `dotnet new install` aparecen también.

La ventana tiene dos pasos: primero elige una plantilla y después pone nombre y configura el proyecto. Esta página describe la ventana de OpenDevelop 6.0 en macOS. Las versiones anteriores tenían una sola página.

## Paso 1: elegir una plantilla {#step-1-choose-a-template}

![El primer paso de la ventana Nuevo proyecto, con la búsqueda limitada a Console App](../../manual/images/new-project.png)

Cada plantilla aparece con su icono, su descripción y una línea con sus lenguajes y etiquetas, como `C# · F# · VB · Common · Console`. La línea de debajo de la lista indica cuántas plantillas se muestran.

- **Cuadro de búsqueda.** Escriba parte de un nombre, un nombre corto, una descripción o una etiqueta, como `console` o `blazor`. El cuadro muestra el método abreviado Ctrl+E, que no probé. Con `console`, la línea decía "1 of 238 template(s) match." Cuando el IDE se ejecuta en otro idioma, las plantillas del SDK tienen nombres en ese idioma si el SDK los tiene. Entonces el cuadro no encuentra el nombre en inglés, pero sí el nombre corto, como `console`, `classlib`, `xunit` o `webapi`.
- **Lado izquierdo.** **Tipo de proyecto** limita la lista a un grupo: **Consola**, **Escritorio**, **Web**, **Móvil**, **Biblioteca**, **Prueba**, **Nube y servicios**, **AI** u **Other**. **Plataforma** la limita a las plantillas para **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** o **Tizen**. **Todos los tipos de proyecto** muestra todo; en la compilación usada para esta página eran 55 entradas. Después de crear un proyecto, una entrada **Recientes** arriba enumera las plantillas que usó. La ventana recuerda además el grupo que eligió por última vez.
- **Cuadro de lenguaje.** El cuadro situado junto al campo de búsqueda filtra por lenguaje. Empieza en **Todos los lenguajes**. No pude comprobar qué opciones ofrece, porque la herramienta de pruebas no puede leer su lista abierta.

Seleccione una plantilla y elija **Siguiente**.

## Paso 2: configurar el proyecto {#step-2-set-up-the-project}

![El segundo paso de la ventana Nuevo proyecto para Console App](../../manual/images/new-project-configure.png)

El título nombra la plantilla y su lenguaje, por ejemplo "Configure su nuevo proyecto: Console App (C#)".

1. Escriba el **Nombre del proyecto** y compruebe la **Ubicación**, sobre todo la primera vez. El **Nombre de la solución** sigue al nombre del proyecto a menos que lo cambie. La línea de abajo, **Crear en**, muestra la carpeta que se creará.
2. Deje seleccionado **Crear directorio para la solución** para poner el archivo de solución en una carpeta propia.
3. **Lenguaje** muestra el lenguaje de la plantilla, con la versión de .NET, como `C# (.NET 10)`.
4. Establezca las **Opciones de la plantilla** si lo necesita. Son las opciones de la propia plantilla. Console App, por ejemplo, ofrece **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** y **Enable native AOT publish**. **Opciones adicionales de la plantilla (avanzado)** admite cualquier otra opción tal como la escribiría después de `dotnet new`.
5. Elija **Crear**. Con un nombre de proyecto vacío, el botón está deshabilitado. **Atrás** vuelve al primer paso.

Cuando elegí **Crear**, OpenDevelop escribió `HelloWorld.slnx` y la carpeta del proyecto. Antes de abrir la solución, preguntó si confío en la carpeta; consulte [Su primer proyecto](first-project.md#open-a-project-you-already-have).

## Proyectos que no son de .NET {#folder-projects}

A partir de la versión 6.0.1, Nuevo proyecto también puede crear un proyecto que una solución no puede contener, como uno de Lazarus. OpenDevelop no tiene ninguna plantilla así; proviene de una extensión o es una que usted agregó con `dotnet new install`.

Con una plantilla así, OpenDevelop no escribe ninguna solución y oculta los campos de la solución. El proyecto nuevo se abre como carpeta, igual que con [Abrir una carpeta](projects.md#open-a-folder). Deje marcado **Crear directorio para el proyecto** para colocar el proyecto en una carpeta con su nombre; si no lo marca, los archivos van directamente a la ubicación. Estas plantillas no aparecen al agregar un proyecto a una solución abierta.

Si escribe una plantilla así, agregue la etiqueta `"opens": "folder"` en su `template.json`.

## Qué plantilla para cada tarea {#which-template-for-which-job}

| Quiere | Busque |
|---|---|
| Un programa de línea de comandos | **Console App** |
| Una biblioteca para compartir código | **Class Library** |
| Una aplicación de escritorio para Windows | **WPF Application** o **Windows Forms App**; consulte [marcos de interfaz de usuario](../ui-framework/README.md) |
| Una aplicación de WPF para Windows, macOS y Linux | **WPF Application (OpenAvalon)**. Probada en macOS: se compila, se inicia con F5 y se abre en el diseñador |
| Un sitio o servicio web | Plantillas de **ASP.NET Core**, **Blazor Web App**, **Web API**, **Worker Service** |
| Pruebas | Proyectos de prueba de **xUnit**, **MSTest** o **NUnit**; consulte [Pruebas unitarias](unit-testing.md) |
| Una aplicación para teléfono o multiplataforma | **.NET MAUI**, **Avalonia**, **Uno Platform** |

A partir de la 6.0.1, en macOS y Linux las plantillas de WPF y Windows Forms de Microsoft están al final de la lista, tienen la marca **Solo Windows** e indican la plantilla de OpenAvalon que se ejecuta en todas partes. Cuando crea ahí un proyecto así, OpenDevelop pregunta si debe agregar `EnableWindowsTargeting`, que el proyecto necesita para compilarse fuera de Windows. **Cancelar** regresa a la ventana.

Los diseñadores de WPF y Windows Forms se describen en [Diseñadores visuales](designers.md).
