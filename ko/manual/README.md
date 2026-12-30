# OpenDevelop 사용 설명서

이 설명서는 OpenDevelop으로 프로그램을 작성하는 사람을 위한 것입니다. [지원되는 시스템](installation.md#supported-systems)인 Windows, macOS, Ubuntu에서의 버전 6.0.0을 설명합니다. 다른 Linux 배포판은 최선 노력 지원입니다.

## 여기에서 시작 {#start-here}

1. [OpenDevelop 설치](installation.md): 다운로드하고 시작한 다음 .NET SDK를 선택합니다.
2. [첫 번째 프로젝트](first-project.md): 콘솔 앱을 만들고 빌드하고 실행합니다.
3. [프로젝트와 솔루션](projects.md): 솔루션을 열고, 파일과 참조를 추가하고, 시작 프로젝트를 선택합니다.

아래 페이지는 필요에 따라 나뉘어 있습니다. 자습서는 직접 해 보면서 배우고, 방법 가이드는 작업을 도와주고, 참조 페이지는 찾아볼 사실을 정리합니다.

## 자습서 {#tutorials}

- [첫 번째 프로젝트](first-project.md): 콘솔 앱을 만들고 빌드하고 실행합니다.
- [한 솔루션에 여러 프로젝트](../../manual/several-projects.md): 클래스 라이브러리를 추가하고 참조한 다음 실행합니다.
- [따라 하기](walkthroughs.md): C#, 데스크톱, 웹, 모바일 프로그램, 디버깅, Git, 채팅, 추가 기능을 위한 짧은 안내입니다.

## 방법 가이드 {#everyday-work}

### 설정 {#setting-up-the-ide}

- [OpenDevelop 설치](installation.md): 다운로드하고 시작한 다음 .NET SDK를 선택합니다.
- [브라우저의 OpenDevelop](../../manual/web.md): 설치하지 않고 Chrome이나 Edge에서 IDE를 사용하는 방법(미리 보기)과 파일이 있는 위치입니다.
- [웹 버전을 직접 운영하는 서버에 두기](../../manual/web-server.md): 원하는 주소에서 제공합니다.
- [글꼴, 색, 테마](../../manual/appearance.md): IDE 테마, 편집기 글꼴, 코드의 색입니다.
- [창, 패널, 레이아웃](../../manual/windows.md): 패널을 표시하고 숨기고, 레이아웃을 저장하고 적용하며, 레이아웃이 저장되는 위치를 알아봅니다.
- [추가 기능](../../manual/addins.md): 추가 기능 관리자로 추가 기능을 설치, 업데이트, 제거합니다.
- [별도 추가 기능(미리 보기)](../../manual/extra-addins.md): opendevelop-addins 리포지토리의 추가 기능입니다.
- [HTML IntelliSense](../../manual/html-intellisense.md): HTML 파일용 언어 서버를 설치합니다.
- [Dockerfile 강조 표시와 완성](../../manual/dockerfile.md): Dockerfile에 색을 입히고 언어 서버를 설치합니다.

### 코드 작성 {#write-code}

- [프로젝트와 솔루션](projects.md): 솔루션을 열고, 파일과 참조를 추가하고, 시작 프로젝트를 선택합니다.
- [코드 편집](../../manual/editor.md): 완성, 탐색, 검색, 리팩터링, 서식 지정입니다.
- [책갈피](../../manual/bookmarks.md): 줄에 표시를 하고 그 사이를 이동합니다.
- [채팅과 AI 코드 완성](../../manual/chat.md): 직접 설치한 코딩 에이전트와 함께 작업합니다.
- [.resx 파일 번역](../../manual/translator.md): 번역을 편집하고 검사합니다.
- [여러 파일을 함께 번역](../../manual/translation-projects.md): 앱의 모든 파일을 같은 용어로 한 목록에서 번역합니다.
- [검색](../../manual/search.md): 파일에서 텍스트를 찾고 검색 결과 패널을 읽습니다.
- [NuGet 패키지](../../manual/packages.md): 프로젝트의 패키지를 추가, 제거, 복원합니다.
- [텍스트 템플릿(T4)](../../manual/text-templates.md): 코드나 텍스트를 쓰는 `.tt` 템플릿을 실행합니다.
- [시각적 디자이너](../../manual/designers.md): XAML 파일과 폼의 디자인 뷰입니다.
- [F# 프로젝트](../../manual/fsharp.md): F#에서 되는 것, 파일 순서, 스크립트, 테스트, 디버깅입니다.
- [Visual Basic과 F#으로 WPF 및 Windows Forms 사용](../../manual/vb-fsharp-desktop.md): 템플릿, 디자이너, 빌드 제한입니다.
- [C++ 프로젝트](../../manual/cpp-projects.md): Windows에 설치해야 할 것과 오류 메시지의 뜻입니다.

### 빌드, 실행, 테스트 {#build-run-and-test}

- [빌드](../../manual/building.md): 빌드 명령, 구성, 오류, 패키지입니다.
- [오류와 작업](../../manual/problems.md): 오류 목록 패널과 작업 목록 패널입니다.
- [디버깅](debugging.md): 중단점, 단계별 실행, 변수, 시작 프로필입니다.
- [단위 테스트](../../manual/unit-testing.md): 단위 테스트 패널로 테스트를 찾고 실행하고 디버그합니다.
- [웹 프로젝트](../../manual/web-projects.md): ASP.NET Core 프로젝트를 만들고 실행합니다. 웹 API, Razor Pages, MVC, Blazor, gRPC를 다룹니다.
- [Android SDK와 에뮬레이터](../../manual/android.md): Android SDK 관리자와 장치 관리자입니다.
- [Android 앱](../../manual/android-apps.md): Android 앱을 빌드하고 명령줄과 디버그로 에뮬레이터에서 실행합니다.
- [iOS 앱](../../manual/ios-apps.md): iOS 앱을 빌드하고 명령줄과 디버그로 시뮬레이터에서 실행합니다.
- [프로그램 게시](../../manual/publishing.md): 디스크 이미지, 패키지, Android 앱 또는 웹 서버용 폴더를 만듭니다.
- [소스 없이 어셈블리 읽기](../../manual/assemblies.md): .dll이나 .exe를 C# 파일로 된 읽기 전용 프로젝트로 엽니다.
- [OpenDevelop을 ILSpy 대신 사용](../../manual/ilspy.md): 검색, 분석, 메타데이터, IL, 비교, PDB 파일입니다.

### 기타 도구 {#other-tools}

- [Git](../../manual/git.md): 바뀐 파일과 줄을 보고, 커밋하고, 비교하고, 기록을 읽습니다.
- [GitHub](../../manual/github.md): 로그인하고 리포지토리를 복제하여 엽니다.
- [터미널](../../manual/terminal.md): IDE 안의 명령줄입니다.
- [C# Interactive와 F# Interactive](../../manual/interactive.md): 프로젝트 없이 코드를 입력하는 대로 실행합니다.
- [Google Cloud](../../manual/google-cloud.md): Cloud Run 서비스와 로그를 보고 `gcloud` 명령으로 Cloud Run에 배포합니다(미리 보기 추가 기능).
- [AWS Lambda](../../manual/aws-lambda.md): Lambda 함수와 로그를 보고 `dotnet lambda` 명령으로 Lambda에 배포합니다(미리 보기 추가 기능).
- [Azure Functions](../../manual/azure-functions.md): Core Tools로 Azure Functions 프로젝트를 만들고 로컬에서 실행합니다(미리 보기 추가 기능).

### 문제 해결 {#fix-problems}

- [문제 해결](troubleshooting.md): 빌드, 디자이너, 테스트, 편집기가 작동하지 않을 때 할 일입니다.

## 참조 {#reference}

- [프로젝트 형식과 언어](../../manual/templates.md): 새 프로젝트 창과 작업에 맞는 템플릿입니다.
- [바로 가기 키](../../manual/shortcuts.md): 메뉴의 바로 가기 키를 한곳에 모았습니다.
- [옵션 창](../../manual/options.md): 도구 > 옵션의 각 페이지가 무엇을 위한 것인지와 이를 설명하는 페이지의 링크입니다.
- [시작 페이지와 도움말 메뉴](start-page.md): 최근 솔루션 다시 열기, 웹 링크, 정보 창입니다.

## 설명 {#explanation}

- [.NET 런타임과 .NET SDK](../../manual/dotnet-sdks.md): 어떤 .NET이 IDE를 실행하고 어떤 .NET이 프로젝트를 빌드하는지 설명합니다.
- [OpenDevelop이 폴더를 신뢰하는지 묻는 이유](../../manual/workspace-trust.md): 제한 모드가 막는 것과 그 이유입니다.
- [코드에 색이 입혀지는 방식](../../manual/coloring.md): 문법, 언어 서비스, 각각의 설정입니다.

## 페이지 작성 {#write-a-page}

없거나 틀린 페이지가 있으면 [CONTRIBUTING.md](../../CONTRIBUTING.md)를 참조하세요.

## 도움 받기 {#getting-help}

질문, 아이디어, 버그 보고는 모두 [GitHub 이슈](https://github.com/lextudio/OpenDevelop/issues)로 환영합니다. **도움말 > 정보**에 나오는 버전과 운영 체제를 알려 주세요.

## 표기 규칙 {#conventions}

**빌드 > 솔루션 빌드**는 **빌드** 메뉴를 열고 **솔루션 빌드**를 선택하라는 뜻입니다. **도구 > 옵션**은 옵션 창을 엽니다. 그 뒤에 나오는 이름은 그 창의 범주와 페이지입니다.

바로 가기 키는 Windows와 Linux 기준으로 적습니다. macOS에서는 Ctrl 대신 Command를 쓸 수 있으므로 Ctrl+S는 Command+S이기도 합니다. macOS는 일부 바로 가기 키를 자체적으로 사용합니다. 모든 바로 가기 키는 **도구 > 옵션 > 일반 > 키보드**에서 바꿀 수 있습니다.
