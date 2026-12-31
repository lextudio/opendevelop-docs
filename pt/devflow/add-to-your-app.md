# Adicionar o DevFlow à sua aplicação

Esta página adiciona o agente a um programa [OpenAvalon](../ui-framework/openavalon.md) e chama-o. O programa é o exemplo TipCalculator de [Migrar um programa](../ui-framework/migrating.md). Os passos para outras frameworks de interface diferem no pacote e numa linha de código; consulte o fim desta página.

## Adicionar o pacote {#add-the-package}

Na pasta do projeto:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Para esta página, o comando adicionou a versão 0.4.1.

## Iniciar o agente {#start-the-agent}

Registe o agente quando a aplicação arranca. Em `App.xaml.cs`:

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

`AgentOptions` está no espaço de nomes `Microsoft.Maui.DevFlow.Agent.Core`, que o pacote do agente vai buscar ao projeto DevFlow original. Sem opções, o agente escuta na porta 9223, a predefinição no código-fonte do agente. Mantenha o registo em código só de depuração, se não quiser o servidor numa compilação de lançamento.

## Executar e perguntar {#run-it-and-ask}

Compile e execute o programa e, noutra shell:

```bash
curl http://localhost:9500/api/v1/agent/status
```

A resposta é um documento JSON que indica a framework, a versão, a porta e as capacidades. Para este programa, disse `"framework": "wpf"`, `"port": 9500` e `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

A árvore apresenta as janelas e, por baixo delas, os controlos, com um `id`, um `type`, o texto e os limites. Para o exemplo, mostrou `MainWindow` com os respetivos controlos `TextBlock`, `TextBox` e `Button`. Utilize o `id` de um controlo nos pedidos seguintes.

## Disponibilizar as suas próprias ações {#offer-your-own-actions}

Uma **ação** é um método estático que marca com `[DevFlowAction]`. O agente encontra-o e apresenta-o na lista. Coloque-o numa classe com `[DevFlowUIThread]` para que a chamada seja executada na thread da interface:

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

`GET /api/v1/invoke/actions` apresenta as ações, com o tipo e a indicação de se cada parâmetro é obrigatório. `POST /api/v1/invoke/actions/tip.rename` com o corpo `{"args":["New title"]}` chama uma delas. Cada chamada de uma ação precisa primeiro de um lease; consulte [A API HTTP](http-api.md#lease).

## Tirar uma captura {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

A resposta é um PNG da janela principal com a respetiva barra de título.

## Outras frameworks de interface {#other-ui-frameworks}

Um programa Windows Forms com o OpenAvalon utiliza o pacote `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. O agente arranca com o contexto da aplicação, no método `Main` de `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

O README de cada pacote tem a chamada para a respetiva framework; os pacotes para Uno, MewUI e Jalium têm uma semelhante.

Experimentei esta página com a versão 0.4.1 em macOS com Apple silicon e .NET 11: todos os passos com o programa WPF, e o estado, a árvore e a captura com o exemplo Notes para Windows Forms. Não experimentei o Windows, o Linux nem as outras frameworks.
