# Manual del usuario de OpenDevelop

Este manual es para quienes usan OpenDevelop para escribir programas. Describe la versión 6.0.2 en Windows, macOS y Ubuntu, los [sistemas compatibles](installation.md#supported-systems). En otras distribuciones de Linux, el soporte es el mejor posible, sin garantía.

## Empiece aquí {#start-here}

1. [Instalar OpenDevelop](installation.md): descárguelo, inícielo y elija un SDK de .NET.
2. [Su primer proyecto](first-project.md): cree, compile y ejecute una aplicación de consola.
3. [Proyectos y soluciones](projects.md): abra una solución, agregue archivos y referencias, y elija el proyecto de inicio.

Las páginas siguientes están agrupadas según lo que necesite: los tutoriales enseñan con la práctica, las guías prácticas ayudan con una tarea y las páginas de referencia reúnen datos para consultar.

## Tutoriales {#tutorials}

- [Su primer proyecto](first-project.md): cree, compile y ejecute una aplicación de consola.
- [Varios proyectos en una solución](several-projects.md): agregue una biblioteca de clases, haga referencia a ella y ejecute el programa.
- [Guías paso a paso](walkthroughs.md): guías breves para C#, programas de escritorio, web y móviles, depuración, Git, Chat y complementos.

## Guías prácticas {#everyday-work}

### Preparar el IDE {#setting-up-the-ide}

- [Instalar OpenDevelop](installation.md): descárguelo, inícielo y elija un SDK de .NET.
- [OpenDevelop en el navegador](web.md): use el IDE en Chrome o Edge sin instalarlo (vista previa) y sepa dónde están sus archivos.
- [Poner la versión web en su propio servidor](web-server.md): ofrézcala desde una dirección propia.
- [Fuentes, colores y temas](appearance.md): el tema del IDE, la fuente del editor y los colores del código.
- [Ventanas, paneles y diseños](windows.md): muestre y oculte paneles, guarde y aplique diseños, y sepa dónde se almacenan.
- [Complementos](addins.md): instale, actualice y quite complementos con el Administrador de complementos.
- [Complementos adicionales (vista previa)](extra-addins.md): los complementos del repositorio opendevelop-addins.
- [IntelliSense de HTML](html-intellisense.md): instale el servidor de lenguaje para archivos HTML.
- [Resaltado y finalización de código en Dockerfile](dockerfile.md): dé color a los Dockerfile e instale su servidor de lenguaje.

### Escribir código {#write-code}

- [Proyectos y soluciones](projects.md): abra una solución, agregue archivos y referencias, y elija el proyecto de inicio.
- [Editar código](editor.md): finalización de código, navegación, búsqueda, refactorización y formato.
- [Marcadores](bookmarks.md): marque líneas y salte de una a otra.
- [Chat y finalización de código con IA](chat.md): trabaje con un agente de programación que instala usted mismo.
- [Traducir archivos .resx](translator.md): edite traducciones y compruébelas.
- [Traducir muchos archivos juntos](translation-projects.md): una sola lista, con los mismos términos, para todos los archivos de una aplicación.
- [Buscar](search.md): busque texto en archivos y lea el panel Resultados de la búsqueda.
- [Paquetes NuGet](packages.md): agregue, quite y restaure los paquetes de un proyecto.
- [Plantillas de texto (T4)](text-templates.md): ejecute plantillas `.tt` que escriben código o texto.
- [Diseñadores visuales](designers.md): la vista de diseño de los archivos XAML y los formularios.
- [Proyectos de F#](fsharp.md): qué funciona en F#, el orden de los archivos, los scripts, las pruebas y la depuración.
- [Visual Basic y F# con WPF y Windows Forms](vb-fsharp-desktop.md): plantillas, el diseñador y una limitación de la compilación.
- [Proyectos de C++](cpp-projects.md): qué instalar en Windows y qué significan los mensajes de error.
- [Python](python.md): finalización de código, ejecución, depuración y pruebas para Python (complemento en versión preliminar).
- [PowerShell](powershell.md): escribir, ejecutar y depurar scripts y pruebas de Pester (complemento en versión preliminar).
- [Diseñador de .NET MAUI](maui-designer.md): diseñar páginas MAUI en macOS, Windows y Linux (complemento en versión preliminar).

### Compilar, ejecutar y probar {#build-run-and-test}

- [Compilar](building.md): comandos de compilación, configuraciones, errores y paquetes.
- [Errores y tareas](problems.md): los paneles Lista de errores y Lista de tareas.
- [Depuración](debugging.md): puntos de interrupción, ejecución paso a paso, variables y perfiles de inicio.
- [Pruebas unitarias](unit-testing.md): busque, ejecute y depure pruebas con el panel Pruebas unitarias.
- [Proyectos web](web-projects.md): cree y ejecute proyectos de ASP.NET Core: Web API, Razor Pages, MVC, Blazor y gRPC.
- [SDK de Android y emuladores](android.md): el Administrador del SDK de Android y el Administrador de dispositivos.
- [Aplicaciones para Android](android-apps.md): compile una aplicación para Android y ejecútela en el emulador, desde la línea de comandos y con Depurar.
- [Aplicaciones para iOS](ios-apps.md): compile una aplicación para iOS y ejecútela en el simulador, desde la línea de comandos y con Depurar.
- [Publicar un programa](publishing.md): cree una imagen de disco, un paquete, una aplicación Android o una carpeta para un servidor web.
- [Leer un ensamblado sin su código fuente](assemblies.md): abra un .dll o .exe como un proyecto de solo lectura con archivos de C#.
- [Usar OpenDevelop en lugar de ILSpy](ilspy.md): búsqueda, Analizar, metadatos, IL, comparación y archivos PDB.

### Otras herramientas {#other-tools}

- [Git](git.md): vea los archivos y las líneas que cambiaron, haga commits, compare y lea el historial.
- [GitHub](github.md): inicie sesión, y clone y abra un repositorio.
- [El terminal](terminal.md): una línea de comandos dentro del IDE.
- [C# y F# Interactive](interactive.md): ejecute código a medida que lo escribe, sin un proyecto.
- [Google Cloud](google-cloud.md): vea los servicios y registros de Cloud Run, e implemente en Cloud Run con `gcloud` (complemento en vista previa).
- [AWS Lambda](aws-lambda.md): vea las funciones y los registros de Lambda, e implemente en Lambda con `dotnet lambda` (complemento en vista previa).
- [Azure Functions](azure-functions.md): cree proyectos de Azure Functions y ejecútelos localmente con Core Tools (complemento en vista previa).

### Resolver problemas {#fix-problems}

- [Solución de problemas](troubleshooting.md): qué hacer cuando no funcionan una compilación, el diseñador, las pruebas o el editor.

## Referencia {#reference}

- [Tipos de proyecto y lenguajes](templates.md): la ventana Nuevo proyecto y qué plantilla sirve para cada trabajo.
- [Métodos abreviados de teclado](shortcuts.md): los métodos abreviados de los menús en un solo lugar.
- [La ventana Opciones](options.md): para qué sirve cada página de Herramientas > Opciones, con vínculos a las páginas que las explican.
- [La página de inicio y el menú Ayuda](start-page.md): vuelva a abrir soluciones recientes, los vínculos web y la ventana Acerca de.

## Explicación {#explanation}

- [El runtime de .NET y el SDK de .NET](dotnet-sdks.md): qué .NET ejecuta el IDE y cuál compila sus proyectos.
- [Por qué OpenDevelop pregunta si confía en una carpeta](workspace-trust.md): qué impide el modo restringido y por qué.
- [Cómo obtiene el código sus colores](coloring.md): la gramática, el servicio de lenguaje y la configuración de cada uno.

## Escribir una página {#write-a-page}

Si falta una página o contiene un error, consulte [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Obtener ayuda {#getting-help}

Las preguntas, las ideas y los reportes de errores son bienvenidos como [issues de GitHub](https://github.com/lextudio/OpenDevelop/issues). Indique qué versión usa, según **Ayuda > Acerca de**, y qué sistema operativo.

## Convenciones {#conventions}

**Compilar > Compilar solución** significa: abra el menú **Compilar** y elija **Compilar solución**. **Herramientas > Opciones** abre la ventana de opciones; los nombres que siguen son la categoría y la página en esa ventana.

Los métodos abreviados están escritos para Windows y Linux. En macOS, Comando funciona en lugar de Ctrl, así que Ctrl+S es también Comando+S. macOS se reserva algunos métodos abreviados, por lo que unos pocos comandos tienen ahí otra tecla: **Ejecutar sin depurador** es Alt+F5. Puede cambiar cualquiera en **Herramientas > Opciones > General > Teclado**.

A partir de la 6.0.1, las teclas son las de Visual Studio, a menos que elija otro [esquema de teclado](shortcuts.md).
