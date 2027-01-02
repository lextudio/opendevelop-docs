# Proyectos web

OpenDevelop crea, compila y ejecuta los tipos de proyecto de ASP.NET Core del SDK de .NET. Esta página muestra qué le da cada uno y cómo ejecutarlo. Los pasos son los mismos para todos, así que van primero.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Su primera página web](walkthroughs/first-web-page.md), [Escribir una aplicación web con Blazor](walkthroughs/first-blazor-app.md), [Escribir una API web](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Crear, ejecutar y detener {#create-run-and-stop}

1. Elija **Archivo > Nuevo > Solución**, busque la plantilla (consulte [Tipos de proyecto y lenguajes](templates.md)), escriba un nombre, compruebe la ubicación y elija **Crear**.
2. Compruebe los puertos en `Properties/launchSettings.json`. Consulte [Establecer los puertos](#set-the-ports).
3. Elija **Compilar > Compilar solución**.
4. Elija **Depurar > Ejecutar sin depurador**. La aplicación se inicia con `dotnet`. El servidor imprime la dirección en la que escucha, por ejemplo `Now listening on: http://localhost:5101`. No se comprobó para esta página dónde aparece ese texto en el IDE.
5. Abra esa dirección en un navegador. Si el perfil de inicio de `launchSettings.json` tiene `"launchBrowser": true`, la página se abre sola en cuanto el servidor responde. **Depurar > Ejecutar** hace también esto. Los desarrolladores de OpenDevelop lo probaron; yo no. El navegador se abre también cuando el programa no escribe nada mientras se inicia. Para que el servidor ejecute primero la página de inicio, de modo que un punto de interrupción allí se detenga antes de que se abra el navegador, seleccione **Solicitar la página de inicio antes de abrir el navegador** en la página **Inicio de ASP.NET Core** de las opciones del proyecto. Está desactivada de forma predeterminada.

Para detenerse en un punto de interrupción, inicie en su lugar con **Depurar > Ejecutar**. Consulte [Depurar una aplicación web](#debug-a-web-app).

## Establecer los puertos {#set-the-ports}

`Properties/launchSettings.json` contiene las direcciones en las que escucha la aplicación, una lista para cada perfil (`http` y `https`). En la versión usada para esta página, un proyecto creado en OpenDevelop puede obtener el puerto `0` en todas las direcciones:

```json
"applicationUrl": "http://localhost:0"
```

La aplicación se detiene entonces al iniciarse con el mensaje "Dynamic port binding is not supported when binding to localhost". Se observó con **ASP.NET Core Web API**. Mire el archivo de cualquier proyecto web que cree y sustituya un `0` por un número fijo, por ejemplo:

```json
"applicationUrl": "http://localhost:5100"
```

En el perfil `https` el valor tiene dos direcciones, por ejemplo `"https://localhost:7100;http://localhost:5100"`. Guarde el archivo antes de ejecutar el proyecto. Los demás proyectos de esta página se ejecutaron con los puertos fijados de este modo en números concretos.

## Los tipos de proyecto {#the-project-types}

| Plantilla | Qué obtiene | Ejecútela y |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` que responde a todas las peticiones con un texto | `GET /` devuelve `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` con un punto de conexión `/weatherforecast`, un archivo `.http` y un documento OpenAPI | `GET /weatherforecast` devuelve JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` con páginas `.cshtml` y sus clases `.cshtml.cs` | `GET /` devuelve la página Home |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` y `Views/` | `GET /` devuelve la página Home |
| **Blazor Web App** | `Components/` con `App.razor`, un diseño y páginas como `Counter.razor` | `GET /` devuelve la página de la aplicación |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; se ejecuta en el navegador | `GET /` devuelve la página que carga la aplicación |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` y `Services/GreeterService.cs` | responde a clientes gRPC |
| **Worker Service** | `Program.cs` y `Worker.cs`; sin página web | escribe una línea de registro cada segundo |

Cada uno de ellos se compila y se inicia desde OpenDevelop. A continuación hay una sección para cada uno y después las características que todos comparten.

### Web API {#web-api}

`Program.cs` asigna `GET /weatherforecast`, que devuelve una lista de cinco previsiones como JSON. En el entorno Development, la plantilla sirve además un documento OpenAPI en `/openapi/v1.json`. El proyecto tiene un archivo `.http` con una petición de ejemplo.

### Razor Pages y MVC {#razor-pages-and-mvc}

Ambos producen páginas en el servidor. Un proyecto de Razor Pages guarda cada página como un archivo `.cshtml` con una clase `.cshtml.cs` al lado, y un diseño compartido en `Pages/Shared`. Un proyecto MVC tiene `HomeController` en `Controllers/` y una vista para cada acción en `Views/Home`.

### Blazor {#blazor}

Una **Blazor Web App** representa sus componentes, como `Counter.razor`, en el servidor. Una **Blazor WebAssembly Standalone App** no tiene código de servidor propio: el navegador descarga el runtime de .NET y ejecuta los componentes. En ambas, un componente es un archivo `.razor` con marcado y un bloque `@code`. El editor trata los archivos `.razor` como Razor y los archivos `.razor.css` como CSS.

### gRPC {#grpc}

El servicio se describe en `Protos/greet.proto`, y `Services/GreeterService.cs` lo implementa. Una petición simple de un navegador a la dirección del servicio obtiene la respuesta `400 Bad Request`, porque la dirección habla gRPC y no HTTP normal. Use un cliente gRPC para llamarlo. Para esta página no se probó ningún cliente.

### Worker Service {#worker-service}

Un servicio de trabajo es un programa que se ejecuta en segundo plano y no tiene página web. `Worker.cs` contiene un bucle que registra la hora una vez por segundo, y `Program.cs` lo inicia. Ejecútelo con **Depurar > Ejecutar sin depurador**; las líneas de registro aparecen en la salida de consola del programa.

La ventana Nuevo proyecto puede mostrar dos plantillas con el nombre **Worker Service**. Una de ellas procede del paquete de plantillas de identidad de Microsoft, si ese paquete está instalado en su SDK de .NET, y es un proyecto más antiguo y distinto. Seleccione la entrada cuyo nombre corto es `worker`; la ventana muestra el nombre corto debajo de la descripción de la plantilla.

## Depurar una aplicación web {#debug-a-web-app}

Ponga un punto de interrupción en el código que atiende una petición, por ejemplo en una línea del controlador de `/weatherforecast` de un proyecto Web API, y elija **Depurar > Ejecutar**. Cuando la aplicación esté en marcha, envíe una petición desde un navegador o desde el archivo `.http`. El depurador se detiene en la línea y el panel **Variables locales** muestra las variables del controlador. En un proyecto Web API que se probó, el panel enumeró `index` y `summaries`. Continúe con los comandos descritos en [Depuración](debugging.md).

El código propio de la página se depura en Chrome, Edge o Chromium. Arc no se admite. Para usar otro navegador Chromium, establezca la variable `CHROME_PATH` en su programa antes de iniciar OpenDevelop. No lo he probado.

El navegador se inicia con un perfil nuevo y vacío, así que allí no tiene la sesión iniciada en ningún sitio. Edge se abre como invitado, porque de lo contrario inicia sesión con la cuenta de trabajo de Windows y sincroniza sus datos. OpenDevelop elimina el perfil cuando termina la depuración. Lo leí en el código y no lo he probado.

## Depurar en Firefox {#debug-in-firefox}

El complemento **Depurador de Firefox**, de [Complementos adicionales](extra-addins.md), depura una página en Firefox y en los navegadores basados en él. Necesita [Node.js](https://nodejs.org/). Es para una carpeta que usted abrió con su archivo `.vscode/launch.json`. Añada una configuración con `"type": "firefox"` y `"request": "launch"`, con `"file"` para una página en disco, o `"url"` y `"webRoot"` para una página de un servidor. Después elija **Depurar > Ejecutar**. No se admite una configuración `attach`. Un punto de interrupción en código que se ejecuta mientras la página se carga puede pasarse por alto la primera vez. Vuelva a cargar la página.

En Ubuntu, Firefox es un snap y no puede leer el perfil temporal. La depuración termina entonces con "connect ECONNREFUSED" y Firefox permanece abierto. Establezca `"tmpDir"` en la configuración en una carpeta de su área de trabajo.

Los desarrolladores depuraron una página con una compilación anterior en macOS con Zen. Yo no lo he probado.

## Editar los archivos de un proyecto web {#editing-the-files-of-a-web-project}

El editor colorea los archivos `.razor` como Razor, los archivos `.razor.css` como CSS y los archivos `.cs` como C#. No se probaron para esta página la finalización de código dentro de los archivos `.razor` y `.cshtml` ni la Recarga activa de una aplicación web en ejecución.

## Publicar {#publish}

En el panel **Proyectos**, haga clic con el botón derecho en el proyecto web y elija **Publicar en carpeta...**. El comando existe para los proyectos de ASP.NET Core. Otros programas tienen en su lugar [**Publicar…**](publishing.md). Según el código que hay detrás, pide un perfil, una configuración y una carpeta de salida (la predeterminada es `bin/Release/publish`), ejecuta `dotnet publish` y abre la carpeta cuando termina correctamente. Puede leer perfiles `.pubxml`. No se ejecutó ninguna publicación para esta página. Para otros destinos, como contenedores o servicios en la nube, ejecute `dotnet publish` con las opciones que necesite el destino en el [Terminal](terminal.md).

## No cubierto {#not-covered}

Otras plantillas web de la ventana Nuevo proyecto, por ejemplo las de identidad de Microsoft, Angular o React, no se ejecutaron para esta página.
