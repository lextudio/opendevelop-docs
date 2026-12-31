---
description: Use el IDE gratuito OpenDevelop en Chrome o Edge sin instalarlo. Qué funciona, qué no, dónde guarda sus archivos el navegador y cómo no perderlos.
---

# OpenDevelop en el navegador

La versión web es el IDE en una página web: [ide.opendevelop.net](https://ide.opendevelop.net/). No hay nada que instalar, ni siquiera .NET. El editor, el compilador y sus programas se ejecutan en el navegador, en su computadora. [Cree un proyecto nuevo](#make-a-project) siempre que quiera probar una idea. También puede [abrir un repositorio de GitHub](#open-a-repository) por su dirección.

::: warning Es una versión preliminar
Es una compilación de desarrollo. Puede ser más reciente que la última versión publicada, y no es tan estable como la versión de escritorio. Guarde los proyectos que importan en [una carpeta de su computadora](#where-your-files-are) o súbalos a GitHub. Para el trabajo diario, [instale OpenDevelop](installation.md).
:::

## Cuándo usar la versión de escritorio {#desktop-version}

La versión web es buena para probar una idea en un proyecto nuevo en cualquier momento, para curiosear en un repositorio y para programas pequeños. [Instale la versión de escritorio](installation.md) cuando quiera:

- ejecutar programas de ASP.NET Core o ejecutar pruebas unitarias
- cambiar código mientras el programa se ejecuta, con Recarga activa
- publicar un programa
- trabajar con agentes de programación en el panel **Chat**, o instalar complementos
- usar un servidor de Git distinto de GitHub

[Esta tabla](../features/mobile-and-web.md#at-a-glance) compara todas las versiones, y [la lista de abajo](#what-does-not-work) tiene los detalles.

## Código abierto, sin servidor oculto {#open-source}

- **Cualquiera puede obtener el código.** OpenDevelop es de código abierto bajo la licencia MIT, incluida la versión web: aquí está [su código fuente](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), y aquí está [el sitio terminado](https://github.com/lextudio/opendevelop-web). Puede leerlo, compilarlo, cambiarlo y [ponerlo en su propio servidor](web-server.md). El historial del repositorio del sitio nombra el commit de OpenDevelop a partir del cual se compiló cada actualización.
- **Todo el trabajo sobre un programa, en una sola página.** Cree un proyecto o clone uno, edítelo, diseñe sus ventanas, compílelo, ejecútelo y depúrelo, y suba sus cambios. [La tabla de abajo](#project-types) indica qué funciona para cada proyecto.
- **Todo se ejecuta en el espacio aislado del navegador.** El IDE, los compiladores y sus programas son WebAssembly en Chrome o Edge. No hay ninguna cuenta nuestra.
- **El servidor hace dos cosas.** Envía los archivos del sitio. Y cuando usa Git con GitHub, reenvía las peticiones de Git, porque GitHub no responde a páginas de otros sitios. Lo que clona o sube pasa entonces por él, pero no tiene código que lo almacene. La [página de privacidad](../privacy.md#opendevelop-in-the-browser) indica qué puede registrar Cloudflare. También puede leer [su programa](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

No tiene por qué creernos. Abra las herramientas de desarrollo del navegador y mire la pestaña **Network**. Aparte del propio sitio, el IDE contacta con nuget.org y con los orígenes de paquetes que haya agregado, cuando busca o restaura paquetes. Las peticiones de Git van al sitio, a direcciones que empiezan por `/github/`. Un programa que ejecute puede contactar él mismo con otros servidores. Consulte la [página de privacidad](../privacy.md#opendevelop-in-the-browser).

## Qué necesita {#what-you-need}

- Un Chrome o Edge actual en una computadora, con la aceleración de gráficos activada. Firefox, Safari y los teléfonos no funcionan.
- Una pantalla de 1440 × 900 o más. Para los diseñadores, 1920 × 1080 es mejor. Estos son los tamaños después del escalado de su sistema: una pantalla de 2880 × 1800 al 200 % cuenta como 1440 × 900. La página no se inicia en una pantalla cuyo lado más corto sea inferior a 500.
- Una buena conexión para la primera visita: unos 90 MB antes de que se muestre la ventana, y unos 130 MB más cuando abre el primer proyecto, para el SDK de .NET, la compilación y el servicio de C#. Estas cifras se calculan a partir de los archivos del sitio. El navegador conserva los archivos, así que las visitas posteriores se inician más rápido.

En una pantalla más pequeña, haga sitio al diseñador: active [ocultar automáticamente](windows.md) para paneles como **Salida** y **Cambios de Git**, o ciérrelos.

Si el navegador o la pantalla no pueden ejecutar OpenDevelop, la página dice qué falta antes de que empiece la descarga grande, e incluye un vínculo a la versión de escritorio.

## Probar una idea en un proyecto nuevo {#make-a-project}

Cuando quiera probar algo, cree un proyecto nuevo. No necesita iniciar sesión, ni instalación, ni ninguna carpeta de su computadora. Elija la plantilla que encaje:

| Para probar | Plantilla |
|---|---|
| Un trozo de código, un algoritmo o un paquete NuGet | **Console App** |
| Una ventana con XAML | **OpenAvalon WPF Application** |
| Un formulario con controles | **OpenAvalon Windows Forms App** |
| Código que comparten varios programas | **Class Library** |

Cada una existe para C#, Visual Basic y F#. [Esta tabla](#project-types) indica qué funciona con cuál.

Para un programa de consola, estos son los pasos. Difieren de [los de la versión de escritorio](first-project.md).

1. Elija **Archivo > Nuevo > Solución**, seleccione **Console App** y elija **Siguiente**. Si la lista es corta, solo tiene las plantillas que usó antes: elija **Todos los tipos de proyecto**.
2. Escriba el nombre `HelloWorld`. Mantenga la ubicación `/home/OpenDevelop Projects`, que está en el navegador, o escriba una carpeta de su computadora dentro de `/folders`: consulte [más abajo](#open-a-folder-of-your-computer).
3. Deje seleccionado **Crear directorio para la solución** y elija **Crear**. Un proyecto que está directamente en `/home` o `/folders` no se compila.
4. Con el primer proyecto, la página descarga el SDK de .NET y dice **Loading the .NET SDK…**. Espere hasta que el proyecto esté en el panel **Proyectos**. Entonces se abre su archivo de código fuente principal.
5. Presione Ctrl+F5. El programa se compila y se ejecuta en el panel **Terminal**, ya que no hay ventana de consola.
6. Presione F5 para depurarlo. El depurador está hecho para el navegador y [puede menos](#what-does-not-work) que el de la versión de escritorio.

Chrome y Edge se reservan algunos métodos abreviados, como Ctrl+N, Ctrl+T y Ctrl+W. Use los menús para esos comandos.

Un proyecto de WPF o Windows Forms se inicia del mismo modo. Su ventana o formulario se abre en el diseñador, salvo un formulario en F#, y [el programa se ejecuta en una pestaña propia](#run-a-wpf-program).

Para probar un paquete, elija **Proyecto > Administrar paquetes...**. Para conservar el proyecto, [cópielo en su disco o súbalo](#where-your-files-are).

### Si está aprendiendo C# {#learn-csharp}

Puede escribir y ejecutar su primer programa sin preparar una computadora para ello. No necesita Visual Studio, ni Visual Studio Code, ni el SDK de .NET, ni ninguna cuenta: abra la página, cree una **Console App** y presione Ctrl+F5. La finalización, las marcas de error y un depurador con puntos de interrupción están ahí desde el principio. Esto también ayuda en una computadora en la que no puede instalar programas, si tiene Chrome o Edge.

Visual Studio Code también tiene una versión web, pero está pensada para leer y editar. Su [documentación](https://code.visualstudio.com/docs/setup/vscode-web) dice que allí no están disponibles el terminal ni el depurador, y recomienda la aplicación de escritorio, GitHub Codespaces o un túnel a otra computadora para ejecutar código. OpenDevelop compila, ejecuta y depura su programa en la propia página, sin ninguna computadora detrás.

Antes de empezar, sepa esto: la primera visita es [una descarga grande](#what-you-need), y sus programas están solo en este navegador hasta que los [guarde en otro sitio](#where-your-files-are).

## Probar un ejemplo {#try-a-sample}

1. Elija **Archivo > Abrir > Proyecto/solución**. La ventana empieza en la carpeta `samples`.
2. Abra `Menu` y seleccione `Menu.csproj`. OpenDevelop pregunta si confía en la carpeta; elija **Confiar en la carpeta**.
3. Presione Ctrl+F5. El programa se compila y se ejecuta en el panel **Terminal**, donde le pide su nombre.
4. Para depurarlo, establezca un punto de interrupción en `Program.cs` y presione F5. Consulte [Depuración](debugging.md).

Los demás ejemplos son `FSharp`, `VisualBasic` y `Mouse`.

## Abrir un repositorio de GitHub {#open-a-repository}

### Desde el IDE {#from-the-ide}

1. Elija **Archivo > Abrir repositorio de GitHub**, o el botón de la Página de inicio.
2. [Inicie sesión](#github-sign-in). La ventana muestra entonces sus repositorios.
3. Seleccione uno, o escriba `owner/name` o una dirección de github.com en **Repositorio**. Puede elegir otra rama.
4. Elija **Clonar**. OpenDevelop clona el repositorio con sus submódulos y lo abre.

### Mediante una dirección {#by-an-address}

Ponga el propietario y el nombre del repositorio después de `https://ide.opendevelop.net/open/`:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Abra esa dirección en Chrome o Edge. Mientras se carga el IDE, la página le pide que inicie sesión en GitHub. Elija **Iniciar sesión** y autorice la aplicación **OpenDevelop Web** en la ventana que se abre. Consulte [Iniciar sesión en GitHub](#github-sign-in).
2. El repositorio se clona con sus submódulos y la página muestra el progreso. **Cancelar** lo detiene.
3. OpenDevelop pregunta si confía en la carpeta. Después abre la solución. Si no hay ninguna, abre un proyecto o el README.

El clon está en `/home/repos/<owner>/<repository>`, en el navegador. Si vuelve a abrir la misma dirección, OpenDevelop abre ese clon con sus cambios y no lo descarga de nuevo. Para obtener commits nuevos, use `git pull`.

### Vincular a su propio repositorio {#link-to-your-repository}

Con una dirección así en su README, otras personas pueden abrir su proyecto sin instalar nada. Copie esta línea y ponga el propietario y el nombre de su repositorio:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Los visitantes necesitan Chrome o Edge en una computadora, y tienen que iniciar sesión en GitHub, también para un repositorio público. Dígalo junto al vínculo.
- Abra usted primero el vínculo y compile allí el proyecto. [No todos los proyectos funcionan](#project-types).

## Usar Git {#git}

[Cambios de Git y Git Workbench](git.md) funcionan como en la versión de escritorio: allí se agrega al stage, se hace commit, se comparan archivos y se consulta el historial. También puede escribir comandos `git` en el panel **Terminal**. Es [el propio Git](https://github.com/lextudio/web-git), versión 2.98, en la página. Antes de su primer commit, dígale a Git quién es usted, y use el nombre y la dirección que deban mostrar los commits:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Después, en la carpeta del repositorio:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

También funcionan las ramas, `merge`, `rebase`, `stash`, `tag`, `submodule` y los clones con `--depth`. Lo que necesita otro programa no: los hooks, SSH, Git LFS, un paginador y un editor. Así que dé el mensaje de un commit con `-m`.

Cuando usted y otra persona han hecho commits, `git pull` pregunta cómo unirlos. Use `git pull --rebase` o `git pull --no-rebase`.

Para usar Git en un proyecto nuevo, escriba `git init` en su carpeta. Los proyectos nuevos no tienen `.gitignore`, así que cree uno con las líneas `bin/`, `obj/` y `.od/` antes del primer `git add .`.

- Solo funcionan los repositorios de github.com, a través de HTTPS. Una dirección SSH de GitHub se usa como una de HTTPS.
- No hay Git en [una carpeta de su computadora](#open-a-folder-of-your-computer), porque su `.git` queda fuera de la página. Use allí el Git de su computadora.
- El repositorio entero debe caber en la memoria del navegador, y un push puede tener como máximo unos 100 MB.
- Un repositorio que se abre puede no compilarse todavía. Con un proyecto de Uno Platform, la restauración de los paquetes se quedó sin memoria.

### Iniciar sesión en GitHub {#github-sign-in}

Todo lo que va a GitHub necesita iniciar sesión: clonar, también un repositorio público, `git pull` y `git push`. La página lo pide cuando es necesario, y usted inicia sesión en la propia página de GitHub. También puede iniciar sesión usted mismo: elija **Iniciar sesión** en el extremo derecho de la fila de menús. Una tabla muestra qué funciona sin iniciar sesión y con ella. Después aparecen allí su foto y su nombre, con un menú para administrar el acceso y cerrar sesión.

**OpenDevelop Web** es una GitHub App, y el sitio no guarda ninguna cuenta ni contraseña. El inicio de sesión está solo en la memoria de la página. Termina cuando cierra o recarga la página, y como máximo después de ocho horas.

| Para hacer esto | Necesita |
|---|---|
| Clonar un repositorio público | Iniciar sesión |
| Clonar un repositorio privado | Iniciar sesión y tener la aplicación instalada para ese repositorio |
| Hacer push | Iniciar sesión, tener la aplicación instalada para ese repositorio y el derecho de escribir en él |

Cuando la aplicación no está instalada para un repositorio, elija **Administrar el acceso a repositorios** en el menú que hay debajo de su nombre. El mensaje de error de `git` tiene también la dirección. GitHub le permite elegir qué repositorios puede usar la aplicación. Para cambiar el repositorio de otra persona, haga primero un fork en GitHub y abra su fork.

No necesita iniciar sesión para proyectos nuevos, para carpetas de su computadora, para commits, ni para editar, compilar, ejecutar y depurar.

Los desarrolladores probaron **Iniciar sesión** y **Abrir repositorio de GitHub** con un programa que sustituye a GitHub, todavía no con el propio GitHub.

## Qué proyectos funcionan {#project-types}

**Archivo > Nuevo > Solución** ofrece todos los tipos de esta tabla excepto los dos últimos. Una aplicación de consola o biblioteca nueva es para .NET 11, y un programa de WPF nuevo para .NET 10, a menos que elija otro **Framework**. Ambos tipos se ejecutan.

| Proyecto | Editar | Compilar | Diseñar | Ejecutar | Depurar |
|---|---|---|---|---|---|
| **Console App** en C#, Visual Basic o F# | Sí | Sí | | Sí, en el panel **Terminal** | Sí |
| **Class Library** en C#, Visual Basic o F# | Sí | Sí | | Desde un programa que la use | Desde un programa de consola que la use |
| **OpenAvalon WPF Application** en C# o Visual Basic | Sí | Sí | Sí | Sí, en [una pestaña propia](#run-a-wpf-program) | [Sí](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** en F# | Sí | Sí | No probado | Sí, en [una pestaña propia](#run-a-wpf-program) | [Sí](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** en C# o Visual Basic | Sí | Sí | [Sí](#design-a-form) | Sí, en [una pestaña propia](#run-a-wpf-program) | [Sí](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** en F# | Sí | Sí | No, escriba el formulario en código | Sí, en [una pestaña propia](#run-a-wpf-program) | [Sí](#debug-a-wpf-program) |
| Proyectos de prueba (xUnit, NUnit, MSTest) | Sí | Sí | | No | No |
| ASP.NET Core y Node.js | Como texto | No | | No | No |

Puede abrir proyectos existentes de los dos últimos tipos, pero use la [versión de escritorio](installation.md) para ejecutarlos.

## Diseñar un formulario de Windows Forms {#design-a-form}

Un proyecto nuevo de Windows Forms abre su formulario en el [diseñador](designers.md#windows-forms-programs), con el código fuente debajo. Arrastre controles del panel **Cuadro de herramientas** al formulario, cámbielos en el panel **Propiedades** y haga doble clic en un botón para escribir su controlador de clic.

- **Compile un proyecto nuevo una vez.** Hasta entonces, una línea debajo del formulario puede decir que no se encontró el tipo `System.ComponentModel.Container`. La compilación la quita.
- Los controles de su propio proyecto también se muestran en el formulario después de una compilación.

## Ejecutar un programa de WPF o Windows Forms {#run-a-wpf-program}

Presione Ctrl+F5, o elija **Depurar > Ejecutar sin depurador**. El programa se abre en una pestaña nueva del navegador.

- Si no se abre ninguna pestaña, el navegador la ha bloqueado. Haga clic en el vínculo **Show** con el nombre del programa, que aparece entonces en la página del IDE.
- Todas las ventanas del programa están en esa única pestaña. El programa termina cuando cierra su última ventana o la pestaña.
- Los archivos que cambió el programa vuelven al IDE cuando termina de ese modo. Si lo detiene desde el IDE, esos cambios se pierden.
- Una pestaña en segundo plano se queda parada, así que un programa que no está depurando espera mientras usted mira el IDE.
- La versión propia de OpenAvalon de la página dibuja las ventanas, no la versión que nombra su proyecto.
- Para Windows Forms, la pestaña es la pantalla: cada formulario tiene en ella una barra de título, y puede moverlo, cambiarle el tamaño, maximizarlo y minimizarlo allí, pero no sacarlo. Arrastrar y soltar funciona dentro del programa, no desde ni hacia otras ventanas.

### Depurar un programa de WPF o Windows Forms {#debug-a-wpf-program}

Presione F5. El programa se abre en una ventana propia del navegador, para que pueda colocarlo junto al IDE. Los puntos de interrupción, las variables locales y la ejecución paso a paso funcionan como en un programa de consola, y la ventana del programa no acepta entrada mientras el programa está detenido. Mayús+F5 finaliza el programa y cierra su ventana.

**Depurar > Interrumpir** detiene un programa así solo cuando ocurre algo en su ventana, por ejemplo cuando hace clic en un botón.

En un proyecto de F# para WPF, un error del XAML solo está en la salida de la compilación. El panel **Lista de errores** solo dice que la compilación ha fallado.

## Abrir una carpeta de su computadora {#open-a-folder-of-your-computer}

1. Elija **Archivo > Abrir > Proyecto/solución** y después **Open a folder of this computer...**. También puede soltar la carpeta sobre la página.
2. El navegador pregunta si la página puede ver y cambiar los archivos. Permítalo.
3. La carpeta está ahora en `/folders`, con su propio nombre. Abra allí su proyecto.

Lo que guarda va a su disco, y lo que cambian allí otros programas llega a la página. Si un archivo cambió en ambos lados, OpenDevelop pregunta cuál conservar. Si elimina más de diez archivos, pregunta antes de eliminarlos del disco.

- `bin`, `obj`, `.git` y `node_modules` no se intercambian. Por eso [no hay Git](#git) en una carpeta así.
- Una carpeta puede tener hasta 20.000 archivos y 1 GB. Los archivos de más de 100 MB se omiten.
- En la siguiente visita, el navegador puede volver a pedir el permiso.

## Dónde están sus archivos {#where-your-files-are}

| Archivos | Dónde | Cuándo desaparecen |
|---|---|---|
| Una carpeta de su computadora que abrió | En su disco | Como con cualquier otro programa |
| Todo lo demás: proyectos nuevos, clones de repositorios, paquetes, configuración | En este navegador, en esta computadora, para esta dirección | Cuando elimina los datos del navegador de `ide.opendevelop.net`, o cierra una ventana privada |

**Borrar los datos del sitio elimina sus proyectos y clones, con todos los commits de los que no hizo push.** No se almacena nada en un servidor nuestro, así que nadie puede recuperarlos, y otro navegador u otra computadora no los muestran. Suba sus commits con `git push`, o copie el proyecto a su disco a tiempo. Para mover un proyecto del navegador a su disco, abra una carpeta de su computadora y copie el proyecto en el panel **Terminal**, por ejemplo con `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Use una sola pestaña. Una segunda dice que OpenDevelop está abierto en otra pestaña y no conserva sus cambios.

## Qué funciona {#what-works}

- Editar C# y Visual Basic con finalización y marcas de error. F# solo tiene colores.
- Compilar, ejecutar y depurar programas de consola en C#, Visual Basic y F#, con puntos de interrupción condicionales, ejecución paso a paso, pila de llamadas, variables y excepciones.
- Diseñar ventanas de WPF de proyectos que usan [OpenAvalon](../ui-framework/use-openavalon.md), y [ejecutar y depurar estos programas](#run-a-wpf-program) en C#, Visual Basic y F#. El diseñador no se probó con proyectos de F#.
- [Diseñar formularios de Windows Forms](#design-a-form) en C# y Visual Basic, y [ejecutar y depurar los programas](#run-a-wpf-program) en C#, Visual Basic y F#, en proyectos que usan OpenAvalon.
- [Clonar un repositorio de GitHub](#open-a-repository) y [usar Git](#git) en el IDE y en el panel **Terminal**.
- Restaurar paquetes NuGet de nuget.org. Otro origen de paquetes solo funciona si permite que las páginas web lo lean (CORS).
- Examinar ensamblados con el [descompilador](assemblies.md). Para obtener el código, haga clic con el botón derecho en la carpeta **Código fuente** del ensamblado y elija **Descargar código fuente (.zip)**. El archivo tiene todos los archivos de C#, pero no el archivo de proyecto ni los recursos, así que no puede compilarlo tal cual.
- Usar el panel **Terminal** con un pequeño conjunto de comandos, entre ellos `dotnet build` y `dotnet run`. Escriba `help` para ver los demás.

## Lo que tiene la versión de escritorio y falta en esta {#what-does-not-work}

- **Su programa:** los programas de ASP.NET Core no se ejecutan. Un programa no puede iniciar otros ni abrir sockets de red. No hay `dotnet publish`: para publicar un programa, use la versión de escritorio. Los archivos de C# sin proyecto no se ejecutan.
- **Depurador:** no hay Recarga activa, ni asociación, ni volcados de memoria, ni **Set Next Statement**, ni lambdas en las inspecciones, ni ejecución paso a paso en código sin símbolos, como el propio .NET.
- **Pruebas:** el panel **Pruebas unitarias** no las ejecuta.
- **Git:** el único servidor es [GitHub](#git), y no hay hooks, ni SSH, ni Git LFS.
- **Herramientas:** no hay Chat, ni C# y F# Interactive, ni herramientas de Android e iOS, ni servidores de lenguaje para otros lenguajes. No puede instalar complementos.
- **SDK:** la página tiene un SDK de .NET 11. No puede elegir otro.

## Archivos de proyecto que consultan el sistema {#msbuild}

Un proyecto puede tener condiciones para el sistema operativo y pasos que inician otros programas. En la versión web, MSBuild ve esto:

| Expresión | Valor |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, también con `'Linux'` u `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

El separador de directorios es `/`. No confíe aquí en `$(NETCoreSdkRuntimeIdentifier)`: su valor no dice nada sobre el navegador y puede cambiar.

Así que una condición como `'$(OS)' != 'Windows_NT'` es verdadera, pero no hay shell ni comandos del sistema. Una tarea `Exec`, u otra tarea que inicie un programa como Git o npm, falla con el error MSB6003, que dice que no se pudo ejecutar `sh`. Con `ContinueOnError="true"` es una advertencia y la compilación continúa.

Para omitir un paso así solo en la versión web, pregunte por el navegador:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

En el escritorio, el paso se ejecuta como antes. Comprobé los valores anteriores, esta condición y el error en el sitio público el 26 de diciembre de 2026, con el SDK de .NET 11.0.101, y la condición también en macOS, donde el paso se ejecuta.

## Ejecute solo código en el que confíe {#only-run-code-that-you-trust}

Un programa solo recibe los archivos de la solución abierta. Pero se ejecuta en la misma dirección que el IDE, y el código que contiene que use las funciones propias del navegador puede leer y cambiar todo lo que el navegador guarda para esa dirección: sus otros proyectos allí y la configuración. Así que examine un proyecto de otra persona antes de ejecutarlo, como haría en el escritorio. Consulte [Por qué OpenDevelop pregunta si confía en una carpeta](workspace-trust.md).

## Si se detiene {#if-it-stops}

- Cuando OpenDevelop se detiene por un error, la página vuelve a iniciarse sola. Si eso ocurre dos veces en tres minutos, ofrece **Start again** y **Start with nothing open**.
- Los archivos guardados se conservan. El texto que no había guardado también vuelve, incluso después de cerrar la pestaña. El texto que no se pudo recuperar está en una carpeta `/home/unsaved-` con la hora en el nombre.
- Cuando hay una versión nueva del sitio, la página lo indica. **Load it now** conserva sus archivos.

## Usar su propio servidor {#use-your-own-server}

Puede [poner la versión web en su propio servidor](web-server.md), por ejemplo para decidir usted cuándo cambia.

## Licencias y privacidad {#licenses-and-privacy}

Consulte las [licencias](https://ide.opendevelop.net/licenses/) de todo lo que envía la página. Git tiene una licencia propia, la GPL 2, y [su código fuente es público](https://github.com/lextudio/web-git) también. Consulte además la [página de privacidad](../privacy.md#opendevelop-in-the-browser).

## Qué se probó {#what-was-tried}

El 23 de diciembre de 2026 probé una compilación de desarrollo en Chrome en macOS: el ejemplo, la compilación, la ejecución y los puntos de interrupción en los tres lenguajes, una carpeta de la computadora, el descompilador, una actualización de paquete, los archivos guardados tras una recarga y la segunda pestaña. El 26 de diciembre de 2026 probé el sitio público en macOS, en un navegador basado en Chromium que forma parte de otro programa: el ejemplo de C# con un punto de interrupción y ejecución paso a paso, un proyecto de consola nuevo, comandos en el panel **Terminal** y un proyecto de WPF nuevo en C#. Cambié su ventana en el XAML, vi el cambio en el diseñador, ejecuté el programa y lo depuré con un punto de interrupción en el controlador de clic de un botón. Los archivos seguían allí después de una recarga. Ese navegador no puede abrir carpetas de la computadora y no abrió por sí solo la pestaña del programa, así que no probé esas dos cosas en el sitio público.

Los desarrolladores también ejecutaron y depuraron un programa de WPF en C# en el sitio público, en Ardia, otro navegador basado en Chromium. En F#, ejecutaron y depuraron un programa así en el sitio terminado antes de publicarlo. No depuraron ningún programa de WPF en Visual Basic. El resto de esta página procede del código fuente de la versión web y de sus desarrolladores, cuyas pruebas automáticas abarcan además el diseñador de WPF y la ejecución de un programa de WPF. No se probaron Edge, Windows ni Linux. El 27 de diciembre de 2026 probé la versión siguiente en el sitio público en el mismo navegador: un repositorio público abierto por su dirección, `git status`, `git log` y `git pull`, que en ese momento no necesitaban iniciar sesión, `dotnet build` y `dotnet run`, y un proyecto nuevo de Windows Forms en C#, que se compiló y mostró su formulario. Más tarde ese día se activó el inicio de sesión en GitHub, y vi que la página lo pedía. No inicié sesión.

Esa misma noche probé en el sitio público la versión con el diseñador de Windows Forms y con el propio Git: un proyecto nuevo de Windows Forms en C# y otro en Visual Basic, con un botón arrastrado desde el panel **Cuadro de herramientas**, y en Visual Basic su controlador de clic. En un repositorio nuevo en el navegador probé commits, un tag, `git stash` y `git rebase` en el panel **Terminal**, un commit en **Cambios de Git** y **Git Workbench**. No he probado `git push`, los submódulos, las imágenes en un formulario, los controles del proyecto en un formulario, la depuración de un programa de Windows Forms, la descarga del código descompilado ni un inicio de sesión completo: esas partes siguen el código fuente y las pruebas de los desarrolladores. Ellos probaron el inicio de sesión y el push solo con un GitHub simulado.

Los tamaños de pantalla proceden de una prueba de los desarrolladores del 28 de diciembre de 2026: un proyecto de WPF nuevo con todos los paneles abiertos, en el sitio público en Ardia. El diseñador de Windows Forms y un archivo de C# por sí solo no se probaron en distintos tamaños.
