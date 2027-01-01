# Solución de problemas

Busque el síntoma y siga el vínculo. Cada entrada describe algo que ocurre en OpenDevelop tal como es hoy.

## La compilación no se inicia o falla de inmediato {#the-build-does-not-start-or-it-fails-at-once}

- **La solución está en modo restringido.** Una solución en la que OpenDevelop no confía se puede leer y editar, pero no compilar, ejecutar, depurar ni probar. Elija **Herramientas > Confianza del área de trabajo** para confiar en su carpeta. Consulte [Su primer proyecto](first-project.md#open-a-project-you-already-have).
- **El proyecto necesita un .NET más reciente.** La compilación usa el SDK seleccionado en **Herramientas > Opciones > General > .NET SDK**. Si el proyecto tiene como destino una versión de .NET que ese SDK no admite, seleccione otro SDK, o elija **Agregar ruta personalizada** para usar uno que esté en una carpeta. Consulte [Instalar OpenDevelop](installation.md#choose-the-net-sdk) y [Compilar](building.md).
- **El archivo de proyecto es antiguo.** OpenDevelop solo admite proyectos de estilo SDK. Consulte [cómo reconocer y convertir un proyecto antiguo](projects.md#sdk-style).

## La compilación se detiene con MSB3086 y al.exe {#al-exe}

En Windows, con el [MSBuild de Visual Studio](installation.md#build-tools), un proyecto con recursos en un segundo idioma, como `Strings.de.resx`, puede detenerse con `MSB3086: Task could not find al.exe`. La herramienta `al.exe` forma parte de las herramientas del SDK de .NET Framework. Lo mismo ocurre con MSBuild fuera de OpenDevelop. Haga una de estas cosas:

- Instale las herramientas del SDK de .NET Framework con Visual Studio Installer.
- Agregue esto al archivo de proyecto. El SDK de .NET escribe entonces esos archivos por sí mismo, sin `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## La primera compilación tarda mucho {#the-first-build-takes-a-long-time}

La primera compilación de un proyecto descarga sus paquetes NuGet, lo que puede tardar unos minutos. Un proyecto que usa OpenAvalon también lo descarga. Las compilaciones posteriores son rápidas. Consulte [Compilar](building.md#packages).

## El editor marca errores que la compilación no tiene {#the-editor-marks-errors-that-the-build-does-not-have}

Antes de la primera compilación, el editor puede marcar tipos y otros nombres que todavía no encuentra. La compilación descarga los paquetes y crea el código que falta, y entonces las marcas desaparecen. Compile la solución. Consulte [Su primer programa con OpenAvalon](../ui-framework/first-program.md).

## La vista de diseño está vacía o dice que no puede dibujar {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Un programa que nunca se compiló no tiene nada que mostrar.** Compile primero la solución. Consulte [Diseñadores visuales](designers.md).
- **En macOS y Linux, no se puede dibujar un programa que usa WPF de Microsoft.** La vista de diseño lo indica. Cambie el proyecto a OpenAvalon. Consulte [Migrar un programa de WPF o Windows Forms](../ui-framework/migrating.md).
- **El proyecto usa un OpenAvalon más reciente que el IDE.** La vista de diseño le pide entonces que actualice OpenDevelop. Compilar y ejecutar el programa sigue funcionando. Consulte [Actualizaciones](installation.md#updates).
- **Un formulario de Windows Forms muestra recuadros en lugar de sus controles.** En una computadora lenta, el primer formulario que abre después de iniciar el IDE puede quedarse como un esquema de líneas, en un proyecto que usa OpenAvalon. El diseño dibuja el formulario por sí solo cuando su imagen está lista. Su código no se ve afectado.

## Un cuadro de mensaje se queda en la pantalla en Linux {#message-box-stays}

Con X11, un cuadro de mensaje sobre un diálogo puede seguir visible después de elegir **Aceptar**, hasta que se abra la siguiente ventana. Ya no hace nada y no se pierde nada. Es una limitación conocida de OpenDevelop 6.0.1.

## Las ventanas parpadean o se quedan en negro en Linux con Wayland {#wayland}

A partir de la versión 6.0.1, las ventanas se muestran de una manera nueva en Wayland, probada solo en GNOME con los controladores Mesa. Si las ventanas parpadean, se quedan en negro o dejan de actualizarse, inicie OpenDevelop así e [infórmenos](https://github.com/lextudio/OpenDevelop/issues) su controlador y su escritorio:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Con Wayland, el botón **Árbol visual dinámico** del distintivo de recarga activa no trae OpenDevelop al frente. Cambie usted a su ventana.

## Un menú o una tecla se comporta de forma extraña en GNOME {#gnome}

- Un menú abierto permanece abierto después de hacer clic en el escritorio. Presione Escape para cerrarlo.
- GNOME usa Ctrl+Alt+F10 para sí mismo. Para **Forzar ejecución hasta el cursor**, elija otra tecla en **Herramientas > Opciones > General > Teclado**.

## El panel Pruebas unitarias no muestra pruebas o no puede ejecutarlas {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

El panel solo ejecuta pruebas mediante Microsoft.Testing.Platform. Un proyecto creado a partir de la plantilla de xUnit, MSTest o NUnit de .NET 10 usa el ejecutor VSTest, más antiguo. Consulte [Usar Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## El programa nunca se detiene en un punto de interrupción {#a-breakpoint-is-never-hit}

Compile la configuración Debug, y compile de nuevo si el código cambió desde la última compilación. Consulte [Depuración](debugging.md#if-a-breakpoint-is-not-hit).

## No hay sugerencias, o no hay colores, en un archivo {#no-suggestions-or-no-colors-in-a-file}

El lenguaje de un archivo se reconoce por su extensión. Compruebe eso primero. Una solución en modo restringido solo tiene colores básicos. Consulte [Fuentes, colores y temas](appearance.md) e [IntelliSense de HTML](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Si el problema continúa {#still-stuck}

Abra un issue en [GitHub](https://github.com/lextudio/OpenDevelop/issues). Indique qué versión usa, según **Ayuda > Acerca de**, qué sistema operativo y qué hizo. Las preguntas y las ideas también son bienvenidas ahí.
