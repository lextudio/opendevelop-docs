# Compilar

## Comandos de compilación {#build-commands}

| Para hacer esto | Comando | Método abreviado |
|---|---|---|
| Compilar lo que ha cambiado | **Compilar > Compilar solución** | Ctrl+Shift+B (Cmd+Shift+B en macOS) |
| Volver a compilar todo | **Compilar > Recompilar solución** | Alt+F8 (Option+F8 en macOS) |
| Eliminar la salida de la compilación | **Compilar > Limpiar solución** | |
| Detener una compilación en curso | **Compilar > Abortar compilación** | |

**Abortar compilación** finaliza `dotnet build` y todo lo que haya iniciado. No he probado el comando para esta página.

Cuando hay un proyecto seleccionado, el menú **Compilar** tiene además comandos solo para ese proyecto: Ctrl+B (Cmd+B en macOS) lo compila y Alt+F9 (Option+F9 en macOS) lo vuelve a compilar.

La compilación usa el MSBuild del SDK de .NET seleccionado en **Herramientas > Opciones > General > .NET SDK**. Si un proyecto tiene como destino una versión de .NET que este SDK no admite, seleccione otro. En Windows, puede compilar en su lugar con el MSBuild de Visual Studio; consulte [Build Tools en Windows](installation.md#build-tools).

## Configuraciones {#configurations}

Una solución suele tener una configuración Debug, que es la mejor para encontrar errores, y una configuración Release, que está optimizada. Elija una en **Compilar > Establecer configuración** y la plataforma en **Compilar > Establecer plataforma**. Para agregarlas o cambiarlas, elija **Compilar > Editar configuraciones/plataformas**.

## Errores y salida {#errors-and-output}

El panel **Lista de errores** enumera errores, advertencias y mensajes. Haga doble clic en una entrada para ir al código. El panel **Salida** tiene el texto completo de la compilación; elija la categoría **Compilación** si muestra otra cosa. Si un panel no está visible, ábralo con **Ver > Lista de errores** o **Ver > Salida**.

![El panel Lista de errores muestra un error en Program.cs](../../manual/images/error-list.png)

## Paquetes {#packages}

**Proyecto > Administrar paquetes** busca, instala, actualiza y quita paquetes NuGet. También muestra qué paquetes están en desuso o tienen vulnerabilidades conocidas. **Proyecto > Restaurar paquetes** descarga los paquetes a los que ya hace referencia el proyecto; la compilación también lo hace cuando es necesario.

El origen de los paquetes se establece en **Herramientas > Opciones > Administración de paquetes > Orígenes de paquetes**. Consulte [Paquetes NuGet](packages.md) para ver los pasos.

## Opciones de compilación {#build-options}

**Herramientas > Opciones > General > Proyectos y soluciones** establece

- cuántos proyectos se compilan a la vez;
- cuánto detalle escribe la compilación en el panel **Salida**;
- qué se compila antes de iniciar un programa;
- si la compilación se detiene después del primer proyecto que falle.

Una solución puede contener proyectos que OpenDevelop no pudo cargar. El final de la salida de la compilación los nombra, porque no se compilaron.

### Opciones de un proyecto {#project-options}

Las opciones de un solo proyecto están en **Proyecto > Opciones del proyecto**. Dos de sus páginas:

- **Compilación**, para C# y F#: las opciones del compilador, como los símbolos condicionales y la optimización. Para F#, además las llamadas de cola, la versión del lenguaje, los tipos de referencia que aceptan valores NULL y otras marcas.
- **Información del ensamblado**, para C#: el título, la empresa, el copyright, las versiones y los demás datos del archivo del programa. Si el proyecto guarda estos valores en su código fuente, la página lo indica y no cambia nada.

Todas las páginas muestran los valores que la compilación usa realmente, también los de `Directory.Build.props`. Al guardar solo se escribe lo que ha cambiado. Todavía no he probado estas páginas.

## Si una compilación no se inicia {#if-a-build-does-not-start}

Una solución en Modo restringido no se puede compilar. Elija **Herramientas > Confianza del área de trabajo** si quiere confiar en su carpeta.
