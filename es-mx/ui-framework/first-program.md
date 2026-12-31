# Su primer programa de OpenAvalon {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Esta página crea una ventana pequeña y la ejecuta. Los pasos son los mismos en Windows, macOS y Linux.

Necesita OpenDevelop 6.0.0 o posterior y el SDK de .NET 10 o uno más reciente; consulte [Instalar OpenDevelop](../manual/installation.md). Los paquetes proceden de nuget.org, así que no hay nada más que configurar. [OpenAvalon](openavalon.md) explica qué es el marco.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Su primer programa WPF](../manual/walkthroughs/first-wpf-program.md), [Mostrar datos en una ventana WPF](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Crear el proyecto {#create-the-project}

1. Elija **Archivo > Nuevo > Solución**.
2. Escriba `openavalon` en el cuadro de búsqueda y seleccione la **WPF Application** de C# de OpenAvalon.
3. Escriba el nombre de proyecto `HelloWpf` y elija una ubicación.
4. Establezca la opción **Framework** en la versión de .NET que tenga.
5. Elija **Crear**.

## Usar en su lugar un proyecto de WPF de Microsoft {#switch-to-librewpf}

La otra plantilla **WPF Application** crea un proyecto para WPF de Microsoft, que solo se ejecuta en Windows. Una línea lo cambia: haga clic con el botón derecho en el proyecto en el panel **Proyectos**, elija **Editar archivo de proyecto** y cambie la primera línea de `<Project Sdk="Microsoft.NET.Sdk">` a:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

El número que va después de la barra es la versión. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) enumera las más recientes. [Migrar un programa](migrating.md) tiene más información sobre esto.

## Agregar texto {#add-some-text}

Abra `MainWindow.xaml` y sustituya sus últimas líneas, a partir de `Title`, por estas:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Compilar y ejecutar {#build-and-run}

1. Elija **Compilar > Compilar solución**. La primera compilación descarga los paquetes, lo que puede tardar unos minutos.
2. Seleccione la pestaña **Diseño** de `MainWindow.xaml`. Muestra la ventana con su texto:

   ![La vista de diseño muestra la ventana con su texto](../../ui-framework/images/first-program.png)

3. Elija **Depurar > Ejecutar sin depurador**. Se abre la ventana.

Hasta la primera compilación, el editor puede marcar como errores tipos de WPF y otros nombres. La compilación descarga los paquetes y crea el código que falta, y entonces las marcas desaparecen.

## Siguientes pasos {#next-steps}

- [Migre un programa que ya tenga](migrating.md).
- [Editar código](../manual/editor.md) y [Depuración](../manual/debugging.md) funcionan como en cualquier otro proyecto.

Probé un proyecto de esta plantilla en una versión de prueba de 6.0.0 en macOS con Apple silicon y .NET 11, mediante la automatización del IDE: se abrió en el diseñador y se inició. Creé el proyecto en la línea de comandos, no en el cuadro de diálogo. Con OpenAvalon 12.0.0-preview.242 solo lo compilé en macOS. En Windows, un proyecto nuevo se compiló y se inició con 12.0.0-preview.225. No probé Linux.
