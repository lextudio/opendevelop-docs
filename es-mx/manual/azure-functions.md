# Azure Functions

El complemento Azure Functions crea proyectos de Azure Functions con Azure Functions Core Tools (`func`), agrega funciones, las ejecuta en su computadora e inicia el emulador de almacenamiento Azurite. Todo se ejecuta localmente: no necesita una cuenta de Azure y no se implementa nada en Azure.

> **Nuevo y en versión preliminar.** El complemento está en el repositorio [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) y todavía no está en ninguna versión publicada. Instálelo desde el **Administrador de complementos** cuando lo esté, como describe [Complementos adicionales](extra-addins.md).

## Lo que necesita primero {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), versión 4. El complemento crea proyectos para el modelo de trabajo aislado con .NET 8, .NET 9 o .NET 10.
- Un [SDK de .NET](dotnet-sdks.md) para el marco que elija.
- Para ejecutar funciones de temporizador, de cola y de blob, que necesitan una conexión de almacenamiento, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), por ejemplo con `npm install -g azurite`. Las funciones HTTP no lo necesitan.

## Indicar a OpenDevelop dónde están las herramientas {#tell-opendevelop-where-the-tools-are}

Si `func` o Azurite están instalados en un lugar donde el complemento no busca, elíjalos en **Herramientas > Opciones > Herramientas > Azure Functions**. Cada cuadro muestra lo que encuentra la búsqueda automática; déjelo vacío para usar eso. Un archivo que usted elija se usa en exclusiva: si no existe, la ventana Azure Functions lo indica.

## Crear un proyecto {#create-a-project}

1. Elija **Herramientas > Azure Functions...**. La línea de estado muestra cuáles de `func`, el SDK de .NET y Azurite se encontraron.
2. Elija **Nuevo proyecto...** y llene el formulario: la carpeta en la que crear el proyecto (**Examinar...** la selecciona), el nombre del proyecto, la plataforma de destino (`net8.0`, `net9.0` o `net10.0`) y la plantilla de desencadenador de la primera función. Elija **Aceptar**.
3. Espere. Un `func init` real y un `func new` tardaron cada uno unos 30 segundos en una Mac con Apple silicon. La línea de la parte inferior de la ventana dice "Created" con la carpeta del proyecto cuando termina.
4. Abra el nuevo `.csproj` con **Archivo > Abrir > Solución**.

**Nueva función...** agrega una función al proyecto de la solución abierta que tenga un `host.json`.

## Ejecutarlo {#run-it}

Elija **Ejecutar (func start)**. Inicia `func start` en el panel **Terminal**, en la carpeta del proyecto, y necesita una carpeta de confianza. El terminal enumera las funciones y sus direcciones; una función HTTP responde en `http://localhost:7071/api/<name>`.

**Iniciar Azurite** ejecuta Azurite en el terminal con sus datos en la carpeta local de datos de aplicación de OpenDevelop. **Usar almacenamiento de Azurite** establece `AzureWebJobsStorage` en `UseDevelopmentStorage=true` en el `local.settings.json` del proyecto. Un proyecto creado por `func init` ya tiene ese valor, así que esto es para proyectos que apuntan a otro sitio.

## Qué se probó {#what-was-tried}

Se recorrió todo el proceso en OpenDevelop 6.0 en macOS con Core Tools 4.17.0 y el SDK de .NET 11, mediante una prueba que maneja el IDE: **Nuevo proyecto...** creó un proyecto .NET 10 con una función HTTP, se abrió el proyecto, **Nueva función...** agregó una función de temporizador, **Usar almacenamiento de Azurite** conservó el valor, y **Ejecutar (func start)** inició el proyecto en el terminal, donde respondió a `http://localhost:7071/api/Function1` con "Welcome to Azure Functions!". Tardó unos tres minutos y medio. Una segunda ejecución, con Azurite, creó un proyecto con una función de temporizador, inició Azurite con **Iniciar Azurite** y ejecutó el proyecto; el host reportó que se estaba ejecutando. Una tercera ejecución creó un proyecto con una función de cola, puso un mensaje en su cola, ejecutó el proyecto, y la función tomó el mensaje de la cola. Sin Azurite, el mismo tipo de proyecto se detiene al inicio con "Connection refused" en el puerto 10000. Las demás plantillas solo se probaron a mano fuera del IDE, y no se probaron Windows ni Linux.
