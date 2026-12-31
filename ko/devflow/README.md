# DevFlow

DevFlow를 사용하면 프로그램이나 스크립트에서 실행 중인 데스크톱 애플리케이션을 살펴보고 조작할 수 있습니다. 컨트롤 트리를 읽고, 스크린샷을 찍고, 클릭하고, 입력하고, 애플리케이션이 이 용도로 제공하는 함수를 호출합니다. OpenDevelop은 DevFlow로 자신을 테스트하며, 여러분의 애플리케이션에도 똑같이 사용할 수 있습니다.

## 작동 방식 {#how-it-works}

DevFlow **에이전트**를 포함하는 애플리케이션은 로컬 컴퓨터에서 작은 웹 서버를 시작합니다. 서버는 HTTP 요청에 JSON으로 응답합니다. 그러면 셸 스크립트, 테스트, AI 코딩 도우미 등 HTTP 요청을 보낼 수 있는 모든 것이 이를 사용할 수 있습니다. 서버는 `localhost`에서 수신 대기하며, 다른 컴퓨터에서 접근하도록 만든 것이 아닙니다.

구성 요소는 다음과 같습니다.

| 구성 요소 | 하는 일 |
|---|---|
| 에이전트 | 애플리케이션에 추가하는 NuGet 패키지입니다. 웹 서버를 호스트하고 UI 프레임워크를 알고 있습니다. |
| HTTP API | 에이전트가 응답하는 요청입니다. [HTTP API](http-api.md)를 참조하세요. |
| 사용자 지정 작업 | 호출자가 이름으로 실행할 수 있도록 여러분의 코드에서 표시한 함수입니다. |
| 드라이버 | HTTP API용 .NET 클라이언트 라이브러리입니다. |
| 명령줄 도구 | API를 감싸는 `devflow` 명령입니다. UI 프레임워크마다 자체 도구가 있습니다. |
| 검사기와 브로커 | 실행 중인 애플리케이션을 브라우저에서 보는 화면과, 컴퓨터의 에이전트를 찾는 백그라운드 서비스입니다. |

각 페이지에는 요청마다 실행해 보았는지가 표시되어 있습니다. 명령줄 도구, 검사기, 브로커는 전혀 시험하지 않았습니다.

## 에이전트 {#the-agents}

UI 프레임워크마다 에이전트 패키지가 하나씩 있습니다. 소스는 [ui-labs 리포지토리](https://github.com/lextudio/ui-labs)에 있습니다.

| 패키지 | 대상 |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon(WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon(Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform과 WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

모두 같은 요청에 응답하므로, 하나에서 작동하는 스크립트는 다른 것에서도 작동합니다.

## 다음 단계 {#where-to-go-next}

- [애플리케이션에 DevFlow 추가하기](add-to-your-app.md): 패키지, 코드 세 줄, 첫 번째 요청.
- [HTTP API](http-api.md): 모든 요청과, 호출자가 무언가를 변경하기 전에 필요한 리스.
- [OpenDevelop 자동화](opendevelop.md): 스크립트용으로 IDE를 시작하고 IDE가 제공하는 작업을 사용합니다.
