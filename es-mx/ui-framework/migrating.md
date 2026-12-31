# Migrar un programa de WPF o Windows Forms

Para muchos programas, la migración a [OpenAvalon](openavalon.md) es una línea del archivo de proyecto. Esta página la realiza en OpenDevelop con dos ejemplos pequeños. Las imágenes son de macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Ejecutar un programa WPF o Windows Forms en todos los sistemas](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Antes de empezar {#before-you-start}

- Use OpenDevelop 6.0.0 o posterior.
- Confirme (commit) su trabajo, para poder volver atrás.
- El archivo de proyecto debe tener el estilo SDK: su primera línea nombra un `Sdk`. [Convierta primero un proyecto antiguo](../manual/projects.md#sdk-style) en Windows.
- El proyecto debe tener como destino .NET 10 o .NET 11. Si su destino es .NET Framework o un .NET más antiguo, actualícelo primero en Windows y compruebe que sigue funcionando.
- Busque las partes que figuran en [Lo que necesita más trabajo](#what-needs-more-work).

## WPF {#wpf}

El ejemplo es [TipCalculator](../../ui-framework/samples/TipCalculator), una ventana con un cuadro de texto, un control deslizante y enlace de datos.

### 1. Abra el proyecto {#1-open-the-project}

Elija **Archivo > Abrir > Proyecto/solución** y seleccione `TipCalculator.csproj`. En macOS y Linux, la vista de diseño de `MainWindow.xaml` dice que no puede mostrar un proyecto para WPF de Microsoft:

![La vista de diseño dice que el proyecto usa WPF de Microsoft, que solo se ejecuta en Windows](../../ui-framework/images/wpf-before.png)

Allí, **Compilar > Compilar solución** también falla. El panel **Lista de errores** dice que un proyecto cuyo destino es Windows no se puede compilar en este sistema operativo. En Windows funcionan ambas cosas.

### 2. Cambie el SDK {#2-change-the-sdk}

Haga clic con el botón derecho en el proyecto en el panel **Proyectos** y elija **Editar archivo de proyecto**. Cambie la primera línea y nada más:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Guarde el archivo. OpenDevelop vuelve a cargar el proyecto.

![El archivo de proyecto con la nueva primera línea, y debajo los errores de la última compilación](../../ui-framework/images/wpf-project-file.png)

La plataforma de destino sigue siendo `net10.0-windows`, y `UseWPF` también se mantiene. El programa sigue ejecutándose en todos los sistemas.

### 3. Compile y mire la ventana {#3-build-and-look-at-the-window}

Elija **Compilar > Compilar solución**. La primera compilación descarga OpenAvalon. La vista de diseño de `MainWindow.xaml` muestra entonces la ventana, y la línea de debajo nombra OpenAvalon:

![La vista de diseño muestra la ventana de la calculadora de propinas](../../ui-framework/images/wpf-after.png)

### 4. Ejecútelo {#4-run-it}

Elija **Depurar > Ejecutar sin depurador**. Los archivos XAML y C# siguen siendo los mismos que antes.

## Windows Forms {#windows-forms}

El ejemplo es [Notes](../../ui-framework/samples/Notes), un formulario con un cuadro de texto, un botón y una lista. Los pasos son los mismos, y es la misma línea:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` y la plataforma de destino se quedan como están.

Después de compilar, la vista de diseño muestra el formulario:

![La vista de diseño muestra el formulario del programa de notas](../../ui-framework/images/winforms-after.png)

## Soluciones con varios proyectos {#solutions-with-several-projects}

Escriba la versión una sola vez, en un archivo `global.json` de la carpeta de la solución:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Los proyectos usan entonces `Sdk="OpenAvalon.Sdk"` sin versión. Si ya tiene un `global.json`, agréguele la parte `msbuild-sdks`. Cambie todos los proyectos que usen WPF o Windows Forms. Los proyectos que no usen ninguno se quedan como están.

## Si el editor sigue mostrando errores {#if-the-editor-still-shows-errors}

Compile la solución. El editor puede marcar como errores los tipos del nuevo SDK, y otros nombres, hasta que una compilación haya descargado los paquetes y creado el código que falta.

## Lo que necesita más trabajo {#what-needs-more-work}

Un programa que se compila no está terminado. Estas partes dependen de Windows, así que revíselas una a una:

| Su programa usa | Qué esperar |
|---|---|
| Funciones de Windows mediante `DllImport`, identificadores de ventana (`HWND`) o COM | No existen en macOS ni Linux. Sustitúyalas, o llámelas solo en Windows. |
| `D3DImage`, Direct3D o controles nativos dentro de una ventana | No son portables. Planifique un reemplazo. |
| Impresión en un programa de WPF | Usa CUPS en macOS y Linux. Pruébela con sus propios documentos. |
| Impresión en un programa de Windows Forms | Solo funciona en Windows. A partir de 12.0.0-preview.225, la vista previa de impresión se abre también en macOS y Linux, pero allí falla su botón **Print**. |
| `NotifyIcon`, un icono en el área de notificación | El programa se ejecuta en macOS y Linux, pero allí no aparece ningún icono. No haga de él la única forma de abrir o cerrar una ventana. |
| `RenderTargetBitmap`, por ejemplo para guardar una ventana como imagen | Funcionó en un programa pequeño en macOS. Pruébelo en los demás sistemas. |
| Lectores de pantalla y otras herramientas de accesibilidad | Parcial en Windows y macOS, y nada en Linux todavía. |
| Bibliotecas de otras empresas | Muchas funcionan sin cambios. Pruebe cada una, sobre todo si llama a Windows. |
| Rutas de archivo | Use `Path.Combine`. Los nombres de archivo distinguen mayúsculas y minúsculas en la mayoría de los sistemas Linux. |

[Lo que ofrece OpenAvalon](openavalon.md#what-openavalon-provides) indica el estado de cada parte.

Después pruebe el programa en todos los sistemas que quiera admitir.

Si algo funciona con la versión de Microsoft y no aquí, [abra una incidencia](README.md#getting-help) con un programa pequeño que lo muestre.

Probé ambos ejemplos en una versión de prueba de 6.0.0 en macOS con Apple silicon, mediante la automatización del IDE: con .NET 11 se compilaron, se abrieron en el diseñador y se iniciaron. Con .NET 10 se compilaron y se iniciaron. Eso fue con 12.0.0-preview.220. Con 12.0.0-preview.242 solo los compilé. No probé Windows ni Linux.
