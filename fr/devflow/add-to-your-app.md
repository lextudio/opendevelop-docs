# Ajouter DevFlow à votre application

Cette page ajoute l'agent à un programme [OpenAvalon](../ui-framework/openavalon.md) et l'appelle. Le programme est l'exemple TipCalculator de [Migrer un programme](../ui-framework/migrating.md). Pour les autres frameworks d'interface utilisateur, les étapes diffèrent par le package et par une ligne de code ; voir la fin de cette page.

## Ajouter le package {#add-the-package}

Dans le dossier du projet :

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Pour cette page, la commande a ajouté la version 0.4.1.

## Démarrer l'agent {#start-the-agent}

Enregistrez l'agent au démarrage de l'application. Dans `App.xaml.cs` :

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

`AgentOptions` se trouve dans l'espace de noms `Microsoft.Maui.DevFlow.Agent.Core`, que le package de l'agent reprend du projet DevFlow en amont. Sans options, l'agent écoute sur le port 9223, la valeur par défaut dans le code source de l'agent. Gardez l'enregistrement dans du code réservé au débogage si vous ne voulez pas du serveur dans une version release.

## L'exécuter et l'interroger {#run-it-and-ask}

Générez et exécutez le programme, puis, dans un autre shell :

```bash
curl http://localhost:9500/api/v1/agent/status
```

La réponse est un document JSON qui indique le framework, la version, le port et les capacités. Pour ce programme, il indiquait `"framework": "wpf"`, `"port": 9500` et `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

L'arborescence énumère les fenêtres et, au-dessous, les contrôles avec un `id`, un `type`, le texte et les limites. Pour l'exemple, elle montrait `MainWindow` avec ses contrôles `TextBlock`, `TextBox` et `Button`. Utilisez l'`id` d'un contrôle dans les requêtes suivantes.

## Proposer vos propres actions {#offer-your-own-actions}

Une **action** est une méthode statique que vous marquez avec `[DevFlowAction]`. L'agent la trouve et la répertorie. Placez-la dans une classe marquée `[DevFlowUIThread]` pour que l'appel s'exécute sur le thread d'interface utilisateur :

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

`GET /api/v1/invoke/actions` répertorie les actions, avec le type et le caractère obligatoire ou non de chaque paramètre. `POST /api/v1/invoke/actions/tip.rename` avec le corps `{"args":["New title"]}` en appelle une. Tout appel d'une action nécessite d'abord un bail ; voir [L'API HTTP](http-api.md#lease).

## Prendre une image {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

La réponse est un PNG de la fenêtre principale avec sa barre de titre.

## Autres frameworks d'interface utilisateur {#other-ui-frameworks}

Un programme Windows Forms avec OpenAvalon utilise le package `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. L'agent démarre avec le contexte d'application, dans la méthode `Main` de `Program.cs` :

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

Le README de chaque package donne l'appel pour son framework ; les packages pour Uno, MewUI et Jalium en ont un similaire.

J'ai essayé cette page avec la version 0.4.1 sous macOS avec une puce Apple et .NET 11 : toutes les étapes avec le programme WPF, et l'état, l'arborescence et l'image avec l'exemple Notes pour Windows Forms. Je n'ai pas essayé Windows, Linux ni les autres frameworks.
