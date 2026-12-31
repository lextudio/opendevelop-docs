# Complementos adicionales (versión preliminar)

El repositorio [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) publica complementos que no vienen en el paquete de OpenDevelop. Instálelos desde el **Administrador de complementos** cuando los necesite.

> **Menos estables y con menos soporte.** Estos complementos son menos estables que los que vienen con OpenDevelop. También reciben menos soporte. Cuente con partes que faltan, etiquetas sin traducir y funciones que no funcionan en todas las plataformas. Reporte los problemas en las [incidencias de OpenDevelop](https://github.com/lextudio/OpenDevelop/issues).

## Instalarlos {#install-them}

OpenDevelop 6.0 confía de fábrica en `lextudio/opendevelop-addins`. Sus complementos aparecen en **Disponibles**, en **Herramientas > Administrador de complementos**. Proceden de las versiones de GitHub de ese repositorio como archivos `.odaddin`.

1. Abra **Herramientas > Administrador de complementos**.
2. Seleccione un complemento en **Disponibles** y elija **Instalar**. No aparece ningún cuadro de diálogo de confirmación.
3. Reinicie OpenDevelop. El complemento se carga después del reinicio.

El administrador ofrece la versión más reciente del repositorio. Si todavía muestra una anterior, elija **Actualizar**: la lista puede proceder de una visita anterior.

::: warning La lista puede estar vacía en OpenDevelop 6.0.0
No hay ninguna versión de los complementos para 6.0.0. La siguiente está prevista para 6.0.1, junto con OpenDevelop 6.0.1. Hasta entonces, la versión más reciente es `v6.0.0-rc12`, que está marcada como versión preliminar, y OpenDevelop 6.0.0 no muestra las versiones preliminares al principio. Para verla, seleccione **Mostrar versiones preliminares** en el administrador. Todavía no se ha probado que estos complementos funcionen en 6.0.0.
:::

Los complementos de la versión `v6.0.0-rc12` pueden no funcionar en versiones anteriores a 6.0.0.

Un complemento que no es compatible con su sistema no se instala. En macOS, **C++ Binding** muestra "Cpp Binding cannot be installed here: it supports only windows, and this is macos." **File Type Registerer** tampoco se instala en macOS.

Los 19 complementos de `v6.0.0-rc12` suman juntos una descarga de unos 123 MB. Solo Stride Game Studio ocupa 70 MB de ella.

## Los complementos {#the-addins}

Las notas indican lo que ocurrió en macOS (Apple silicon) con una versión de prueba temprana de OpenDevelop 6.0, si no mencionan otra cosa. En Windows, los desarrolladores instalaron tres complementos de la versión `v6.0.0-rc12` con el Administrador de complementos, en una versión de prueba tardía de 6.0.0: C++ Binding, Reporting y Workflow Designer. Los tres se cargaron. Compilaciones algo más antiguas de los demás también se cargaron allí. Nadie ha probado Linux.

| Complemento | Qué hace | Dónde se encuentra | Qué se observó |
|---|---|---|---|
| HTTP Client | Envía solicitudes desde archivos `.http` | **Herramientas > HTTP Client** | Funciona |
| Editor de Recursos | Edita archivos `.resx` | Abra un archivo `.resx` | Funciona |
| Kit de herramientas de expresiones regulares | Prueba expresiones regulares | **Herramientas > Kit de herramientas de expresiones regulares** | Funciona |
| Hex Editor | Muestra los archivos binarios en hexadecimal | Abra un archivo binario | Funciona |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Diseña actividades de Windows Workflow Foundation (CoreWF) | Abra un archivo `.xaml` de flujo de trabajo | Funciona |
| MewUI Designer | Diseña ventanas de Aprillz.MewUI | Abra un archivo `.mxaml` | Funciona |
| [GTK Designer](#gtk-designer) | Diseña ventanas para GTK 4 | Abra un archivo `.ui` para GTK 4 | Funciona en Windows |
| Diagrama de clases | Dibuja los tipos de un proyecto | **Diagrama de clases** en el menú contextual del proyecto | Funciona, con carencias |
| Generador de perfiles | Registra perfiles de CPU y de asignaciones | **Analizar > Generador de perfiles** | Funciona, con carencias |
| Cobertura de código | Muestra qué código ejecutaron las pruebas | **Analizar > Prueba > Ejecutar todas las pruebas con cobertura de código** | Funciona, con carencias |
| Container Manager | Enumera contenedores e imágenes | **Ver > Contenedores** | Parcialmente |
| [Google Cloud](google-cloud.md) | Muestra `gcloud`, los servicios y registros de Cloud Run, e implementa en Cloud Run | **Herramientas > Google Cloud...** | Se abre (todavía no publicado) |
| [AWS Lambda](aws-lambda.md) | Muestra `aws`, las funciones Lambda y sus registros, e implementa en Lambda | **Herramientas > AWS Lambda...** | Se abre (todavía no publicado) |
| [Azure Functions](azure-functions.md) | Crea y ejecuta proyectos de Azure Functions localmente | **Herramientas > Azure Functions...** | Se abre (todavía no publicado) |
| [Aspire](aspire.md) | Crea aplicaciones Aspire, ejecuta el AppHost y asocia el depurador | **Herramientas > Aspire...** | Funciona, con carencias (todavía no publicado) |
| Explorador de bases de datos | Examina las conexiones de bases de datos | **Ver > Explorador de bases de datos** | El panel se abre |
| Code Quality | Muestra matrices de dependencias de los ensamblados | **Analizar > Analizar la calidad del código** | Se abre |
| Icon Editor | Edita archivos `.ico` | Abra un archivo `.ico` | Funciona en Windows |
| AddIn Scout | Examina el árbol de complementos cargado | **Herramientas > AddIn Scout** | Falta el texto |
| File Type Registerer | Registra los tipos de archivo de OpenDevelop | **Herramientas > Opciones > General > Asociaciones de formatos de archivo** | Solo Windows |
| [Reporting](#report-designer) | Diseña informes | Abra un archivo `.srd` | Funciona en Windows, con carencias |
| [Stride Game Studio](#stride-game-studio) | Hospeda los editores de recursos y escenas de Stride | Abra el archivo `.sdpkg` de un juego de Stride | Funciona, con carencias |
| [C++ Binding](cpp-projects.md) | Abre y compila proyectos de C++ | Abra un archivo `.vcxproj` | Funciona en Windows, con carencias. Solo Windows |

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

Muestra el desplazamiento, los bytes y el texto, 16 bytes por fila, con las etiquetas de columna de `0` a `F`. Cuando el editor es estrecho, una barra de desplazamiento horizontal mueve los bytes y el texto, y la columna de desplazamiento se queda en su sitio.

La columna de texto muestra un carácter por cada byte: los caracteres ASCII imprimibles tal cual, y un punto para cualquier otro byte.

Arrastre sobre los bytes de cualquiera de las columnas para seleccionarlos. La selección se resalta en esa columna y se enmarca en la otra. Al hacer clic en un byte, el cursor se pone en él, y un recuadro punteado marca el mismo byte en la otra columna. Ambas cosas funcionan con la vista desplazada. No se probó a copiar bytes.

### Workflow Designer y MewUI Designer {#workflow-designer-and-mewui-designer}

Los dos se abren con una vista de **Diseño** y una vista de código fuente una junto a otra, y un cuadro de herramientas.

- **Workflow Designer:** no hay plantilla para un flujo de trabajo, así que abra un archivo `.xaml` que tenga uno. El cuadro de herramientas enumera 60 actividades, y la línea de estado indica el número de actividades del flujo de trabajo.
- **MewUI Designer:** la vista previa dibuja la ventana.

**Encontrar un fallo en un flujo de trabajo.** Seleccione una actividad y elija el botón **Punto de interrupción** sobre el diseño (Ctrl+E, B), después **Ejecutar**. Los botones de al lado siguen:

| Botón | Qué hace | Teclas |
|---|---|---|
| **Continuar** | Sigue hasta el siguiente punto de interrupción | Ctrl+E, D |
| **Step** | Va a la siguiente actividad, también a una interna | Ctrl+E, S |
| **Paso a paso por procedimientos** | Va a la siguiente actividad del mismo nivel y ejecuta las internas sin detenerse | |
| **Paso a paso para salir** | Ejecuta hasta salir de la actividad que contiene a esta | |

Un punto de interrupción detiene antes de que se ejecute su actividad, y permanece con la actividad cuando cambia el flujo de trabajo. También se muestran los pasos de un diagrama de flujo que no están conectados. Los desarrolladores probaron un punto de interrupción y **Paso a paso por procedimientos** con la versión `v6.0.0-rc12` en Windows. Los demás botones y el resto de este párrafo siguen las notas de la versión y el código fuente.

Cuando el flujo de trabajo se detiene, el diseño no se desplaza hasta la actividad actual. La línea de debajo del diseño la nombra.

El motor que ejecuta el flujo de trabajo procede de [Rehosted Workflow Designer](/es-mx/openavalon/showcase#rehosted-workflow-designer), de Andrei Oros.

### GTK Designer {#gtk-designer}

Agrega una pestaña **Diseño** a los archivos `.ui` creados para GTK 4. Los archivos para GTK 3 se abren solo en el editor de texto. Debe tener GTK 4 instalado en su computadora.

Un objeto al que cambie el nombre en el diseñador recibe el nuevo nombre también en el código, y **Deshacer** revierte ambos. Los desarrolladores abrieron una ventana con el diseñador en Windows. Yo no lo he probado.

### Diseñador de informes {#report-designer}

El complemento **Reporting** diseña informes, que son archivos `.srd`. Elija **Archivo > Nuevo > Archivo** y busque `report` para crear uno vacío. Un informe tiene tres pestañas: el diseño, su XML en **XmlView** y una vista previa en **WpfPreview**.

Se trabaja con el mouse:

- **Agregar un elemento:** arrástrelo desde el panel **Cuadro de herramientas** hasta una sección, o selecciónelo allí y dibújelo. Hay `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` e `Image`.
- **Cambiarlo:** muévalo, también a otra sección, o arrastre sus controladores. Dibuje un marco alrededor de varios elementos para seleccionarlos. El panel **Propiedades** muestra lo que tienen en común.
- **Más comandos:** haga clic con el botón derecho en un elemento para ver **Cortar**, **Copiar**, **Pegar**, **Eliminar** y **Ver código**. En un lugar vacío de una sección solo está **Pegar**. Las propias secciones no se pueden eliminar.

Un informe de SharpDevelop 4 conserva al guardarlo lo que este diseñador no conoce.

Lo que todavía no funciona:

- El IDE no puede exportar un informe a PDF. Está previsto para la próxima versión de los complementos.
- No se puede elegir un archivo para una imagen. También está previsto. En un informe que ya tiene uno, el archivo permanece en el informe.
- Si una fuente del informe no está en su computadora, al guardar se escribe otra fuente en el archivo.
- Es posible que no se pueda eliminar un elemento con un texto de más de 200 caracteres.
- **Archivo > Abrir** con sus teclas, Ctrl+O, no hace nada mientras el diseño tiene el foco. Haga clic antes en otro panel.

Los desarrolladores lo probaron en Windows con sus propias compilaciones de OpenDevelop y del complemento. Con la versión `v6.0.0-rc12`, movieron un elemento, guardaron el informe y abrieron el menú contextual.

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

El panel muestra **Agregar conexión...** y un nodo **Databases**. No se probó ninguna conexión.

[Chat](chat.md) forma parte de OpenDevelop y no es un complemento que se instale.

### Code Quality {#code-quality}

Abre el **Code Quality Analyzer** con una pestaña **Matriz de dependencias**, los botones **Agregar ensamblado** y **Agregar ensamblado del proyecto actual**, y "Please select an assembly". No se probó a cargar un ensamblado.

### Kit de herramientas de expresiones regulares {#regular-expressions-toolkit}

Se abre como una pestaña de documento. Escriba un patrón en **Regex** y algo de texto en el cuadro de abajo, y elija **Buscar**. Las coincidencias aparecen con su **Valor**, **Índice**, **Fin**, **Longitud** y **Grupos**. Solo se probó **Buscar**.

### AddIn Scout {#addin-scout}

La pestaña se abre con el árbol a la izquierda y los detalles a la derecha, pero en macOS los elementos del árbol y las etiquetas no tienen texto, así que no se puede usar.

### Icon Editor {#addins-that-did-not-work}

Muestra las imágenes de un icono en todas las profundidades de color. Los desarrolladores lo probaron en Windows.

### Reglas de StyleCop {#stylecop}

El complemento Source Analysis, que comprobaba el código con StyleCop, ya no se publica. Si lo tiene, quítelo en el **Administrador de complementos**. No es necesario: [agregue el paquete NuGet](packages.md#add-a-package) `StyleCop.Analyzers` a su proyecto de C#. Al compilar, el compilador reporta las reglas como advertencias con números como SA1300. Probé la versión 1.2.0-beta.556 del paquete con un pequeño proyecto de consola en macOS y `dotnet build`, no en el IDE.

## Quitar un complemento {#remove-an-addin}

Selecciónelo en **Instalados** y elija **Desinstalar** o **Deshabilitar**, y después reinicie. Consulte [Complementos](addins.md).
