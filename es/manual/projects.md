# Proyectos y soluciones

Una **solución** agrupa los proyectos que van juntos, y un **proyecto** compila un programa o una biblioteca. El panel **Proyectos**
muestra ambos como un árbol: la solución, sus proyectos, y los archivos y las dependencias de cada proyecto. Si el panel no está
visible, ábralo desde el menú **Ver**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Abrir un proyecto que ya tiene](walkthroughs/open-existing-project.md), [Trabajar con varios proyectos](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Abrir una solución {#open-a-solution}

Elija **Archivo > Abrir > Proyecto/Solución** (Ctrl+Mayús+O) y seleccione un archivo de solución (`.sln` o `.slnx`) o un archivo de proyecto.
Un archivo de proyecto se abre en una solución propia. Para crear una nueva, consulte [Su primer proyecto](first-project.md).

### Cuando OpenDevelop ya está abierto {#choose-a-window}

A partir de la 6.0.1: si vuelve a iniciar OpenDevelop con archivos para abrir, por ejemplo desde un administrador de archivos o la línea de comandos, pregunta **En qué ventana desea abrir** esos archivos. Elija una de las ventanas abiertas o **Nueva ventana** y haga clic en **Aceptar**. **Cancelar** no abre nada. Una solución, un proyecto o una carpeta se abre siempre en una ventana propia.

## Los proyectos deben ser de estilo SDK {#sdk-style}

OpenDevelop solo admite proyectos de estilo SDK. El archivo de un proyecto así nombra un SDK, normalmente en su primera línea:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Un archivo de proyecto antiguo tiene un `ToolsVersion`, importa él mismo archivos como `Microsoft.CSharp.targets` y enumera todos los archivos de código fuente. A menudo tiene un
`packages.config` al lado. Un proyecto así no se admite, aunque parezca que una parte funciona. Conviértalo primero:

- **Con una herramienta:** en Visual Studio para Windows, pida al agente de modernización de GitHub Copilot que convierta sus proyectos al estilo SDK. También pasa
  `packages.config` a referencias de paquetes. Consulte [Conversión al estilo SDK](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) (en inglés) en la documentación de Microsoft. El .NET Upgrade
  Assistant, más antiguo, está en desuso.
- **A mano:** cree un proyecto nuevo del mismo tipo y agréguele sus archivos de código fuente, paquetes y referencias. Microsoft describe
  [el archivo de proyecto](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files) (en inglés).

No he probado la herramienta.

Los proyectos de C++ (`.vcxproj`) son la excepción. Necesitan un complemento y solo funcionan en Windows: consulte [Proyectos de C++](cpp-projects.md).

## Abrir una carpeta {#open-a-folder}

**Archivo > Abrir > Abrir carpeta** abre una carpeta que no necesita una solución. El panel **Proyectos** muestra entonces una **Vista de carpeta** de sus archivos, sin `node_modules`, y el título del panel lo indica. El botón **Cambiar entre soluciones y vistas disponibles** del panel cambia entre la carpeta y las soluciones que contiene.

La vista de carpeta sigue los archivos y carpetas que otros programas crean, cambian de nombre o eliminan, así que no necesita
**Actualizar**. Lo comprobé en macOS con Apple silicon, no en Windows ni en
Linux.

## Aplicaciones de C# basadas en archivos {#file-based-apps}

Un solo archivo `.cs` con directivas `#:`, que `dotnet run` ejecuta sin un proyecto, funciona en el IDE. Abra
su carpeta y después el archivo: el editor lo analiza como un programa de este tipo. **Generar > Generar aplicación basada en archivos** lo compila, y
**Generar > Convertir aplicación basada en archivos en proyecto** escribe un proyecto en una carpeta junto al archivo y conserva el archivo.

El archivo no necesita ninguna directiva: también sirve un archivo `.cs` con instrucciones de nivel superior o con un método estático `Main`, salvo que su carpeta o una
carpeta superior tenga un proyecto de C# (`.csproj` o `.shproj`). En ese caso, el archivo pertenece a ese proyecto.

| Para hacer esto | Comando |
|---|---|
| Depurar el archivo, con puntos de interrupción | F5, o **Depurar aplicación basada en archivos** en el menú contextual del editor |
| Ejecutarlo en el panel **Terminal** | Ctrl+F5 (Alt+F5 en macOS), o **Ejecutar aplicación basada en archivos** en el menú contextual del editor |

Los dos comandos del menú contextual funcionan también sin una carpeta abierta o con una solución abierta. Con una solución abierta, F5 inicia la solución.

En una carpeta abierta, F5 y Ctrl+F5 inician el archivo del editor activo. Si ese archivo no se puede ejecutar por sí solo, buscan otro programa en la carpeta,
como el único archivo `.cs` de este tipo en su nivel superior. Si hay varios, OpenDevelop le pide que abra el que quiera ejecutar.

Para dar al programa argumentos o variables de entorno, elija **Depurar > Configuración de inicio de la aplicación basada en archivos**. Abre un archivo junto al programa, como
`hello.run.json` para `hello.cs`. Establezca ahí `commandLineArgs`. F5 y Ctrl+F5 lo usan.

Lo probé con un programa pequeño en una versión de prueba de la 6.0.0 en macOS con Apple silicon: el punto de interrupción, las variables y la salida funcionaron. Probé los argumentos mediante la automatización del IDE. No probé Windows ni Linux.

## Proyectos de Node {#node-projects}

OpenDevelop también tiene proyectos de Node (`.nodeproj`). En una carpeta con un `package.json`, **Cambiar entre soluciones y vistas disponibles** ofrece crear uno.

Un proyecto nuevo se carga en macOS. No comprobé Windows ni Linux.

## Agregar a un proyecto {#add-to-a-project}

El menú **Proyecto** y el menú contextual del panel **Proyectos** comparten los comandos de **Agregar**:

| Para hacer esto | Comando |
|---|---|
| Crear un proyecto en la solución | **Agregar > Nuevo proyecto** |
| Crear un archivo a partir de una plantilla, como una clase | **Agregar > Nuevo elemento** |
| Crear un archivo o una carpeta vacíos | **Agregar > Nuevo archivo**, **Agregar > Nueva carpeta** |
| Usar un archivo o una carpeta que ya existe | **Agregar > Agregar archivo existente**, **Agregar > Agregar carpeta existente** |

Algunos comandos solo aparecen donde tienen sentido. **Agregar > Nuevo proyecto**, por ejemplo, se ofrece en una solución.

A partir de la versión 6.0.1, **Agregar > Nuevo elemento** tiene plantillas de **Ventana de WPF**, **Control de usuario de WPF**, **Página de WPF** y **Diccionario de recursos de WPF**, y de **Formulario de Windows** y **Control de usuario de Windows Forms**, en C# y Visual Basic. Aparecen al principio de la lista, y solo en un proyecto que usa WPF o Windows Forms (`UseWPF` o `UseWindowsForms`). Un archivo C# nuevo recibe el espacio de nombres raíz del proyecto, seguido de los nombres de sus carpetas.

Una carpeta nueva aparece enseguida en el panel, y usted escribe su nombre en su fila, como cuando [cambia el nombre](#rename) de algo.

### Soltar, copiar y mover archivos {#drop-and-paste}

Puede llevar archivos a un proyecto con el ratón o con el portapapeles:

- **Desde el Explorador o el Finder:** suelte archivos o carpetas en un proyecto, una carpeta o un archivo del panel **Proyectos**, o cópielos allí y péguelos en el panel. OpenDevelop los copia en el proyecto.
- **Dentro del panel:** arrastre un archivo a otra carpeta para moverlo. Mantenga pulsada Ctrl para copiarlo. Un archivo que arrastra a otro proyecto se copia.
- **Con el teclado:** Ctrl+X, Ctrl+C y Ctrl+V funcionan en el panel.

Cuando suelta un archivo sobre otro archivo del proyecto, OpenDevelop pregunta dónde va. **Debajo de ese archivo** hace que dependa de ese archivo, como `Form1.Designer.cs` depende de `Form1.cs`. **En su carpeta** lo pone junto al archivo.

Un archivo con el mismo nombre solo se sustituye después de preguntar. Cuando mueve, cambia de nombre, copia, excluye, incluye o elimina un formulario o una ventana, sus archivos de diseñador y de recursos lo acompañan.

El panel también muestra todos los archivos de un proyecto, como páginas de Razor, hojas de estilos e imágenes.

Esta sección procede del código fuente y de las notas de la versión. No la he probado.

El panel sigue los archivos que otro programa crea o elimina en una carpeta de proyecto. También puede hacer clic con el botón derecho en el panel y elegir **Actualizar** para volver a cargar el árbol desde el disco.

### Establecer cómo se compila un archivo {#file-properties}

Seleccione un archivo en el panel **Proyectos**. El panel **Propiedades** tiene estas opciones del archivo:

- **Acción de compilación** indica qué hace la compilación con el archivo, como `Compile`, `Content`, `Resource` o `None`. La lista contiene las acciones del proyecto.
- **Copiar al directorio de salida** indica si el archivo se copia junto al programa.
- **Herramienta Personalizada** y **Espacio de nombres de la herramienta personalizada** nombran la herramienta que crea código a partir del archivo, como en las [plantillas de texto](text-templates.md).

Un cambio se escribe enseguida en el archivo de proyecto. Esto no se aplica a los proyectos de C++. Todavía no lo he probado.

## Ver los tipos y miembros de un archivo {#types-in-a-file}

Puede expandir un archivo de C# de un proyecto en el panel **Proyectos**. Debajo están sus tipos y, debajo de un tipo, sus miembros.

- Haga doble clic en un tipo o un miembro para abrir el archivo en esa línea. Un solo clic únicamente lo selecciona.
- Haga doble clic en el propio archivo para abrirlo, como antes.
- Entrar también abre el archivo seleccionado. Todavía no he probado esta tecla.

La lista sigue al editor: cuando cambia el código, se actualiza un momento después de dejar de escribir. No hace falta guardar el archivo.

El código que `#if` deja fuera en la configuración actual del proyecto no está en la lista. Un archivo que solo tiene instrucciones de nivel superior no tiene tipos que mostrar. Los archivos que van juntos, como `Form1.Designer.cs`,
siguen debajo de su archivo principal, encima de los tipos.

Lo probé con clases, registros, enumeraciones e interfaces en una versión de prueba de la 6.0.0 en macOS con Apple silicon, mediante la automatización del IDE. Los desarrolladores de OpenDevelop
lo probaron en Windows. Para un ensamblado compilado, consulte [Buscar un tipo o un miembro](assemblies.md#find-a-type).

## Eliminar archivos {#delete}

Haga clic con el botón derecho en un archivo o una carpeta en el panel **Proyectos** y elija **Eliminar**. La primera vez, OpenDevelop también pregunta
adónde van los archivos eliminados: **Mover a la papelera** o **Eliminar definitivamente**. **Cancelar** no elimina nada, y la pregunta aparece de nuevo la próxima vez. En macOS y Linux, se usa la papelera del sistema.

OpenDevelop recuerda su respuesta. Para cambiarla, use **Utilizar la papelera de reciclaje al eliminar archivos** en **Herramientas > Opciones > General > Cargar/Guardar**.
Si la papelera no acepta un archivo, el archivo se queda donde está.

En la vista de carpeta, **Cambiar nombre** y **Eliminar** funcionan con los archivos. El menú de una carpeta
no los tiene.

La tecla Supr hace lo mismo con lo que haya seleccionado, también con varios archivos a la vez. En un Mac es la tecla con el rótulo "delete". Una carpeta sigue en
el panel cuando se elimina su último archivo.

**Mostrar todos los archivos**, en la barra de herramientas del panel, muestra también los archivos que no pertenecen al proyecto. Para agregar uno, haga clic en él con el botón derecho y elija **Incluir en el proyecto**.
Probé el botón, y el comando de la tecla Supr con el último archivo de una carpeta, en una versión de prueba de la 6.0.0 en macOS mediante la automatización del IDE. No probé
la tecla en sí, varios archivos ni **Incluir en el proyecto**.

Probé **Eliminar** en el menú en macOS con Apple silicon, no en Windows ni en Linux.

## Quitar un archivo que falta {#missing-files}

Un proyecto puede nombrar un archivo que ya no está en el disco. Para sacarlo del proyecto, haga clic en él con el botón derecho en el panel **Proyectos** y elija **Quitar** o
**Quitar del proyecto**. Probé **Quitar** en macOS.

## Referencias y paquetes {#references-and-packages}

**Proyecto > Agregar referencia** agrega otro proyecto o un ensamblado al proyecto seleccionado. **Proyecto > Administrar paquetes**
instala paquetes NuGet; consulte [Compilar](building.md#packages).

## El proyecto de inicio {#the-startup-project}

Ejecutar y depurar inician el **proyecto de inicio**. Para cambiarlo, haga clic con el botón derecho en un proyecto y elija **Establecer como Proyecto de Inicio**. Cuando
una solución tiene más de un programa, haga clic con el botón derecho en la solución y elija **Configurar proyectos de inicio**.

F5 (depurar) y Ctrl+F5 (ejecutar sin el depurador) siempre inician el proyecto de inicio, sea lo que sea lo seleccionado en el panel **Proyectos**.

En Windows, Ctrl+F5 mantiene abierta la ventana de un programa de consola hasta que pulse una tecla. No lo he probado. En macOS y Linux, el programa se ejecuta en el panel **Terminal**, a menos que desactive **Ejecutar los programas de consola en la ventana Terminal, que recibe su entrada** en **Herramientas > Opciones > Depuración**.

F5 depura todos los proyectos establecidos en **Iniciar**, no solo el primero. **Detener** los termina todos, y
**Reiniciar** los compila e inicia todos de nuevo. Consulte [Depurar varios programas](debugging.md#debug-several-programs). En una ejecución solo se depuran una página
web y una aplicación para Android; las demás páginas se abren en su navegador habitual, y otra aplicación para Android se ejecuta
sin el depurador. La salida Depurar nombra la página que no se depura.

Probé F5 y **Detener** con dos proyectos de consola en macOS con Apple silicon, y F5 y Ctrl+F5 con un archivo o la solución seleccionados en Windows, con versiones de prueba de la 6.0.0. No probé **Reiniciar**, páginas web ni
aplicaciones para Android.

Los comandos **Ejecutar Proyecto** y **Ejecutar Proyecto sin Depurador** del mismo menú inician un solo proyecto, sea cual sea el proyecto
de inicio.

## Dockerfile y Containerfile {#dockerfile-and-containerfile}

Un archivo llamado `Dockerfile` o `Containerfile` es uno de los archivos de un proyecto. Otros archivos sin
extensión, como `README` y `Makefile`, no lo son.

Un `Dockerfile` que escribí en la carpeta de un proyecto de consola fuera del IDE apareció por sí solo.

## Proyectos compartidos {#shared-projects}

Un proyecto compartido (`.shproj`) contiene archivos de código fuente que otros proyectos compilan como propios. No tiene salida propia.
OpenDevelop lo carga: aparece en el panel **Proyectos** con sus archivos, y un proyecto que importa su
archivo `.projitems` los compila. Lo probé con un proyecto de consola en macOS; los archivos se escribieron a mano, no se crearon en
el IDE.

## Editar el archivo de proyecto {#edit-the-project-file}

Haga clic con el botón derecho en un proyecto y elija **Editar archivo de proyecto** para modificar su `.csproj` en el editor. **Proyecto > Opciones del proyecto**
presenta la configuración del proyecto en una ventana; consulte [Opciones de un proyecto](building.md#project-options). Elija **Propiedades** para ver las propiedades del elemento seleccionado.

Cuando cambia un archivo que un proyecto importa, como `Directory.Build.props`, `Directory.Build.targets` o `Directory.Packages.props`, a partir de la 6.0.1 el cambio surte efecto sin reiniciar. Esto también vale para un archivo nuevo con estos nombres y para un cambio hecho por Git u otro editor. OpenDevelop revisa estos archivos cuando usted vuelve a su ventana, cuando guarda uno y después de un comando de Git en el IDE. Para los cambios desde fuera, **Detectar cambios externos a archivos** en **Herramientas > Opciones > General > Cargar/Guardar** tiene que estar activado, como lo está de forma predeterminada.

## Encontrar los archivos en el disco {#find-the-files-on-disk}

Haga clic con el botón derecho en un proyecto o un archivo para ver estos comandos:

- **Abrir Carpeta en el Explorador** muestra la carpeta en su administrador de archivos. A partir de la 6.0.1, en macOS se llama **Abrir carpeta en el Finder**, y en Linux **Abrir carpeta en el gestor de archivos**.
- **Abrir Carpeta de Salida** muestra dónde escribe la compilación el programa.
- **Abrir en terminal** inicia un terminal en esa carpeta.

Los dos primeros comandos usan el administrador de archivos de su sistema.
No los he probado en macOS ni en Linux.

## Cambiar el nombre {#rename}

Haga clic con el botón derecho en un archivo, una carpeta, un proyecto o una carpeta de soluciones en el panel **Proyectos** y elija **Cambiar nombre**. F2 hace lo mismo con el
elemento seleccionado, y también puede cambiar el nombre de la solución. Su archivo de configuración recibe entonces también el nuevo nombre.

El nuevo nombre se escribe en la fila del árbol:

- El nombre actual está seleccionado; en un archivo, solo la parte anterior al primer punto.
- Entrar acepta el nuevo nombre, igual que un clic en otro lugar. Escape conserva el anterior.
- Un nombre que no es posible se marca mientras escribe, con el motivo debajo. Entonces Entrar no hace nada. Si sale de la fila, se conserva el nombre anterior, y la barra de estado indica por qué.

Todavía no he probado a escribir ahí.

Un archivo abierto en el editor sigue abierto con su nuevo nombre, con los cambios que no ha guardado. Un nuevo nombre que ya tiene otro archivo no cambia nada.

Solo el archivo recibe el nuevo nombre. Para cambiar el nombre de una clase en todos los archivos que la usan, consulte [el editor](editor.md#rename).

Con versiones de prueba de la 6.0.0, cambié el nombre de una solución, un archivo, un archivo abierto con cambios sin guardar y una carpeta en macOS con Apple silicon, mediante la automatización del IDE. No probé Linux.
