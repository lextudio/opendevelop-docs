# Visual Basic y F# con WPF y Windows Forms

Un programa de WPF o Windows Forms puede escribirse también en Visual Basic o F#, y con [OpenAvalon](../ui-framework/openavalon.md) se ejecuta en Windows, macOS y Linux. Esta página indica qué funciona en cada lenguaje. Para todo lo demás sobre F#, consulte [Proyectos de F#](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir los pasos en el IDE, use una guía paso a paso: [Su primer programa WPF](walkthroughs/first-wpf-program.md), [Su primer programa de Windows Forms](walkthroughs/first-windows-forms-program.md), [Aprender Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Plantillas {#templates}

| Plantilla | Nombre corto | Lenguajes |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application y las bibliotecas de WPF del SDK de .NET, para WPF de Microsoft | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App y las bibliotecas del SDK de .NET, para Windows Forms de Microsoft | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Elija **Archivo > Nuevo > Solución** y escriba `openavalon` en el cuadro de búsqueda para encontrar las dos primeras. El propio SDK de .NET no tiene plantilla de F# para ninguna de las dos.

Un proyecto de Visual Basic creado a partir de una plantilla del SDK de .NET necesita un cambio, la primera línea del archivo de proyecto:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Migrar un programa](../ui-framework/migrating.md) tiene más información sobre esto.

## El diseñador {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Funciona, eventos incluidos | Funciona, eventos incluidos |
| F# | Funciona, eventos incluidos | No disponible. Escriba el formulario en código |

En una ventana de Visual Basic se agregó un botón nuevo al XAML, y el paso del evento escribió allí `Click="okButton_Click"` y este método en `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

En un formulario de Visual Basic, el diseñador escribió el botón, su texto y su evento en `Form1.Designer.vb`, y el método vacío en `Form1.vb`. [Diseñadores visuales](designers.md#edit-a-window-or-a-form) tiene los pasos.

## Eventos en una ventana de F# {#events-in-an-f-window}

F# no tiene clases parciales. La compilación crea la clase `MainWindow` completa a partir de `MainWindow.xaml`, así que los métodos de evento van en una clase que hereda de ella:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Inicie el programa con esta clase, no con `MainWindow`. Cada elemento con `x:Name` es un campo de la ventana, así que también puede asociar un evento en código: `window.okButton.Click.Add(fun _ -> ...)`.

El paso del evento del diseñador agrega el método a la clase que hereda de la ventana, y escribe `Click="okButton_Click"` en el XAML. Un solo **Deshacer** revierte ambas cosas. El método nuevo todavía no hace nada:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

La plantilla **OpenAvalon WPF Application** tiene esta clase. Es `MainWindowCode` en `MainWindow.fs`, y `Program.fs` inicia el programa con ella. Un proyecto que haya creado antes no tiene esa clase. El diseñador deja entonces el XAML como está, y un mensaje muestra la línea que hay que agregar. Escriba la clase, inicie el programa con ella y elija de nuevo el evento.

También puede [escribir el nombre del método](designers.md#event-names) en la lista de eventos. El diseñador agrega entonces del mismo modo un método con ese nombre.

Sin el método, el programa se sigue compilando, pero se detiene al iniciarse con "Method 'MainWindow.okButton_Click' not found". A partir de OpenAvalon 12.0.0-preview.225, la compilación le avisa. La advertencia `LWXSG1004` nombra la línea del XAML, el método y la clase que lo necesita. La vi en un proyecto de la plantilla nueva, y desapareció cuando agregué el método. En una versión de prueba de 6.0.0 en macOS, el diseñador agregó además el método a `MainWindowCode`, y el programa se compiló y se inició.

## Compilar con OpenAvalon {#building-with-librewpf-and-librewinforms}

Estos proyectos se compilan en macOS con Apple silicon, .NET 11 y `OpenAvalon.Sdk` 12.0.0-preview.242. Con 12.0.0-preview.220 además los inicié, y siguieron en ejecución durante doce segundos:

| Proyecto | Lenguaje |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` con la primera línea cambiada | Visual Basic |
| `winforms` con la primera línea cambiada | Visual Basic |

Probé el diseñador y los eventos de una ventana de F# en versiones de prueba de 6.0.0, mediante la automatización del IDE. No probé Windows, Linux ni proyectos que usan WPF de Microsoft o Windows Forms de Microsoft, que solo se ejecutan en Windows.
