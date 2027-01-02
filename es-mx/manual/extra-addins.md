# Complementos adicionales (versión preliminar)

El repositorio [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publica complementos que no vienen en el paquete de OpenDevelop. Instálelos desde el **Administrador de complementos** cuando los necesite.

> **Menos estables y con menos soporte.** Estos complementos son menos estables que los que vienen con OpenDevelop. También reciben menos soporte. Cuente con partes que faltan, etiquetas sin traducir y funciones que no funcionan en todas las plataformas. Reporte los problemas en las [incidencias de OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Instalarlos {#install-them}

OpenDevelop 6.0 confía de fábrica en `lextudio/opendevelop-addins`. Sus complementos aparecen en **Disponibles**, en **Herramientas > Administrador de complementos**. Proceden de las versiones de GitHub de ese repositorio como archivos `.odaddin`.

1. Abra **Herramientas > Administrador de complementos**.
2. Seleccione un complemento en **Disponibles** y elija **Instalar**. No aparece ningún cuadro de diálogo de confirmación.
3. Reinicie OpenDevelop. El complemento se carga después del reinicio.

El administrador ofrece la versión más reciente del repositorio. Si todavía muestra una anterior, o no muestra un complemento nuevo, elija **Actualizar**: la lista puede proceder de una visita anterior.

La versión actual es `v6.0.2` y funciona con OpenDevelop 6.0.0 y posteriores. Añade nueve complementos: Python, PowerShell, el depurador de Firefox, el diseñador de .NET MAUI, Aspire, Azure Functions, AWS Lambda, Google Cloud y Copilot CLI for Chat. Los demás complementos son los mismos que en `v6.0.1`. Las notas de la versión de [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) y [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) enumeran los cambios y los problemas conocidos.

Un complemento que no es compatible con su sistema no se instala. En macOS, **C++ Binding** muestra "Cpp Binding cannot be installed here: it supports only windows, and this is macos." **File Type Registerer** tampoco se instala en macOS.

Los 29 complementos de `v6.0.2` suman juntos una descarga de unos 330 MB. El diseñador de Uno y WinUI ocupa 117 MB de ella, el diseñador de .NET MAUI 87 MB y Stride Game Studio 70 MB.

## Los complementos {#the-addins}

Instalé 14 complementos de `v6.0.1` en OpenDevelop 6.0.1 en macOS (Apple silicon): todos excepto Generador de perfiles, Cobertura de código, Container Manager, File Type Registerer, Stride Game Studio y C++ Binding. Todos se cargaron. Donde la última columna menciona `v6.0.1`, lo vi en ella. El resto proviene de compilaciones de prueba y versiones candidatas anteriores, en macOS si no se menciona otro sistema. En Windows, los desarrolladores instalaron tres complementos de la versión `v6.0.0-rc12` con el Administrador de complementos, en una versión de prueba tardía de 6.0.0: C++ Binding, Reporting y Workflow Designer. Los tres se cargaron. Compilaciones algo más antiguas de los demás también se cargaron allí. En Ubuntu, los desarrolladores instalaron Workflow Designer y Code Coverage con el Administrador de complementos: usaron Workflow Designer, con sus cuadros de diálogo sobre una ventana flotante, y Code Coverage solo se cargó.

| Complemento | Qué hace | Dónde se encuentra | Qué se observó |
|---|---|---|---|
| [Python](python.md) | Finalización de código, ejecución, depuración y pruebas para Python | Abrir un archivo `.py` | Los colores y el mensaje sobre ty |
| [PowerShell](powershell.md) | Finalización de código, ejecución y depuración de scripts | Abrir un archivo `.ps1` | La finalización de código funciona |
| [Depurador de Firefox](web-projects.md#debug-in-firefox) | Depura páginas en Firefox | Una configuración de `launch.json` de tipo `firefox` | Se ofrece para una carpeta |
| [Diseñador de .NET MAUI](maui-designer.md) | Diseña páginas MAUI | Abrir un archivo `.xaml` de MAUI | Funciona, con carencias |
| [Copilot CLI for Chat](chat.md#github-copilot) | Añade GitHub Copilot a Chat | **Ver > Chat** | Aparece como agente |
| HTTP Client | Envía solicitudes desde archivos `.http` | **Herramientas > HTTP Client** | Funciona |
| Editor de Recursos | Edita archivos `.resx` | Abra un archivo `.resx` | Funciona |
| Kit de herramientas de expresiones regulares | Prueba expresiones regulares | **Herramientas > Kit de herramientas de expresiones regulares** | Funciona |
| [Hex Editor](#hex-editor) | Muestra los archivos binarios en hexadecimal | **Abrir con...** en un archivo en **Proyectos** | Funciona |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Diseña actividades de Windows Workflow Foundation (CoreWF) | Abra un archivo `.xaml` de flujo de trabajo | Funciona |
| MewUI Designer | Diseña ventanas de Aprillz.MewUI | Abra un archivo `.mxaml` | Funciona |
| [GTK Designer](#gtk-designer) | Diseña ventanas para GTK 4 | Abra un archivo `.ui` para GTK 4 | Funciona en Windows; `v6.0.1` también en macOS |
| [Uno and WinUI Designer](#uno-and-winui-designer) | Diseña XAML para Uno Platform y WinUI | Abra un archivo `.xaml` de un proyecto de ese tipo | Nuevo en `v6.0.1` |
| Diagrama de clases | Dibuja los tipos de un proyecto | **Diagrama de clases** en el menú contextual del proyecto | Funciona, con carencias |
| Generador de perfiles | Registra perfiles de CPU y de asignaciones | **Analizar > Generador de perfiles** | Funciona, con carencias |
| Cobertura de código | Muestra qué código ejecutaron las pruebas | **Analizar > Prueba > Ejecutar todas las pruebas con cobertura de código** | Funciona, con carencias |
| Container Manager | Enumera contenedores e imágenes | **Ver > Contenedores** | Parcialmente |
| [Google Cloud](google-cloud.md) | Muestra `gcloud`, los servicios y registros de Cloud Run, e implementa en Cloud Run | **Herramientas > Google Cloud...** | Se abre |
| [AWS Lambda](aws-lambda.md) | Muestra `aws`, las funciones Lambda y sus registros, e implementa en Lambda | **Herramientas > AWS Lambda...** | Se abre |
| [Azure Functions](azure-functions.md) | Crea y ejecuta proyectos de Azure Functions localmente | **Herramientas > Azure Functions...** | Se abre |
| [Aspire](aspire.md) | Crea aplicaciones Aspire, ejecuta el AppHost y asocia el depurador | **Herramientas > Aspire...** | Funciona, con carencias |
| Explorador de bases de datos | Examina las conexiones de bases de datos | **Ver > Explorador de bases de datos** | El panel se abre |
| Code Quality | Muestra matrices de dependencias de los ensamblados | **Analizar > Analizar la calidad del código** | Se abre |
| Icon Editor | Edita archivos `.ico` | Abra un archivo `.ico` | Funciona en Windows; `v6.0.1` también muestra un icono en macOS |
| AddIn Scout | Examina el árbol de complementos cargado | **Herramientas > AddIn Scout** | Funciona en `v6.0.1` |
| File Type Registerer | Registra los tipos de archivo de OpenDevelop | **Herramientas > Opciones > General > Asociaciones de formatos de archivo** | Solo Windows |
| [Reporting](#report-designer) | Diseña informes | Abra un archivo `.srd` | Funciona en Windows, con carencias; `v6.0.1` abre uno en macOS |
| [Stride Game Studio](#stride-game-studio) | Hospeda los editores de recursos y escenas de Stride | Abra el archivo `.sdpkg` de un juego de Stride | Funciona, con carencias |
| [C++ Binding](cpp-projects.md) | Abre y compila proyectos de C++ | Abra un archivo `.vcxproj` | Funciona en Windows, con carencias. Solo Windows |

En el caso de los nueve complementos nuevos de `v6.0.2`, los desarrolladores instalaron los nueve con el Administrador de complementos en OpenDevelop 6.0.2 en Ubuntu (ARM64). Todos aparecieron en la lista y se cargaron. La última columna indica lo que se vio allí. Las páginas de los complementos dicen más.

## Notas por complemento {#notes-per-addin}

### HTTP Client {#http-client}

Los archivos `.http` tienen coloreado de sintaxis. Ponga el cursor en una solicitud y elija **Herramientas > HTTP Client > Send HTTP Request**, o el mismo comando del menú contextual. La respuesta se abre en un documento nuevo con la línea de estado, los encabezados y el cuerpo.

Todos los comandos de este complemento están en **Herramientas > HTTP Client**.

Funciona bien con un proyecto de ASP.NET Core. La plantilla `webapi` crea `Api.http` con una solicitud `GET {{Api_HostAddress}}/weatherforecast/`:

1. Ejecute el proyecto con **Ejecutar proyecto sin depurador**. La ventana Salida muestra la dirección, como `Now listening on: http://localhost:5104`. `@Api_HostAddress`, al principio de `Api.http`, tiene la misma dirección.
2. Ponga el cursor en la línea `GET` y envíela. La respuesta muestra `HTTP/1.1 200 OK` y la previsión en JSON.

El documento de respuesta se abre sin cambios, así que **Guardar todo** y las compilaciones no le piden que lo guarde.

Una solicitud que falla muestra una ventana de error con el motivo, como "Request failed: Connection refused (127.0.0.1:18766)". Elija **Continuar** para cerrarla.

### Editor de Recursos {#resource-editor}

Muestra el **Nombre**, el **Tipo**, el **Contenido** y el **Comentario** de cada recurso, con un cuadro **Filtro**.

### Hex Editor {#hex-editor}

Un archivo binario se abre en el editor de texto. Para verlo en hexadecimal, haga clic derecho en él en el panel **Proyectos**, elija **Abrir con...** y después **Hex editor**.

El editor hexadecimal muestra el desplazamiento, los bytes y el texto, 16 bytes por fila, con las etiquetas de columna de `0` a `F`. Cuando el editor es estrecho, una barra de desplazamiento horizontal mueve los bytes y el texto, y la columna de desplazamiento se queda en su sitio.

La columna de texto muestra un carácter por cada byte: los caracteres ASCII imprimibles tal cual, y un punto para cualquier otro byte.

Arrastre sobre los bytes de cualquiera de las columnas para seleccionarlos. La selección se resalta en esa columna y se enmarca en la otra. Al hacer clic en un byte, el cursor se pone en él, y un recuadro punteado marca el mismo byte en la otra columna. Ambas cosas funcionan con la vista desplazada. No se probó a copiar bytes.

### Workflow Designer y MewUI Designer {#workflow-designer-and-mewui-designer}

Los dos se abren con una vista de **Diseño** y una vista de código fuente una junto a otra, y un cuadro de herramientas.

- **Workflow Designer:** cree un flujo de trabajo a partir de una de sus plantillas, o abra un archivo `.xaml` que tenga uno. En un proyecto de consola, el cuadro de herramientas de `v6.0.1` enumera 43 actividades, y la línea de estado indica el número de actividades del flujo de trabajo.
- **MewUI Designer:** la vista previa dibuja la ventana.

Con `v6.0.1` en macOS, agregué un flujo de trabajo de la plantilla a un proyecto de consola, agregué una actividad **WriteLine** y lo ejecuté hasta el final. También abrí un archivo `.mxaml`.

**Encontrar un fallo en un flujo de trabajo.** Seleccione una actividad y elija el botón **Punto de interrupción** sobre el diseño (Ctrl+E, B), después **Ejecutar**. Los botones de al lado siguen:

| Botón | Qué hace | Teclas |
|---|---|---|
| **Continuar** | Sigue hasta el siguiente punto de interrupción | Ctrl+E, D |
| **Step** | Va a la siguiente actividad, también a una interna | Ctrl+E, S |
| **Paso a paso por procedimientos** | Va a la siguiente actividad del mismo nivel y ejecuta las internas sin detenerse | |
| **Paso a paso para salir** | Ejecuta hasta salir de la actividad que contiene a esta | |

Un punto de interrupción detiene antes de que se ejecute su actividad, y permanece con la actividad cuando cambia el flujo de trabajo. También se muestran los pasos de un diagrama de flujo que no están conectados. Los desarrolladores probaron un punto de interrupción y **Paso a paso por procedimientos** con la versión `v6.0.0-rc12` en Windows. Los demás botones y el resto de este párrafo siguen las notas de la versión y el código fuente.

El diseño muestra la actividad en la que se detiene una ejecución.

El motor que ejecuta el flujo de trabajo procede de [Rehosted Workflow Designer](/es-mx/openavalon/showcase#rehosted-workflow-designer), de Andrei Oros.

### GTK Designer {#gtk-designer}

Agrega una pestaña **Diseño** a los archivos `.ui` creados para GTK 4. Los archivos para GTK 3 se abren solo en el editor de texto. Debe tener GTK 4 instalado en su computadora.

Un objeto al que cambie el nombre en el diseñador recibe el nuevo nombre también en el código, y **Deshacer** revierte ambos. Los desarrolladores abrieron una ventana con el diseñador en Windows. Yo no lo he probado.

Mientras arrastra un control dentro de una caja, una línea muestra a dónde irá. Esto necesita OpenDevelop 6.0.1.

### Diseñador para Uno y WinUI {#uno-and-winui-designer}

Es el diseñador de XAML para proyectos de Uno Platform en Windows, macOS y Linux, y para proyectos de WinUI en Windows, con Hot Reload. Compile el proyecto antes de abrir su XAML. La vista previa de un proyecto de WinUI siempre es clara. En **Herramientas > Opciones**, conserve el host Surface, que es el predeterminado: el host Microsoft WinUI no forma parte del complemento. Instalé este complemento, pero no abrí ningún proyecto con él.

### Diseñador de informes {#report-designer}

El complemento **Reporting** diseña informes, que son archivos `.srd`. Elija **Archivo > Nuevo > Archivo** y busque `report` para crear uno vacío. Un informe tiene tres pestañas: el diseño, su XML en **XmlView** y una vista previa en **WpfPreview**.

Se trabaja con el mouse:

- **Agregar un elemento:** arrástrelo desde el panel **Cuadro de herramientas** hasta una sección, o selecciónelo allí y dibújelo. Hay `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` e `Image`.
- **Cambiarlo:** muévalo, también a otra sección, o arrastre sus controladores. Dibuje un marco alrededor de varios elementos para seleccionarlos. El panel **Propiedades** muestra lo que tienen en común.
- **Más comandos:** haga clic con el botón derecho en un elemento para ver **Cortar**, **Copiar**, **Pegar**, **Eliminar** y **Ver código**. En un lugar vacío de una sección solo está **Pegar**. Las propias secciones no se pueden eliminar.

Un informe de SharpDevelop 4 conserva al guardarlo lo que este diseñador no conoce.

**Grupos y ordenamiento** se editan en **Propiedades** o en un cuadro de diálogo. La vista previa muestra filas de ejemplo, no datos de su base de datos, y exporta a PDF.

Lo que no funciona como podría esperar:

- `sum()` en el pie de página suma todas las filas del informe, no las de la página, como en SharpDevelop 4.
- Es posible que no se pueda eliminar un elemento con un texto de más de 200 caracteres.
- **Archivo > Abrir** con sus teclas, Ctrl+O, no hace nada mientras el diseño tiene el foco. Haga clic antes en otro panel.

Con `v6.0.1` en macOS, abrí en el diseñador un informe creado a partir de la plantilla. No lo edité.

Los desarrolladores probaron el resto en Windows con sus propias compilaciones de OpenDevelop y del complemento. Con la versión `v6.0.0-rc12`, movieron un elemento, guardaron el informe y abrieron el menú contextual. Los dos últimos puntos de la lista se observaron con esa versión.

### Stride Game Studio {#stride-game-studio}

Los desarrolladores de OpenDevelop abrieron escenas con la versión `v6.0.0-rc9` en macOS. Solo se puede tener abierto un juego de Stride a la vez.

Un juego creado con una versión anterior de Stride necesita una actualización, por ejemplo de 4.3 a 4.4. OpenDevelop pregunta antes y enumera lo que cambia:

- **Omitir** no cambia nada. El juego no se abre.
- **Upgrade** cambia el proyecto y abre el juego. El archivo de proyecto original se conserva en una carpeta `.stride-backup-` con la hora, junto al juego.

Una actualización puede romper recursos, así que haga antes un commit o una copia del juego. Reinicie OpenDevelop después de **Omitir**: en la versión `v6.0.0-rc9`, hasta entonces no se abre ningún juego de Stride, aunque el mensaje diga que puede cerrar el archivo y volver a abrirlo.

Probé las dos respuestas con un juego pequeño sin recursos, en una versión de prueba de OpenDevelop 6.0.0 en macOS con Apple silicon.

### Diagrama de clases {#class-diagram}

Elija **Diagrama de clases** en el menú contextual de un proyecto en el panel **Proyectos**. Crea `<project>.cd` y dibuja los tipos del proyecto. La línea de estado cuenta los tipos y sus relaciones.

No se muestran las propiedades que un `record` declara en su constructor principal. Solo aparecen las propiedades del cuerpo del registro.

### Generador de perfiles {#profiler}

**Analizar > Generador de perfiles > Perfilar el proyecto actual (CPU)** inicia el proyecto de inicio y muestra una pequeña ventana, "Collecting samples...". Use el programa y después elija **Detener y mostrar informe**. El informe se abre como `cpu.nettrace`, con una escala de tiempo y un **Árbol de llamadas**. Sus archivos se guardan en la carpeta `.od/profiling` de la solución.

En un proyecto de ASP.NET Core, la mayor parte del árbol de llamadas era el proceso `dotnet run` (`Microsoft.DotNet.Cli...`), no la aplicación web. El generador de perfiles no se probó con un proyecto de consola o de escritorio.

### Cobertura de código {#code-coverage}

**Analizar > Prueba > Ejecutar todas las pruebas con cobertura de código** compila las pruebas, las ejecuta con AltCover y abre el panel **Cobertura de código**.

Con un proyecto de xUnit creado a partir de la plantilla `xunit`, el panel mostró los ensamblados del marco de pruebas (`xunit.core`, `Microsoft.TestPlatform...`) e indicó que no se había visitado nada de su código. La plantilla no tiene ningún proyecto a prueba. No se probó la cobertura de un proyecto a prueba independiente.

### Container Manager {#container-manager}

El panel **Contenedores** encontró la herramienta de línea de comandos `container` de Apple y mostró su versión y un recuento, como "1 containers (1 running), 8 images". La propia lista permaneció vacía. **Herramientas > Container Manager...** no se probó.

El complemento también colorea los Dockerfile. Consulte [Resaltado y finalización de código en Dockerfile](dockerfile.md).

**Depurar un proyecto .NET en un contenedor.** No lo he probado. El proyecto debe tener como destino .NET 10 o posterior.

- **Add Container Launch Profile**, en el menú contextual de un proyecto, escribe un perfil de inicio con `"commandName": "Docker"`. Con ese perfil, F5 depura el proyecto en un nuevo contenedor de Linux, y Ctrl+F5 lo ejecuta allí. El contenedor se elimina cuando termina el programa.
- **Attach Debugger**, en la lista de contenedores, conecta el depurador a un programa .NET de un contenedor en ejecución.
- La [Recarga activa](debugging.md#change-code-while-it-runs) de C# funciona en un contenedor. Con F5 no necesita nada más. Con **Attach Debugger**, el contenedor debe haberse iniciado con `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`, y debe ejecutar la misma compilación que está en la carpeta de salida del proyecto. Si no, la salida de **Depurar** tiene una línea que empieza por "No Hot Reload:" e indica el motivo, y puede depurar sin ella.
- Justo después de abrir un proyecto, sus referencias todavía se están cargando. OpenDevelop puede pedirle entonces que aplique el cambio de nuevo dentro de un momento.

La Recarga activa se probó con una aplicación de consola de .NET 10 en `container` de Apple en macOS con Apple silicon. No se probaron proyectos web, Docker, Podman, Windows ni Linux.

### Explorador de bases de datos {#database-explorer-and-chat}

El panel muestra **Agregar conexión...** y un nodo **Bases de datos**. Los desarrolladores hicieron una conexión a SQLite en Linux y macOS. Yo no he probado ninguna.

[Chat](chat.md) forma parte de OpenDevelop y no es un complemento que se instale.

### Code Quality {#code-quality}

Abre el **Code Quality Analyzer** con una pestaña **Matriz de dependencias**, los botones **Agregar ensamblado** y **Agregar ensamblado del proyecto actual**, y "Please select an assembly". No se probó a cargar un ensamblado.

### Kit de herramientas de expresiones regulares {#regular-expressions-toolkit}

Se abre como una pestaña de documento. Escriba un patrón en **Regex** y algo de texto en el cuadro de abajo, y elija **Buscar**. Las coincidencias aparecen con su **Valor**, **Índice**, **Fin**, **Longitud** y **Grupos**. Solo se probó **Buscar**.

### AddIn Scout {#addin-scout}

La pestaña se abre con la lista de complementos y sus rutas a la izquierda y los detalles a la derecha.

### Icon Editor {#addins-that-did-not-work}

Muestra las imágenes de un icono en todos los tamaños y profundidades de color. Los desarrolladores lo probaron en Windows, y yo abrí un icono con `v6.0.1` en macOS.

### Reglas de StyleCop {#stylecop}

El complemento Source Analysis, que comprobaba el código con StyleCop, ya no se publica. Si lo tiene, quítelo en el **Administrador de complementos**. No es necesario: [agregue el paquete NuGet](packages.md#add-a-package) `StyleCop.Analyzers` a su proyecto de C#. Al compilar, el compilador reporta las reglas como advertencias con números como SA1300. Probé la versión 1.2.0-beta.556 del paquete con un pequeño proyecto de consola en macOS y `dotnet build`, no en el IDE.

## Quitar un complemento {#remove-an-addin}

Selecciónelo en **Instalados** y elija **Desinstalar** o **Deshabilitar**, y después reinicie. Consulte [Complementos](addins.md).
