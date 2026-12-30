# Manual del usuario de OpenDevelop

Este manual es para quienes usan OpenDevelop para escribir programas. Describe la versión 6.0.0 en Windows, macOS y Ubuntu, los [sistemas compatibles](installation.md#supported-systems). En otras distribuciones de Linux, el soporte es el mejor posible, sin garantía.

## Empiece aquí {#start-here}

1. [Instalar OpenDevelop](installation.md): descárguelo, inícielo y elija un SDK de .NET.
2. [Su primer proyecto](first-project.md): cree, compile y ejecute una aplicación de consola.
3. [Proyectos y soluciones](projects.md): abra una solución, agregue archivos y referencias, y elija el proyecto de inicio.

Las páginas siguientes están agrupadas según lo que necesite: los tutoriales enseñan con la práctica, las guías prácticas ayudan con una tarea y las páginas de referencia reúnen datos para consultar.

## Tutoriales {#tutorials}

- [Su primer proyecto](first-project.md): cree, compile y ejecute una aplicación de consola.
- [Varios proyectos en una solución](../../manual/several-projects.md): agregue una biblioteca de clases, haga referencia a ella y ejecute el programa.
- [Guías paso a paso](walkthroughs.md): guías breves para C#, programas de escritorio, web y móviles, depuración, Git, Chat y complementos.

## Guías prácticas {#everyday-work}

### Preparar el IDE {#setting-up-the-ide}

- [Instalar OpenDevelop](installation.md): descárguelo, inícielo y elija un SDK de .NET.
- [OpenDevelop en el navegador](../../manual/web.md): use el IDE en Chrome o Edge sin instalarlo (vista previa) y sepa dónde están sus archivos.
- [Poner la versión web en su propio servidor](../../manual/web-server.md): ofrézcala desde una dirección propia.
- [Fuentes, colores y temas](../../manual/appearance.md): el tema del IDE, la fuente del editor y los colores del código.
- [Ventanas, paneles y diseños](../../manual/windows.md): muestre y oculte paneles, guarde y aplique diseños, y sepa dónde se almacenan.
- [Complementos](../../manual/addins.md): instale, actualice y quite complementos con el Administrador de Complementos.
- [Complementos adicionales (vista previa)](../../manual/extra-addins.md): los complementos del repositorio opendevelop-addins.
- [IntelliSense de HTML](../../manual/html-intellisense.md): instale el servidor de lenguaje para archivos HTML.
- [Resaltado y finalización de código en Dockerfile](../../manual/dockerfile.md): dé color a los Dockerfile e instale su servidor de lenguaje.

### Escribir código {#write-code}

- [Proyectos y soluciones](projects.md): abra una solución, agregue archivos y referencias, y elija el proyecto de inicio.
- [Editar código](../../manual/editor.md): finalización de código, navegación, búsqueda, refactorización y formato.
- [Marcadores](../../manual/bookmarks.md): marque líneas y salte de una a otra.
- [Chat y finalización de código con IA](../../manual/chat.md): trabaje con un agente de programación que instala usted mismo.
- [Traducir archivos .resx](../../manual/translator.md): edite traducciones y compruébelas.
- [Traducir muchos archivos juntos](../../manual/translation-projects.md): una sola lista, con los mismos términos, para todos los archivos de una aplicación.
- [Buscar](../../manual/search.md): busque texto en archivos y lea el panel Resultados de la búsqueda.
- [Paquetes NuGet](../../manual/packages.md): agregue, quite y restaure los paquetes de un proyecto.
- [Plantillas de texto (T4)](../../manual/text-templates.md): ejecute plantillas `.tt` que escriben código o texto.
- [Diseñadores visuales](../../manual/designers.md): la vista de diseño de los archivos XAML y los formularios.
- [Proyectos de F#](../../manual/fsharp.md): qué funciona en F#, el orden de los archivos, los scripts, las pruebas y la depuración.
- [Visual Basic y F# con WPF y Windows Forms](../../manual/vb-fsharp-desktop.md): plantillas, el diseñador y una limitación de la compilación.
- [Proyectos de C++](../../manual/cpp-projects.md): qué instalar en Windows y qué significan los mensajes de error.

### Compilar, ejecutar y probar {#build-run-and-test}

- [Compilar](../../manual/building.md): comandos de compilación, configuraciones, errores y paquetes.
- [Errores y tareas](../../manual/problems.md): los paneles Lista de errores y Lista de tareas.
- [Depuración](debugging.md): puntos de interrupción, ejecución paso a paso, variables y perfiles de inicio.
- [Pruebas unitarias](../../manual/unit-testing.md): busque, ejecute y depure pruebas con el panel Pruebas unitarias.
- [Proyectos web](../../manual/web-projects.md): cree y ejecute proyectos de ASP.NET Core: Web API, Razor Pages, MVC, Blazor y gRPC.
- [SDK de Android y emuladores](../../manual/android.md): el Administrador del SDK de Android y el Administrador de dispositivos.
- [Aplicaciones para Android](../../manual/android-apps.md): compile una aplicación para Android y ejecútela en el emulador, desde la línea de comandos y con Depurar.
- [Aplicaciones para iOS](../../manual/ios-apps.md): compile una aplicación para iOS y ejecútela en el simulador, desde la línea de comandos y con Depurar.
- [Publicar un programa](../../manual/publishing.md): cree una imagen de disco, un paquete, una aplicación Android o una carpeta para un servidor web.
- [Leer un ensamblado sin su código fuente](../../manual/assemblies.md): abra un .dll o .exe como un proyecto de solo lectura con archivos de C#.
- [Usar OpenDevelop en lugar de ILSpy](../../manual/ilspy.md): búsqueda, Analizar, metadatos, IL, comparación y archivos PDB.

### Otras herramientas {#other-tools}

- [Git](../../manual/git.md): vea los archivos y las líneas que cambiaron, haga commits, compare y lea el historial.
- [GitHub](../../manual/github.md): inicie sesión, y clone y abra un repositorio.
- [El terminal](../../manual/terminal.md): una línea de comandos dentro del IDE.
- [C# y F# Interactive](../../manual/interactive.md): ejecute código a medida que lo escribe, sin un proyecto.
- [Google Cloud](../../manual/google-cloud.md): vea los servicios y registros de Cloud Run, e implemente en Cloud Run con `gcloud` (complemento en vista previa).
- [AWS Lambda](../../manual/aws-lambda.md): vea las funciones y los registros de Lambda, e implemente en Lambda con `dotnet lambda` (complemento en vista previa).
- [Azure Functions](../../manual/azure-functions.md): cree proyectos de Azure Functions y ejecútelos localmente con Core Tools (complemento en vista previa).

### Resolver problemas {#fix-problems}

- [Solución de problemas](troubleshooting.md): qué hacer cuando no funcionan una compilación, el diseñador, las pruebas o el editor.

## Referencia {#reference}

- [Tipos de proyecto y lenguajes](../../manual/templates.md): la ventana Nuevo proyecto y qué plantilla sirve para cada trabajo.
- [Métodos abreviados de teclado](../../manual/shortcuts.md): los métodos abreviados de los menús en un solo lugar.
- [La ventana Opciones](../../manual/options.md): para qué sirve cada página de Herramientas > Opciones, con vínculos a las páginas que las explican.
- [La página de inicio y el menú Ayuda](start-page.md): vuelva a abrir soluciones recientes, los vínculos web y la ventana Acerca de.

## Explicación {#explanation}

- [El runtime de .NET y el SDK de .NET](../../manual/dotnet-sdks.md): qué .NET ejecuta el IDE y cuál compila sus proyectos.
- [Por qué OpenDevelop pregunta si confía en una carpeta](../../manual/workspace-trust.md): qué impide el modo restringido y por qué.
- [Cómo obtiene el código sus colores](../../manual/coloring.md): la gramática, el servicio de lenguaje y la configuración de cada uno.

## Escribir una página {#write-a-page}

Si falta una página o contiene un error, consulte [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Obtener ayuda {#getting-help}

Las preguntas, las ideas y los reportes de errores son bienvenidos como [issues de GitHub](https://github.com/lextudio/OpenDevelop/issues). Indique qué versión usa, según **Ayuda > Acerca de**, y qué sistema operativo.

## Convenciones {#conventions}

**Compilar > Compilar Solución** significa: abra el menú **Compilar** y elija **Compilar Solución**. **Herramientas > Opciones** abre la ventana de opciones; los nombres que siguen son la categoría y la página en esa ventana.

Los métodos abreviados están escritos para Windows y Linux. En macOS, Comando funciona en lugar de Ctrl, así que Ctrl+S es también Comando+S. macOS se reserva algunos métodos abreviados. Puede cambiar cualquiera en **Herramientas > Opciones > General > Teclado**.
