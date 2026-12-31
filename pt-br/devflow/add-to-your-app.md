# Adicionar o DevFlow ao seu aplicativo

Esta página adiciona o agente a um programa [OpenAvalon](../ui-framework/openavalon.md) e faz chamadas a ele. O programa é o exemplo TipCalculator de [Migrar um programa](../ui-framework/migrating.md). Os passos para outros frameworks de interface diferem no pacote e em uma linha de código; consulte o final desta página.

## Adicionar o pacote {#add-the-package}

Na pasta do projeto:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Para esta página, o comando adicionou a versão 0.4.1.

## Iniciar o agente {#start-the-agent}

Registre o agente quando o aplicativo for iniciado. Em `App.xaml.cs`:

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

`AgentOptions` está no namespace `Microsoft.Maui.DevFlow.Agent.Core`, que o pacote do agente toma do projeto DevFlow original. Sem opções, o agente escuta na porta 9223, o padrão no código-fonte do agente. Mantenha o registro em código apenas de depuração se você não quiser o servidor em um build de lançamento.

## Executar e perguntar {#run-it-and-ask}

Compile e execute o programa e, em outro shell:

```bash
curl http://localhost:9500/api/v1/agent/status
```

A resposta é um documento JSON que informa o framework, a versão, a porta e os recursos. Para este programa, ela dizia `"framework": "wpf"`, `"port": 9500` e `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

A árvore lista as janelas e, abaixo delas, os controles com um `id`, um `type`, o texto e os limites. Para o exemplo, ela mostrou `MainWindow` com seus controles `TextBlock`, `TextBox` e `Button`. Use o `id` de um controle em solicitações posteriores.

## Oferecer as suas próprias ações {#offer-your-own-actions}

Uma **ação** é um método estático que você marca com `[DevFlowAction]`. O agente a encontra e a lista. Coloque-a em uma classe com `[DevFlowUIThread]` para que a chamada seja executada no thread da interface:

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

`GET /api/v1/invoke/actions` lista as ações, com o tipo e se cada parâmetro é obrigatório. `POST /api/v1/invoke/actions/tip.rename` com o corpo `{"args":["New title"]}` chama uma delas. Toda chamada de uma ação precisa antes de uma concessão (lease); consulte [A API HTTP](http-api.md#lease).

## Tirar uma captura de tela {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

A resposta é um PNG da janela principal com a barra de título.

## Outros frameworks de interface {#other-ui-frameworks}

Um programa Windows Forms com OpenAvalon usa o pacote `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. O agente é iniciado junto com o contexto do aplicativo, no método `Main` de `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

O README de cada pacote traz a chamada para o seu framework; os pacotes para Uno, MewUI e Jalium têm uma semelhante.

Testei esta página com a versão 0.4.1 no macOS com Apple silicon e .NET 11: todos os passos com o programa WPF, e o status, a árvore e a captura de tela com o exemplo Notes para Windows Forms. Não testei o Windows, o Linux nem os outros frameworks.
