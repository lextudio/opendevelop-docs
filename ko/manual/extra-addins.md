# 별도 추가 기능(미리 보기)

[lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) 리포지토리는 OpenDevelop 패키지에 포함되지 않는 추가 기능을 게시합니다. 필요할 때 **추가 기능 관리자**에서 설치하세요.

> **안정성이 낮고 지원이 적습니다.** 이 추가 기능은 OpenDevelop에 포함된 추가 기능보다 안정성이 낮습니다. 지원도 적습니다. 빠진 부분, 번역되지 않은 레이블, 모든 플랫폼에서 작동하지 않는 기능이 있을 수 있습니다. 문제는 [OpenDevelop 이슈](https://github.com/lextudio/OpenDevelop/issues)에 보고하세요.

## 설치하기 {#install-them}

OpenDevelop 6.0은 처음부터 `lextudio/opendevelop-addins`를 신뢰합니다. 그 추가 기능은 **도구 > 추가 기능 관리자**의 **사용 가능**에 나열됩니다. 해당 리포지토리의 GitHub 릴리스에서 `.odaddin` 파일로 제공됩니다.

1. **도구 > 추가 기능 관리자**를 엽니다.
2. **사용 가능**에서 추가 기능을 선택하고 **설치**를 선택합니다. 확인 대화 상자는 나타나지 않습니다.
3. OpenDevelop을 다시 시작합니다. 추가 기능은 다시 시작한 뒤에 로드됩니다.

관리자는 리포지토리의 최신 릴리스를 제공합니다. 여전히 이전 것이 보이거나 새 추가 기능이 보이지 않으면 **새로 고침**을 선택하세요. 목록이 이전 방문에서 온 것일 수 있습니다.

현재 릴리스는 `v6.0.2`이며 OpenDevelop 6.0.0 이상에서 작동합니다. Python, PowerShell, Firefox 디버거, .NET MAUI 디자이너, Aspire, Azure Functions, AWS Lambda, Google Cloud, Copilot CLI for Chat의 추가 기능 9개가 새로 추가되었습니다. 나머지 추가 기능은 `v6.0.1`과 같습니다. [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2)와 [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1)의 릴리스 정보에 변경 사항과 알려진 문제가 나와 있습니다.

시스템을 지원하지 않는 추가 기능은 설치되지 않습니다. macOS에서 **C++ Binding**은 "Cpp Binding cannot be installed here: it supports only windows, and this is macos."라고 표시합니다. **File Type Registerer**도 macOS에는 설치되지 않습니다.

`v6.0.2`의 추가 기능 29개는 합쳐 약 330 MB의 다운로드입니다. 그중 Uno 및 WinUI 디자이너가 117 MB, .NET MAUI 디자이너가 87 MB, Stride Game Studio가 70 MB입니다.

## 추가 기능 {#the-addins}

저는 Apple Silicon의 macOS에서 OpenDevelop 6.0.1에 `v6.0.1`의 추가 기능 14개를 설치했습니다. 프로파일러, 코드 커버리지, Container Manager, File Type Registerer, Stride Game Studio, C++ Binding을 제외한 전부입니다. 모두 로드되었습니다. 마지막 열에 `v6.0.1`이 적혀 있는 것은 제가 그 릴리스에서 확인한 것입니다. 나머지는 이전 테스트 빌드와 릴리스 후보의 결과이며, 다른 시스템 이름이 없으면 macOS에서의 결과입니다. Windows에서는 개발자들이 6.0.0의 후기 테스트 버전에서 추가 기능 관리자로 릴리스 `v6.0.0-rc12`의 추가 기능 세 개(C++ Binding, Reporting, Workflow Designer)를 설치했습니다. 세 개 모두 로드되었습니다. 나머지의 약간 더 이전 빌드도 거기에서 로드되었습니다. Ubuntu에서는 개발자가 추가 기능 관리자로 Workflow Designer와 Code Coverage를 설치했습니다. Workflow Designer는 부동 창 위에 열리는 대화 상자까지 사용해 보았고, Code Coverage는 로드되는 것만 확인했습니다.

| 추가 기능 | 하는 일 | 찾는 위치 | 관찰한 내용 |
|---|---|---|---|
| [Python](python.md) | Python의 자동 완성, 실행, 디버깅, 테스트 | `.py` 파일 열기 | 색 표시와 ty에 관한 메시지 |
| [PowerShell](powershell.md) | 스크립트의 자동 완성, 실행, 디버깅 | `.ps1` 파일 열기 | 자동 완성 작동 |
| [Firefox 디버거](web-projects.md#debug-in-firefox) | Firefox에서 페이지 디버그 | `firefox` 형식의 `launch.json` 구성 | 폴더에 대해 제공됨 |
| [.NET MAUI 디자이너](maui-designer.md) | MAUI 페이지 디자인 | MAUI `.xaml` 파일 열기 | 작동, 빈틈 있음 |
| [Copilot CLI for Chat](chat.md#github-copilot) | 채팅에 GitHub Copilot 추가 | **보기 > 채팅** | 에이전트로 나열됨 |
| HTTP Client | `.http` 파일에서 요청 전송 | **도구 > HTTP Client** | 작동 |
| 리소스 편집기 | `.resx` 파일 편집 | `.resx` 파일 열기 | 작동 |
| Regular Expressions Toolkit | 정규식 테스트 | **도구 > Regular Expressions Toolkit** | 작동 |
| [Hex Editor](#hex-editor) | 이진 파일을 16진수로 표시 | **프로젝트**의 파일에서 **특정 프로그램으로 열기...** | 작동 |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Windows Workflow Foundation(CoreWF) 활동 디자인 | 워크플로 `.xaml` 파일 열기 | 작동 |
| MewUI Designer | Aprillz.MewUI 창 디자인 | `.mxaml` 파일 열기 | 작동 |
| [GTK Designer](#gtk-designer) | GTK 4용 창 디자인 | GTK 4용 `.ui` 파일 열기 | Windows에서 작동, `v6.0.1`은 macOS에서도 작동 |
| [Uno 및 WinUI 디자이너](#uno-and-winui-designer) | Uno Platform 및 WinUI용 XAML 디자인 | 해당 프로젝트의 `.xaml` 파일 열기 | `v6.0.1`에서 새로 추가 |
| 클래스 다이어그램 | 프로젝트의 형식 그리기 | 프로젝트의 상황에 맞는 메뉴의 **클래스 다이어그램** | 작동, 빈틈 있음 |
| 프로파일러 | CPU 및 할당 프로필 기록 | **분석 > 프로파일러** | 작동, 빈틈 있음 |
| 코드 커버리지 | 테스트가 실행한 코드 표시 | **분석 > 테스트 > 코드 검사 범위와 함께 모든 테스트 실행** | 작동, 빈틈 있음 |
| Container Manager | 컨테이너와 이미지 나열 | **보기 > 컨테이너** | 일부 작동 |
| [Google Cloud](google-cloud.md) | `gcloud`, Cloud Run 서비스와 로그 표시, Cloud Run에 배포 | **도구 > Google Cloud...** | 열림 |
| [AWS Lambda](aws-lambda.md) | `aws`, Lambda 함수와 로그 표시, Lambda에 배포 | **도구 > AWS Lambda...** | 열림 |
| [Azure Functions](azure-functions.md) | Azure Functions 프로젝트를 로컬에서 만들고 실행 | **도구 > Azure Functions...** | 열림 |
| [Aspire](aspire.md) | Aspire 앱 만들기, AppHost 실행, 디버거 연결 | **도구 > Aspire...** | 작동, 빈틈 있음 |
| 데이터베이스 탐색기 | 데이터베이스 연결 탐색 | **보기 > 데이터베이스 탐색기** | 패널이 열림 |
| Code Quality | 어셈블리의 종속성 매트릭스 표시 | **분석 > 코드 품질 분석** | 열림 |
| Icon Editor | `.ico` 파일 편집 | `.ico` 파일 열기 | Windows에서 작동, `v6.0.1`은 macOS에서도 아이콘 표시 |
| AddIn Scout | 로드된 AddIn 트리 탐색 | **도구 > AddIn Scout** | `v6.0.1`에서 작동 |
| File Type Registerer | OpenDevelop 파일 형식 등록 | **도구 > 옵션 > 일반 > 파일 형식 연결** | Windows 전용 |
| [Reporting](#report-designer) | 보고서 디자인 | `.srd` 파일 열기 | Windows에서 작동, 빈틈 있음. `v6.0.1`은 macOS에서 보고서를 염 |
| [Stride Game Studio](#stride-game-studio) | Stride 자산 및 장면 편집기 호스트 | Stride 게임의 `.sdpkg` 파일 열기 | 작동, 빈틈 있음 |
| [C++ Binding](cpp-projects.md) | C++ 프로젝트 열기 및 빌드 | `.vcxproj` 파일 열기 | Windows에서 작동, 빈틈 있음. Windows 전용 |

`v6.0.2`에서 새로 추가된 추가 기능 9개는 개발자들이 Ubuntu(ARM64)의 OpenDevelop 6.0.2에서 추가 기능 관리자로 9개 모두 설치했습니다. 모두 목록에 표시되고 로드되었습니다. 마지막 열은 거기에서 확인한 내용입니다. 자세한 내용은 각 추가 기능 페이지를 참조하세요.

## 추가 기능별 참고 {#notes-per-addin}

### HTTP Client {#http-client}

`.http` 파일에는 구문 색 지정이 적용됩니다. 캐럿을 요청에 두고 **도구 > HTTP Client > Send HTTP Request**를 선택하거나, 마우스 오른쪽 단추 메뉴의 같은 명령을 선택합니다. 응답은 상태 줄, 헤더, 본문이 있는 새 문서로 열립니다.

이 추가 기능의 모든 명령은 **도구 > HTTP Client**에 있습니다.

ASP.NET Core 프로젝트와 잘 작동합니다. `webapi` 템플릿은 `GET {{Api_HostAddress}}/weatherforecast/` 요청이 있는 `Api.http`를 만듭니다.

1. **디버거 없이 프로젝트 실행**으로 프로젝트를 실행합니다. 출력 창에 `Now listening on: http://localhost:5104` 같은 주소가 표시됩니다. `Api.http` 맨 위의 `@Api_HostAddress`에도 같은 주소가 있습니다.
2. 캐럿을 `GET` 줄에 두고 보냅니다. 응답에 `HTTP/1.1 200 OK`와 JSON 예보가 표시됩니다.

응답 문서는 변경되지 않은 상태로 열리므로 **모두 저장**과 빌드가 저장할지 묻지 않습니다.

실패한 요청은 "Request failed: Connection refused (127.0.0.1:18766)" 같은 이유가 있는 오류 창을 표시합니다. 닫으려면 **계속**을 선택합니다.

### 리소스 편집기 {#resource-editor}

각 리소스의 **이름**, **형식**, **내용**, **주석**을 **필터** 상자와 함께 보여 줍니다.

### Hex Editor {#hex-editor}

이진 파일은 텍스트 편집기에서 열립니다. 16진수로 보려면 **프로젝트** 패널에서 파일을 마우스 오른쪽 단추로 클릭하고 **특정 프로그램으로 열기...**를 선택한 다음 **Hex editor**를 선택합니다.

16진수 편집기는 오프셋, 바이트, 텍스트를 행당 16바이트로, `0`부터 `F`까지의 열 레이블과 함께 보여 줍니다. 편집기가 좁으면 가로 스크롤 막대가 바이트와 텍스트를 옮기며 오프셋 열은 제자리에 있습니다.

텍스트 열은 바이트마다 한 문자를 표시합니다. 인쇄 가능한 ASCII 문자는 그대로, 그 외 바이트는 점입니다.

어느 열에서든 바이트를 끌어 선택합니다. 선택 영역은 해당 열에서 강조 표시되고 다른 열에서는 테두리로 표시됩니다. 바이트를 클릭하면 캐럿이 놓이고, 점선 상자가 다른 열의 같은 바이트를 표시합니다. 둘 다 보기를 스크롤해도 작동합니다. 바이트 복사는 시험하지 않았습니다.

### Workflow Designer와 MewUI Designer {#workflow-designer-and-mewui-designer}

둘 다 **디자인**과 소스 보기가 나란히, 그리고 도구 상자와 함께 열립니다.

- **Workflow Designer:** 템플릿 중 하나로 워크플로를 만들거나, 워크플로가 있는 `.xaml` 파일을 엽니다. 콘솔 프로젝트에서 `v6.0.1`의 도구 상자에는 43개의 활동이 나열되고, 상태 줄에는 워크플로의 활동 수가 표시됩니다.
- **MewUI Designer:** 미리 보기가 창을 그립니다.

저는 macOS의 `v6.0.1`에서 템플릿의 워크플로를 콘솔 프로젝트에 추가하고, **WriteLine** 활동을 추가한 다음 끝까지 실행했습니다. `.mxaml` 파일도 열었습니다.

**워크플로의 결함 찾기.** 활동을 선택하고 디자인 위의 **중단점** 단추(Ctrl+E, B)를 선택한 다음 **실행**합니다. 옆의 단추로 계속 진행합니다.

| 단추 | 하는 일 | 키 |
|---|---|---|
| **계속** | 다음 중단점까지 실행 | Ctrl+E, D |
| **Step** | 내부 활동을 포함한 다음 활동으로 이동 | Ctrl+E, S |
| **프로시저 단위 실행** | 같은 수준의 다음 활동으로 이동하며, 내부 활동은 멈추지 않고 실행 | |
| **프로시저 나가기** | 이 활동을 감싸는 활동을 벗어날 때까지 실행 | |

중단점은 활동이 실행되기 전에 멈추며, 워크플로를 바꿔도 활동에 남습니다. 연결되지 않은 순서도의 단계도 표시됩니다. 개발자들은 Windows에서 릴리스 `v6.0.0-rc12`로 중단점과 **프로시저 단위 실행**을 시험했습니다. 다른 단추와 이 문단의 나머지는 릴리스 정보와 소스를 따른 것입니다.

실행이 멈춘 활동이 디자인에 표시됩니다.

워크플로를 실행하는 엔진은 Andrei Oros의 [Rehosted Workflow Designer](/ko/openavalon/showcase#rehosted-workflow-designer)에서 옵니다.

### GTK Designer {#gtk-designer}

GTK 4용 `.ui` 파일에 **디자인** 탭을 추가합니다. GTK 3용 파일은 텍스트 편집기에서만 열립니다. 컴퓨터에 GTK 4가 설치되어 있어야 합니다.

디자이너에서 이름을 바꾼 객체는 코드에서도 새 이름을 얻으며, **실행 취소**는 둘 다 되돌립니다. 개발자들은 Windows에서 디자이너로 창을 열었습니다. 저는 시험하지 않았습니다.

상자 안에서 컨트롤을 끄는 동안 놓일 위치가 선으로 표시됩니다. 이 기능에는 OpenDevelop 6.0.1이 필요합니다.

### Uno 및 WinUI 디자이너 {#uno-and-winui-designer}

Windows, macOS, Linux의 Uno Platform 프로젝트와 Windows의 WinUI 프로젝트를 위한 XAML 디자이너이며 Hot Reload를 지원합니다. XAML을 열기 전에 프로젝트를 빌드하세요. WinUI 프로젝트의 미리 보기는 항상 밝은 테마입니다. **도구 > 옵션**에서는 기본값인 Surface host를 그대로 두세요. Microsoft WinUI host는 추가 기능에 포함되어 있지 않습니다. 저는 이 추가 기능을 설치했지만 이것으로 프로젝트를 열지는 않았습니다.

### 보고서 디자이너 {#report-designer}

**Reporting** 추가 기능은 `.srd` 파일인 보고서를 디자인합니다. **파일 > 새로 만들기 > 파일**을 선택하고 `report`를 검색해 빈 보고서를 만듭니다. 보고서에는 디자인, **XmlView**의 XML, **WpfPreview**의 미리 보기라는 세 탭이 있습니다.

마우스로 작업합니다.

- **항목 추가:** **도구 상자** 패널에서 섹션으로 끌어다 놓거나, 거기에서 선택해 그립니다. `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow`, `Image`가 있습니다.
- **변경:** 다른 섹션을 포함해 이동하거나 핸들을 끕니다. 여러 항목 주위에 틀을 그려 선택합니다. **속성** 패널은 공통 속성을 보여 줍니다.
- **추가 명령:** 항목을 마우스 오른쪽 단추로 클릭해 **잘라내기**, **복사**, **붙여넣기**, **삭제**, **코드 보기**를 사용합니다. 섹션의 빈 곳에는 **붙여넣기**만 있습니다. 섹션 자체는 삭제할 수 없습니다.

SharpDevelop 4의 보고서는 저장할 때 이 디자이너가 모르는 내용을 유지합니다.

**그룹 및 정렬**은 **속성** 또는 대화 상자에서 편집합니다. 미리 보기는 데이터베이스의 데이터가 아니라 샘플 행을 표시하며, PDF로 내보낼 수 있습니다.

예상과 다르게 작동하는 것:

- 페이지 바닥글의 `sum()`은 SharpDevelop 4에서처럼 해당 페이지의 행이 아니라 보고서의 모든 행을 합산합니다.
- 텍스트가 200자를 넘는 항목은 삭제에 실패할 수 있습니다.
- 디자인에 포커스가 있는 동안 **파일 > 열기**의 키 Ctrl+O는 아무것도 하지 않습니다. 먼저 다른 패널을 클릭하세요.

저는 macOS의 `v6.0.1`에서 템플릿으로 만든 보고서를 디자이너에서 열었습니다. 편집하지는 않았습니다.

나머지는 개발자들이 Windows에서 직접 빌드한 OpenDevelop과 추가 기능으로 시험했습니다. 릴리스 `v6.0.0-rc12`로는 항목을 옮기고, 보고서를 저장하고, 마우스 오른쪽 단추 메뉴를 열었습니다. 목록의 마지막 두 가지는 이 릴리스에서 확인되었습니다.

### Stride Game Studio {#stride-game-studio}

OpenDevelop 개발자들은 macOS에서 릴리스 `v6.0.0-rc9`로 장면을 열었습니다. Stride 게임은 한 번에 하나만 열 수 있습니다.

이전 버전의 Stride로 만든 게임은 예를 들어 4.3에서 4.4로 업그레이드해야 합니다. OpenDevelop은 먼저 묻고 바뀌는 내용을 나열합니다.

- **건너뛰기**는 아무것도 바꾸지 않습니다. 게임이 열리지 않습니다.
- **Upgrade**는 프로젝트를 바꾸고 게임을 엽니다. 원래 프로젝트 파일은 게임 옆의 시간이 붙은 `.stride-backup-` 폴더에 보관됩니다.

업그레이드로 자산이 깨질 수 있으므로, 먼저 게임을 커밋하거나 복사해 두세요. **건너뛰기** 후에는 OpenDevelop을 다시 시작하세요. 릴리스 `v6.0.0-rc9`에서는 그때까지 어떤 Stride 게임도 열리지 않습니다. 메시지는 파일을 닫고 다시 열 수 있다고 말하지만 말입니다.

Apple Silicon의 macOS의 OpenDevelop 6.0.0 테스트 버전에서 자산이 없는 작은 게임으로 두 답변을 모두 시험했습니다.

### 클래스 다이어그램 {#class-diagram}

**프로젝트** 패널에서 프로젝트의 상황에 맞는 메뉴의 **클래스 다이어그램**을 선택합니다. `<project>.cd`를 만들고 프로젝트의 형식을 그립니다. 상태 줄은 형식과 관계의 수를 셉니다.

`record`가 기본 생성자에서 선언한 속성은 표시되지 않습니다. record 본문의 속성만 나타납니다.

### 프로파일러 {#profiler}

**분석 > 프로파일러 > 현재 프로젝트 프로파일링(CPU)**은 시작 프로젝트를 시작하고 "Collecting samples..."라는 작은 창을 표시합니다. 프로그램을 사용한 다음 **중지하고 보고서 표시**를 선택합니다. 보고서는 타임라인과 **호출 트리**가 있는 `cpu.nettrace`로 열립니다. 파일은 솔루션의 `.od/profiling` 폴더에 보관됩니다.

ASP.NET Core 프로젝트에서는 호출 트리의 대부분이 웹 애플리케이션이 아니라 `dotnet run` 프로세스(`Microsoft.DotNet.Cli...`)였습니다. 프로파일러는 콘솔이나 데스크톱 프로젝트로는 시험하지 않았습니다.

### 코드 커버리지 {#code-coverage}

**분석 > 테스트 > 코드 검사 범위와 함께 모든 테스트 실행**은 테스트를 빌드하고, AltCover로 실행하고, **코드 커버리지** 패널을 엽니다.

`xunit` 템플릿으로 만든 xUnit 프로젝트에서는 패널에 테스트 프레임워크의 어셈블리(`xunit.core`, `Microsoft.TestPlatform...`)가 나열되었고, 그 코드는 방문한 것이 없다고 보고되었습니다. 템플릿에는 테스트 대상 프로젝트가 없습니다. 별도의 테스트 대상 프로젝트의 커버리지는 시험하지 않았습니다.

### Container Manager {#container-manager}

**컨테이너** 패널은 Apple의 `container` 명령줄 도구를 찾아 그 버전과 "1 containers (1 running), 8 images" 같은 개수를 보여 주었습니다. 목록 자체는 비어 있었습니다. **도구 > Container Manager...**는 시험하지 않았습니다.

이 추가 기능은 Dockerfile에도 색을 입힙니다. [Dockerfile 강조 표시와 완성](dockerfile.md)을 참조하세요.

**컨테이너의 .NET 프로젝트 디버그.** 이는 시험해 보지 않았습니다. 프로젝트는 .NET 10 이상을 대상으로 해야 합니다.

- 프로젝트의 상황에 맞는 메뉴의 **Add Container Launch Profile**은 `"commandName": "Docker"`가 있는 시작 프로필을 씁니다. 이 프로필에서는 F5가 새 Linux 컨테이너에서 프로젝트를 디버그하고, Ctrl+F5가 거기에서 실행합니다. 프로그램이 끝나면 컨테이너는 제거됩니다.
- 컨테이너 목록의 **Attach Debugger**는 실행 중인 컨테이너의 .NET 프로그램에 디버거를 연결합니다.
- C# [Hot Reload](debugging.md#change-code-while-it-runs)는 컨테이너에서 작동합니다. F5에서는 추가로 필요한 것이 없습니다. **Attach Debugger**의 경우 컨테이너를 `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`로 시작했어야 하며, 프로젝트의 출력 폴더에 있는 것과 같은 빌드를 실행해야 합니다. 그렇지 않으면 **디버그** 출력에 "No Hot Reload:"로 시작하고 이유를 알려 주는 줄이 있으며, Hot Reload 없이 디버그할 수 있습니다.
- 프로젝트를 연 직후에는 참조가 아직 로드 중입니다. 그러면 OpenDevelop은 잠시 후에 변경을 다시 적용하라고 요청할 수 있습니다.

Hot Reload는 Apple Silicon의 macOS의 Apple `container`에서 .NET 10 콘솔 앱으로 시험했습니다. 웹 프로젝트, Docker, Podman, Windows, Linux는 시험하지 않았습니다.

### 데이터베이스 탐색기 {#database-explorer-and-chat}

패널에는 **연결 추가...**와 **데이터베이스** 노드가 있습니다. 개발자들은 Linux와 macOS에서 SQLite 연결을 만들었습니다. 저는 시험하지 않았습니다.

[채팅](chat.md)은 설치하는 추가 기능이 아니라 OpenDevelop의 일부입니다.

### Code Quality {#code-quality}

**Code Quality Analyzer**가 **종속성 매트릭스** 탭, **어셈블리 추가**와 **현재 프로젝트 어셈블리 추가** 단추, "Please select an assembly"와 함께 열립니다. 어셈블리 로드는 시험하지 않았습니다.

### Regular Expressions Toolkit {#regular-expressions-toolkit}

문서 탭으로 열립니다. **Regex**에 패턴을, 아래 상자에 텍스트를 입력한 다음 **찾기**를 선택합니다. 일치 항목이 **값**, **인덱스**, **끝**, **길이**, **그룹**과 함께 나열됩니다. **찾기**만 시험했습니다.

### AddIn Scout {#addin-scout}

탭이 열리면 왼쪽에 추가 기능과 그 경로의 목록이, 오른쪽에 세부 정보가 표시됩니다.

### Icon Editor {#addins-that-did-not-work}

아이콘의 그림을 모든 크기와 색 농도로 보여 줍니다. 개발자들이 Windows에서 시험했고, 저는 macOS의 `v6.0.1`에서 아이콘을 열었습니다.

### StyleCop 규칙 {#stylecop}

StyleCop으로 코드를 검사하던 Source Analysis 추가 기능은 더 이상 릴리스하지 않습니다. 설치되어 있으면 **추가 기능 관리자**에서 제거하세요. 필요하지 않습니다. C# 프로젝트에 `StyleCop.Analyzers` [NuGet 패키지를 추가](packages.md#add-a-package)하세요. 빌드하면 컴파일러가 SA1300 같은 번호의 경고로 규칙을 보고합니다. macOS에서 작은 콘솔 프로젝트와 `dotnet build`로 패키지 버전 1.2.0-beta.556을 시험했으며, IDE에서는 시험하지 않았습니다.

## 추가 기능 제거 {#remove-an-addin}

**설치됨**에서 선택하고 **제거** 또는 **비활성화**를 선택한 다음 다시 시작합니다. [추가 기능](addins.md)을 참조하세요.
