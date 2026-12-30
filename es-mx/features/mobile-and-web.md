---
title: 'OpenDevelop en el navegador, en tabletas Android y en el iPad'
description: Pruebe el IDE gratuito OpenDevelop en Chrome o Edge, sin instalar nada. Las versiones para tabletas Android y iPad estarán disponibles próximamente. Qué puede hacer cada una y qué no incluye.
---

# En el navegador, en tabletas Android y en el iPad {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop también funciona **en una página web**: [ide.opendevelop.net](https://ide.opendevelop.net/) ofrece una vista previa de la próxima versión. Las versiones para **tabletas Android** y para el **iPad** estarán disponibles próximamente. Todas son el IDE real y no una copia reducida: el mismo entorno de trabajo, el mismo editor y el mismo servicio de C# que en el escritorio, dibujados por [OpenAvalon](/openavalon/).

::: info Las versiones para Android y iPad aún no están disponibles
Hoy no se pueden descargar y todavía no hay fecha. Esta página describe lo que hacen las compilaciones de desarrollo. Puede cambiar antes de la primera versión publicada.
:::

## De un vistazo {#at-a-glance}

| | Escritorio | Navegador | Tableta Android | iPad |
|---|---|---|---|---|
| Estado | Publicado: [instálelo](../manual/installation.md) | Vista previa: [ábrala](https://ide.opendevelop.net/) | Próximamente | Próximamente |
| Necesita | Windows, macOS en Apple silicon o Ubuntu, con .NET 11 | Chrome o Edge en una computadora | Una tableta ARM64 con Android 11 o posterior | iPadOS 17 o posterior |
| Editar C# con finalización de código y marcas de error | Sí, también Visual Basic | Sí, también Visual Basic | Sí | Sí |
| Compilar y restaurar paquetes NuGet | Sí | Sí | Sí | Sí |
| Diseñador de WPF | Sí | Sí | Sí | No |
| Diseñador de Windows Forms | Sí | Sí | No | No |
| Ejecutar y depurar programas de consola, WPF y Windows Forms | Sí | Sí | Sí | Sí |
| Ejecutar y depurar programas de ASP.NET Core | [Sí](../../manual/web-projects.md) | No | Sí | Sí |
| Hot Reload | [Sí](../manual/debugging.md#change-code-while-it-runs) | No | No | No |
| Pruebas unitarias | [Sí](../../manual/unit-testing.md) | No | xUnit.net v3 y MSTest | No |
| Publicar un programa | [Sí](../../manual/publishing.md) | No | Sin probar | Sin probar |
| Git | Sí, con el Git de su computadora y cualquier servidor | Sí, el propio Git, con repositorios de GitHub | Sí, el propio Git | Sí, un Git que forma parte de la aplicación |
| Chat con agentes de programación | [Sí](../../manual/chat.md) | No | No | No |
| Terminal | Sí, con el shell de su sistema | Sí, con un conjunto pequeño de comandos | Sí, con el shell de Android | Sí, con un conjunto pequeño de comandos |

## En el navegador {#in-the-browser}

Abra [ide.opendevelop.net](https://ide.opendevelop.net/) y ahí está el IDE. No hay nada que instalar, ni siquiera .NET: la página incluye un SDK de .NET.

- **Pruebe una idea en cualquier momento** en un proyecto nuevo: un programa de consola, una ventana de WPF, un formulario de Windows Forms o una biblioteca, en C#, Visual Basic o F#. No necesita [iniciar sesión ni preparar nada](../../manual/web.md#make-a-project).
- **Aprenda C# sin preparar una computadora.** Los principiantes pueden [escribir, ejecutar y depurar un primer programa](../../manual/web.md#learn-csharp) sin Visual Studio, sin Visual Studio Code y sin un SDK de .NET.
- **Es de código abierto,** como todo OpenDevelop, con la licencia MIT. Cualquiera puede obtener [el código](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), modificarlo y ejecutar una copia.
- **Funciona en la página, no en un servidor.** El IDE, los compiladores y su programa son WebAssembly en el espacio aislado de Chrome o Edge. El servidor envía archivos y pasa las solicitudes de Git a GitHub cuando usa Git. [No almacena nada](../../manual/web.md#open-source). Los paquetes NuGet llegan directamente de nuget.org.
- **Está hecho para todo el trabajo con un programa:** crear, editar, diseñar, compilar, ejecutar y depurar.
- **Abra un repositorio de GitHub por su dirección:** `https://ide.opendevelop.net/open/<owner>/<repository>` lo clona y abre su solución. Haga commit de sus cambios y envíelos (push) con Git. Git necesita [iniciar sesión en GitHub](../../manual/web.md#github-sign-in); todo lo demás funciona sin hacerlo.
- **Compile, ejecute y depure programas de consola** en C#, Visual Basic y F#. Funcionan los puntos de interrupción con condiciones, la ejecución paso a paso, la pila de llamadas, las variables y las excepciones.
- **Abra una carpeta de su computadora.** Los cambios van en ambos sentidos. Los archivos que no guarde en una carpeta así permanecen en el navegador, también después de cerrar la página, hasta que borre los datos del sitio.
- **Diseñe ventanas de WPF y formularios de Windows Forms** de proyectos que usan [OpenAvalon](/openavalon/), y ejecute y depure el programa en una pestaña o ventana propia.

Lo que no incluye: Chat, Hot Reload, `dotnet publish` y la ejecución de programas de ASP.NET Core. Los archivos de F# tienen colores, pero no finalización de código. Firefox y Safari no son compatibles. La primera visita es una descarga grande, y el SDK se descarga después, al abrir un proyecto; el navegador conserva ambos para la próxima visita.

[OpenDevelop en el navegador](../../manual/web.md), en el manual, explica cómo empezar, qué proyectos puede ejecutar y dónde están sus archivos. Para decidir usted cuándo cambia, [ponga la versión web en su propio servidor](../../manual/web-server.md).

## En una tableta Android {#on-an-android-tablet}

- **Edite y compile** proyectos de C# en la propia tableta, con paquetes NuGet. La compilación no necesita ninguna computadora ni servidor.
- **Diseñe ventanas de WPF** de forma táctil: arrastre un control desde el cuadro de herramientas, muévalo y cambie sus propiedades.
- **Ejecute y depure** programas de consola, WPF, Windows Forms y ASP.NET Core, y pruebas unitarias de xUnit.net v3 y MSTest. Un programa con ventanas cubre el IDE mientras se ejecuta.
- **Use el propio Git**, en el IDE y en el terminal.
- **Use el terminal**, con una fila de teclas como Esc, Tab y Ctrl, que faltan en el teclado en pantalla.

No incluye el diseñador de Windows Forms, los proyectos de F#, Hot Reload, Chat ni C# y F# Interactive.

Esto trata del IDE en una tableta. Para crear aplicaciones **para** Android con el IDE de escritorio, consulte [Aplicaciones para Android e iOS](../../features/mobile.md).

## En el iPad {#on-the-ipad}

- **Edite, compile y ejecute** programas de consola, WPF, Windows Forms y ASP.NET Core en el propio iPad. Los paquetes NuGet funcionan, y la compilación no necesita ninguna computadora ni servidor.
- **Depúrelos** con puntos de interrupción, ejecución paso a paso, la pila de llamadas y las variables. Un programa con ventanas se abre en una ventana propia junto al IDE.
- **Use Git** en el IDE y en el terminal. Forma parte de la aplicación.
- **Abra carpetas de la aplicación Archivos** y modifique allí los archivos.
- **Edite XAML** con finalización de código.

En un iPad, todo tiene que ejecutarse en una sola aplicación. Por eso no hay diseñadores, proyectos de F#, pruebas unitarias, Hot Reload ni Chat, y no se pueden instalar complementos.

## Qué se probó {#what-was-tried}

Las compilaciones de desarrollo para Android se ejecutaron en un emulador, todavía no en una tableta real, y las del iPad, en un solo iPad con iPadOS 17. Estos son los resultados de los desarrolladores; yo no usé esas dos versiones para esta página. Probé el sitio público de la versión web en una Mac con Apple silicon, en un navegador basado en Chromium: compilé, ejecuté y depuré programas de consola y WPF en C#, y diseñé un formulario en C# y otro en Visual Basic.
