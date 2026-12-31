# Agregar DevFlow a su aplicación

Esta página agrega el agente a un programa de [OpenAvalon](../ui-framework/openavalon.md) y lo llama. El programa es el ejemplo TipCalculator de [Migrar un programa](../ui-framework/migrating.md). Los pasos para otros marcos de interfaz de usuario difieren en el paquete y en una línea de código; consulte el final de esta página.

## Agregar el paquete {#add-the-package}

En la carpeta del proyecto:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Para esta página, el comando agregó la versión 0.4.1.

## Iniciar el agente {#start-the-agent}

Registre el agente cuando se inicie la aplicación. En `App.xaml.cs`:

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Wpf;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

public partial class App : Application
{
    protected override void OnStartup(StartupEventArgs e)
    {
        base.OnStartup(e);
        this.AddWpfDevFlowAgent(new AgentOptions { Port = 9500 });
    }
}
```

`AgentOptions` está en el espacio de nombres `Microsoft.Maui.DevFlow.Agent.Core`, que el paquete del agente toma del proyecto DevFlow original. Sin opciones, el agente escucha en el puerto 9223, el valor predeterminado en el código fuente del agente. Mantenga el registro en código exclusivo de depuración si no quiere el servidor en una compilación de versión (release).

## Ejecutarlo y consultar {#run-it-and-ask}

Compile y ejecute el programa y, después, en otro shell:

```bash
curl http://localhost:9500/api/v1/agent/status
```

La respuesta es un documento JSON que indica el marco, la versión, el puerto y las capacidades. Para este programa indicó `"framework": "wpf"`, `"port": 9500` y `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

El árbol enumera las ventanas y, debajo de ellas, los controles con un `id`, un `type`, el texto y los límites. Para el ejemplo mostró `MainWindow` con sus controles `TextBlock`, `TextBox` y `Button`. Use el `id` de un control en las solicitudes posteriores.

## Ofrecer sus propias acciones {#offer-your-own-actions}

Una **acción** es un método estático que usted marca con `[DevFlowAction]`. El agente lo encuentra y lo muestra en la lista. Colóquelo en una clase con `[DevFlowUIThread]` para que la llamada se ejecute en el subproceso de la interfaz de usuario:

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Core;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

[DevFlowUIThread]
public static class TipActions
{
    [DevFlowAction("tip.title", Description = "Returns the title of the main window")]
    public static string Title() => Application.Current.MainWindow.Title;

    [DevFlowAction("tip.rename", Description = "Sets the title of the main window")]
    public static string Rename(string title)
    {
        Application.Current.MainWindow.Title = title;
        return Application.Current.MainWindow.Title;
    }
}
```

`GET /api/v1/invoke/actions` enumera las acciones, con el tipo y si cada parámetro es obligatorio. `POST /api/v1/invoke/actions/tip.rename` con el cuerpo `{"args":["New title"]}` llama a una. Cada llamada a una acción necesita primero una concesión (lease); consulte [La API HTTP](http-api.md#lease).

## Hacer una captura {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

La respuesta es un PNG de la ventana principal con su barra de título.

## Otros marcos de interfaz de usuario {#other-ui-frameworks}

Un programa de Windows Forms con OpenAvalon usa el paquete `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. El agente se inicia con el contexto de la aplicación, en el método `Main` de `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

El README de cada paquete incluye la llamada para su marco; los paquetes para Uno, MewUI y Jalium tienen una similar.

Probé esta página con la versión 0.4.1 en macOS con Apple silicon y .NET 11: todos los pasos con el programa de WPF, y el estado, el árbol y la captura con el ejemplo Notes para Windows Forms. No probé Windows, Linux ni los demás marcos.
