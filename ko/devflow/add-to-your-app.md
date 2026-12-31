# 애플리케이션에 DevFlow 추가하기

이 페이지에서는 [OpenAvalon](../ui-framework/openavalon.md) 프로그램에 에이전트를 추가하고 호출합니다. 사용하는 프로그램은 [프로그램 마이그레이션](../ui-framework/migrating.md)의 TipCalculator 샘플입니다. 다른 UI 프레임워크의 절차는 패키지와 코드 한 줄이 다릅니다. 이 페이지의 끝을 참조하세요.

## 패키지 추가 {#add-the-package}

프로젝트 폴더에서 다음을 실행합니다.

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

이 페이지를 쓸 때 이 명령은 버전 0.4.1을 추가했습니다.

## 에이전트 시작 {#start-the-agent}

애플리케이션이 시작될 때 에이전트를 등록합니다. `App.xaml.cs`에서 다음과 같이 합니다.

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

`AgentOptions`는 `Microsoft.Maui.DevFlow.Agent.Core` 네임스페이스에 있으며, 에이전트 패키지는 이 네임스페이스를 업스트림 DevFlow 프로젝트에서 가져옵니다. 옵션이 없으면 에이전트는 에이전트 소스의 기본값인 9223 포트에서 수신 대기합니다. 릴리스 빌드에 서버를 넣고 싶지 않다면 등록 코드를 디버그 전용 코드에 두세요.

## 실행하고 요청하기 {#run-it-and-ask}

프로그램을 빌드하고 실행한 다음, 다른 셸에서 다음을 실행합니다.

```bash
curl http://localhost:9500/api/v1/agent/status
```

응답은 프레임워크, 버전, 포트, 기능을 알려 주는 JSON 문서입니다. 이 프로그램에서는 `"framework": "wpf"`, `"port": 9500`, `"running": true`라고 응답했습니다.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

트리에는 창과 그 아래의 컨트롤이 `id`, `type`, 텍스트, 경계와 함께 나열됩니다. 샘플에서는 `TextBlock`, `TextBox`, `Button` 컨트롤이 있는 `MainWindow`가 표시되었습니다. 이후 요청에서는 컨트롤의 `id`를 사용합니다.

## 자체 작업 제공하기 {#offer-your-own-actions}

**작업(action)**은 `[DevFlowAction]`으로 표시한 정적 메서드입니다. 에이전트가 이를 찾아 목록에 올립니다. 호출이 UI 스레드에서 실행되도록 `[DevFlowUIThread]`가 있는 클래스에 넣으세요.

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

`GET /api/v1/invoke/actions`는 작업을 형식 및 각 매개 변수의 필수 여부와 함께 나열합니다. 본문이 `{"args":["New title"]}`인 `POST /api/v1/invoke/actions/tip.rename`은 작업 하나를 호출합니다. 작업을 호출할 때마다 먼저 리스가 필요합니다. [HTTP API](http-api.md#lease)를 참조하세요.

## 사진 찍기 {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

응답은 제목 표시줄을 포함한 주 창의 PNG입니다.

## 기타 UI 프레임워크 {#other-ui-frameworks}

OpenAvalon을 사용하는 Windows Forms 프로그램은 `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` 패키지를 사용합니다. 에이전트는 `Program.cs`의 `Main` 메서드에서 애플리케이션 컨텍스트와 함께 시작합니다.

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

각 패키지의 README에 해당 프레임워크용 호출이 있습니다. Uno, MewUI, Jalium용 패키지도 비슷합니다.

이 페이지는 Apple Silicon의 macOS와 .NET 11에서 버전 0.4.1로 시험했습니다. WPF 프로그램으로는 모든 단계를, Windows Forms용 Notes 샘플로는 상태, 트리, 사진을 확인했습니다. Windows, Linux, 다른 프레임워크는 시험하지 않았습니다.
