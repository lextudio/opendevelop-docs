# 웹 프로젝트

OpenDevelop은 .NET SDK의 ASP.NET Core 프로젝트 형식을 만들고, 빌드하고, 실행합니다. 이 페이지는 각각이 무엇을 제공하고 어떻게 실행하는지 보여 줍니다. 단계는 모두 같으므로 먼저 설명합니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
IDE에서 단계를 따라가려면 따라 하기를 사용하세요: [첫 번째 웹 페이지](walkthroughs/first-web-page.md), [Blazor로 웹앱 만들기](walkthroughs/first-blazor-app.md), [웹 API 만들기](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## 만들기, 실행, 중지 {#create-run-and-stop}

1. **파일 > 새로 만들기 > 솔루션**을 선택하고, 템플릿을 검색하고([프로젝트 형식과 언어](templates.md) 참조), 이름을 입력하고, 위치를 확인한 다음 **만들기**를 선택합니다.
2. `Properties/launchSettings.json`의 포트를 확인합니다. [포트 설정](#set-the-ports)을 참조하세요.
3. **빌드 > 솔루션 빌드**를 선택합니다.
4. **디버그 > 디버거 없이 실행**을 선택합니다. 앱이 `dotnet`으로 시작합니다. 서버는 수신 대기하는 주소를 출력합니다. 예: `Now listening on: http://localhost:5101`. 그 텍스트가 IDE 어디에 표시되는지는 이 페이지를 위해 확인하지 않았습니다.
5. 그 주소를 브라우저에서 엽니다. `launchSettings.json`의 시작 프로필에 `"launchBrowser": true`가 있으면 서버가 응답하는 즉시 페이지가 저절로 열립니다. **디버그 > 실행**도 그렇게 합니다. OpenDevelop 개발자들이 이를 시험했으며 저는 시험하지 않았습니다. 프로그램이 시작하면서 아무것도 쓰지 않을 때도 브라우저가 열립니다. 시작 페이지의 중단점에서 브라우저가 열리기 전에 멈추도록 서버가 먼저 시작 페이지를 실행하게 하려면, 프로젝트 옵션의 **ASP.NET Core 시작** 페이지에서 **브라우저를 열기 전에 시작 페이지 요청**을 선택합니다. 기본값은 꺼짐입니다.

중단점에서 멈추려면 대신 **디버그 > 실행**으로 시작합니다. [웹 앱 디버그](#debug-a-web-app)를 참조하세요.

## 포트 설정 {#set-the-ports}

`Properties/launchSettings.json`에는 앱이 수신 대기하는 주소가 프로필(`http`, `https`)마다 하나의 목록으로 들어 있습니다. 이 페이지에 사용한 버전에서는 OpenDevelop에서 만든 프로젝트의 모든 주소가 포트 `0`이 될 수 있습니다.

```json
"applicationUrl": "http://localhost:0"
```

그러면 앱은 시작할 때 "Dynamic port binding is not supported when binding to localhost" 메시지와 함께 중단됩니다. **ASP.NET Core Web API**에서 확인했습니다. 만드는 모든 웹 프로젝트에서 파일을 살펴보고 `0`을 고정 번호로 바꾸세요. 예:

```json
"applicationUrl": "http://localhost:5100"
```

`https` 프로필의 값에는 `"https://localhost:7100;http://localhost:5100"`처럼 주소가 두 개 있습니다. 프로젝트를 실행하기 전에 파일을 저장하세요. 이 페이지의 다른 프로젝트는 이렇게 고정 번호로 설정한 포트로 실행했습니다.

## 프로젝트 형식 {#the-project-types}

| 템플릿 | 얻는 것 | 실행한 다음 |
|---|---|---|
| **ASP.NET Core Empty** | 모든 요청에 텍스트로 응답하는 `Program.cs` | `GET /`이 `Hello World!`를 반환 |
| **ASP.NET Core Web API** | `/weatherforecast` 엔드포인트가 있는 `Program.cs`, `.http` 파일, OpenAPI 문서 | `GET /weatherforecast`가 JSON을 반환 |
| **ASP.NET Core Web App (Razor Pages)** | `.cshtml` 페이지와 `.cshtml.cs` 클래스가 있는 `Pages/` | `GET /`이 Home 페이지를 반환 |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/`, `Views/` | `GET /`이 Home 페이지를 반환 |
| **Blazor Web App** | `App.razor`, 레이아웃, `Counter.razor` 같은 페이지가 있는 `Components/` | `GET /`이 앱의 페이지를 반환 |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`. 브라우저에서 실행 | `GET /`이 앱을 로드하는 페이지를 반환 |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto`와 `Services/GreeterService.cs` | gRPC 클라이언트에 응답 |
| **Worker Service** | `Program.cs`와 `Worker.cs`. 웹 페이지 없음 | 1초마다 한 줄 기록 |

모두 OpenDevelop에서 빌드되고 시작됩니다. 각각에 대한 절이 이어지고, 그다음 모두가 공유하는 기능이 나옵니다.

### Web API {#web-api}

`Program.cs`는 다섯 개의 예보 목록을 JSON으로 반환하는 `GET /weatherforecast`를 매핑합니다. Development 환경에서 템플릿은 `/openapi/v1.json`에 OpenAPI 문서도 제공합니다. 프로젝트에는 샘플 요청이 있는 `.http` 파일이 있습니다.

### Razor Pages와 MVC {#razor-pages-and-mvc}

둘 다 서버에서 페이지를 만듭니다. Razor Pages 프로젝트는 각 페이지를 `.cshtml` 파일과 옆의 `.cshtml.cs` 클래스로 두고, 공유 레이아웃은 `Pages/Shared`에 둡니다. MVC 프로젝트는 `Controllers/`의 `HomeController`와 `Views/Home`의 동작마다 하나의 뷰가 있습니다.

### Blazor {#blazor}

**Blazor Web App**은 `Counter.razor` 같은 구성 요소를 서버에서 렌더링합니다. **Blazor WebAssembly Standalone App**에는 자체 서버 코드가 없습니다. 브라우저가 .NET 런타임을 다운로드하고 구성 요소를 실행합니다. 둘 다 구성 요소는 태그와 `@code` 블록이 있는 `.razor` 파일입니다. 편집기는 `.razor` 파일을 Razor로, `.razor.css` 파일을 CSS로 처리합니다.

### gRPC {#grpc}

서비스는 `Protos/greet.proto`에 정의되고 `Services/GreeterService.cs`가 구현합니다. 브라우저에서 서비스 주소로 보낸 일반 요청에는 `400 Bad Request` 응답이 옵니다. 주소가 일반 HTTP가 아니라 gRPC를 사용하기 때문입니다. 호출하려면 gRPC 클라이언트를 사용하세요. 이 페이지를 위해 클라이언트는 시험하지 않았습니다.

### Worker Service {#worker-service}

작업자 서비스는 백그라운드에서 실행되며 웹 페이지가 없는 프로그램입니다. `Worker.cs`에는 1초에 한 번 시간을 기록하는 루프가 있고 `Program.cs`가 시작합니다. **디버그 > 디버거 없이 실행**으로 실행하면 프로그램의 콘솔 출력에 로그 줄이 나타납니다.

새 프로젝트 창에 **Worker Service**라는 이름의 템플릿이 두 개 나열될 수 있습니다. 하나는 .NET SDK에 설치된 경우 Microsoft ID 템플릿 패키지에서 온 것으로, 더 오래된 다른 프로젝트입니다. 짧은 이름이 `worker`인 항목을 선택하세요. 창은 템플릿 설명 아래에 짧은 이름을 표시합니다.

## 웹 앱 디버그 {#debug-a-web-app}

요청을 처리하는 코드, 예를 들어 Web API 프로젝트의 `/weatherforecast` 처리기의 줄에 중단점을 놓고 **디버그 > 실행**을 선택합니다. 앱이 올라오면 브라우저나 `.http` 파일에서 요청을 보냅니다. 디버거가 그 줄에서 멈추고 **지역 변수** 패널에 처리기의 변수가 표시됩니다. 시험한 Web API 프로젝트에서는 패널에 `index`와 `summaries`가 나열되었습니다. [디버깅](debugging.md)에 설명된 명령으로 계속합니다.

페이지 자체의 코드는 Chrome, Edge 또는 Chromium에서 디버그합니다. Arc는 지원하지 않습니다. 다른 Chromium 브라우저를 사용하려면 OpenDevelop을 시작하기 전에 `CHROME_PATH` 변수를 그 프로그램으로 설정하세요. 시험해 보지 않았습니다.

브라우저는 새 빈 프로필로 시작하므로 어떤 사이트에도 로그인되어 있지 않습니다. Edge는 그렇지 않으면 Windows의 회사 계정으로 로그인해 데이터를 동기화하므로 게스트로 열립니다. 디버깅이 끝나면 OpenDevelop이 프로필을 삭제합니다. 코드에서 읽은 내용이며 시험하지는 않았습니다.

## Firefox에서 디버그 {#debug-in-firefox}

[별도 추가 기능](extra-addins.md)의 추가 기능 **Firefox debugger**는 Firefox와 Firefox 기반 브라우저에서 페이지를 디버그합니다. [Node.js](https://nodejs.org/)가 필요합니다. `.vscode/launch.json` 파일과 함께 연 폴더에서 사용합니다. `"type": "firefox"`와 `"request": "launch"`가 있는 구성을 추가하고, 디스크의 페이지에는 `"file"`을, 서버의 페이지에는 `"url"`과 `"webRoot"`를 지정하세요. 그런 다음 **디버그 > 실행**을 선택하세요. `attach` 구성은 지원되지 않습니다. 페이지를 로드하는 동안 실행되는 코드의 중단점은 처음에는 놓칠 수 있습니다. 페이지를 다시 로드하세요.

Ubuntu에서 Firefox는 snap이므로 임시 프로필을 읽을 수 없습니다. 그러면 디버깅이 "connect ECONNREFUSED"로 끝나고 Firefox는 열린 채로 남습니다. 구성의 `"tmpDir"`를 작업 영역 안의 폴더로 설정하세요.

개발자들은 macOS의 Zen에서 이전 빌드로 페이지를 디버그했습니다. 저는 시험하지 않았습니다.

## 웹 프로젝트의 파일 편집 {#editing-the-files-of-a-web-project}

편집기는 `.razor` 파일을 Razor로, `.razor.css` 파일을 CSS로, `.cs` 파일을 C#으로 색을 입힙니다. `.razor`와 `.cshtml` 파일 안의 코드 완성과 실행 중인 웹 앱의 Hot Reload는 이 페이지를 위해 시험하지 않았습니다.

## 게시 {#publish}

**프로젝트** 패널에서 웹 프로젝트를 마우스 오른쪽 단추로 클릭하고 **폴더에 게시...**를 선택합니다. 이 명령은 ASP.NET Core 프로젝트에 있습니다. 다른 프로그램에는 대신 [**게시…**](publishing.md)가 있습니다. 뒤의 코드에 따르면 프로필, 구성, 출력 폴더(기본값은 `bin/Release/publish`)를 묻고 `dotnet publish`를 실행한 뒤 성공하면 폴더를 엽니다. `.pubxml` 프로필을 읽을 수 있습니다. 이 페이지를 위해 게시는 실행하지 않았습니다. 컨테이너나 클라우드 서비스 같은 다른 대상은 [터미널](terminal.md)에서 대상에 필요한 옵션으로 `dotnet publish`를 실행하세요.

## 다루지 않은 것 {#not-covered}

Microsoft ID, Angular, React가 있는 템플릿처럼 새 프로젝트 창의 다른 웹 템플릿은 이 페이지를 위해 실행하지 않았습니다.
