# Varios proyectos en una solución

Un programa real suele ser más de un proyecto: una aplicación y una biblioteca de clases que usa. Esta página crea exactamente eso y lo ejecuta. Para los demás comandos del panel **Proyectos**, consulte [Proyectos y soluciones](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Trabajar con varios proyectos](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Empezar con la aplicación {#start-with-the-app}

Cree una **Console App** llamada `App` como en [Su primer proyecto](first-project.md). Su solución es `App.slnx`.

## Agregar una biblioteca de clases {#add-a-class-library}

Haga clic con el botón derecho en la solución en el panel **Proyectos** y elija **Agregar > Nuevo proyecto...** para agregar un segundo proyecto, por ejemplo una **Class Library** llamada `Lib`. **Agregar > Proyecto existente...** agrega un proyecto que ya está en el disco. Para esta página, la biblioteca se creó fuera del IDE y se agregó a `App.slnx`; no se ejecutó el paso **Nuevo proyecto**.

Dé una clase a la biblioteca:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

La biblioteca debe tener como destino la misma versión de .NET que la aplicación, o una anterior. Si tiene como destino una más reciente, la compilación se detiene con `NU1201: Project Lib is not compatible with net10.0`. Cambie `TargetFramework` en el archivo de proyecto de la biblioteca a la versión de la aplicación. La plantilla de aplicación de consola ofrece .NET 10 si está instalado su runtime, y la plantilla Class Library puede ofrecer .NET 11, así que compruébelo.

## Agregar la referencia {#add-the-reference}

1. Haga clic con el botón derecho en el proyecto `App` y elija **Agregar referencia**, o selecciónelo y elija **Proyecto > Agregar referencia**.
2. En la ventana **Add Reference - App**, la pestaña **Proyectos** enumera los demás proyectos de la solución. Seleccione la casilla de `Lib`.
3. Elija **Agregar**.

`App.csproj` tiene ahora una línea `<ProjectReference Include="../Lib/Lib.csproj" />`. La pestaña **Examinar** agrega en su lugar un ensamblado del disco. Si la solución no tiene ningún otro proyecto, la pestaña **Proyectos** lo indica.

## Usarla y ejecutar {#use-it-and-run}

Sustituya el código de `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Elija **Compilar > Compilar solución**. La compilación crea primero `Lib` y después `App`, porque `App` hace referencia a ella. Ejecute `App` con **Depurar > Ejecutar sin depurador**. El programa imprime `Hello, OpenDevelop!`.

## Qué proyecto se inicia {#which-project-starts}

Ejecutar y depurar inician el proyecto de inicio, aquí `App`. Una biblioteca no se puede iniciar. Para cambiar el proyecto de inicio, o para iniciar varios programas a la vez, consulte [El proyecto de inicio](projects.md#the-startup-project).
