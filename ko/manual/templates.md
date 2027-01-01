# 프로젝트 형식과 언어

**파일 > 새로 만들기 > 솔루션**은 새 프로젝트 창을 엽니다. 템플릿은 **도구 > 옵션 > 일반 > .NET SDK**에서 선택한 .NET SDK에서 오므로, 목록은 그 SDK의 `dotnet new list`가 보여 주는 것과 같습니다. `dotnet new install`로 추가한 템플릿도 나타납니다.

창은 두 단계입니다. 먼저 템플릿을 선택하고, 그다음 프로젝트 이름을 정하고 설정합니다. 이 페이지는 macOS의 OpenDevelop 6.0 창을 설명합니다. 이전 버전은 페이지가 하나였습니다.

## 1단계: 템플릿 선택 {#step-1-choose-a-template}

![검색을 Console App으로 좁힌 새 프로젝트 창의 첫 단계](../../manual/images/new-project.png)

각 템플릿은 아이콘, 설명, `C# · F# · VB · Common · Console`처럼 언어와 태그가 있는 줄과 함께 나열됩니다. 목록 아래 줄에 표시되는 템플릿 수가 나옵니다.

- **검색 상자.** `console`이나 `blazor`처럼 이름, 짧은 이름, 설명 또는 태그의 일부를 입력합니다. 상자에는 바로 가기 키 Ctrl+E가 표시되며, 시험하지 않았습니다. `console`로는 "1 of 238 template(s) match."라고 표시되었습니다. IDE가 다른 언어로 실행되면 SDK에 해당 언어의 이름이 있는 템플릿은 그 이름으로 표시됩니다. 그러면 상자는 영어 이름은 찾지 못하지만 `console`, `classlib`, `xunit`, `webapi` 같은 짧은 이름은 여전히 찾습니다.
- **왼쪽.** **프로젝트 형식**은 목록을 한 그룹으로 좁힙니다. **콘솔**, **데스크톱**, **웹**, **모바일**, **라이브러리**, **테스트**, **클라우드 및 서비스**, **AI**, **기타**입니다. **플랫폼**은 **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser**, **Tizen**용 템플릿으로 좁힙니다. **모든 프로젝트 형식**은 모두 보여 주며, 이 페이지에 사용한 빌드에서는 55개였습니다. 프로젝트를 만든 뒤에는 맨 위의 **최근 항목**에 사용한 템플릿이 나열됩니다. 창은 마지막으로 선택한 그룹도 기억합니다.
- **언어 상자.** 검색 필드 옆의 상자는 언어로 필터링합니다. 처음에는 **모든 언어**입니다. 테스트 도구가 열린 목록을 읽지 못하므로 어떤 선택지가 있는지 확인하지 못했습니다.

템플릿을 선택하고 **다음**을 선택합니다.

## 2단계: 프로젝트 설정 {#step-2-set-up-the-project}

![Console App의 새 프로젝트 창 두 번째 단계](../../manual/images/new-project-configure.png)

제목에 템플릿과 언어가 표시됩니다. 예: "Configure your new project: Console App (C#)".

1. **Project name**을 입력하고, 특히 처음에는 **위치**를 확인합니다. **Solution name**은 바꾸지 않으면 프로젝트 이름을 따릅니다. 아래 줄의 **Create in**에는 만들어질 폴더가 표시됩니다.
2. 솔루션 파일을 자체 폴더에 두려면 **솔루션용 디렉터리 만들기**를 선택한 채로 둡니다.
3. **언어**에는 `C# (.NET 10)`처럼 템플릿의 언어와 .NET 버전이 표시됩니다.
4. 필요하면 **Template options**를 설정합니다. 템플릿 자체의 옵션입니다. 예를 들어 Console App에는 **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements**, **Enable native AOT publish**가 있습니다. **Additional template options (advanced)**에는 `dotnet new` 뒤에 입력하듯이 다른 옵션을 넣습니다.
5. **만들기**를 선택합니다. 프로젝트 이름이 비어 있으면 단추를 사용할 수 없습니다. **뒤로**는 첫 단계로 돌아갑니다.

**만들기**를 선택하면 OpenDevelop은 `HelloWorld.slnx`와 프로젝트 폴더를 씁니다. 솔루션을 열기 전에 폴더를 신뢰하는지 물었습니다. [첫 번째 프로젝트](first-project.md#open-a-project-you-already-have)를 참조하세요.

## .NET이 아닌 프로젝트 {#folder-projects}

6.0.1부터 "새 프로젝트"에서는 Lazarus 프로젝트처럼 솔루션에 담을 수 없는 프로젝트도 만들 수 있습니다. OpenDevelop 자체에는 이런 템플릿이 없습니다. 확장이 제공하거나 `dotnet new install`로 추가한 템플릿입니다.

이런 템플릿의 경우 OpenDevelop은 솔루션을 만들지 않고 솔루션 입력란을 숨깁니다. 새 프로젝트는 [폴더 열기](projects.md#open-a-folder)처럼 폴더로 열립니다. **프로젝트용 디렉터리 만들기**를 선택해 두면 프로젝트 이름의 폴더에 만들어지고, 선택을 해제하면 파일이 지정한 위치에 바로 만들어집니다. 열려 있는 솔루션에 프로젝트를 추가할 때는 이 템플릿이 목록에 나타나지 않습니다.

이런 템플릿을 직접 만든다면 `template.json`에 태그 `"opens": "folder"`를 넣으세요.

## 어떤 작업에 어떤 템플릿 {#which-template-for-which-job}

| 원하는 것 | 찾을 항목 |
|---|---|
| 명령줄 프로그램 | **Console App** |
| 코드를 공유할 라이브러리 | **Class Library** |
| Windows 데스크톱 앱 | **WPF Application** 또는 **Windows Forms App**. [UI 프레임워크](../ui-framework/README.md) 참조 |
| Windows, macOS, Linux용 WPF 앱 | **WPF Application (OpenAvalon)**. macOS에서 시험함: 빌드되고, F5로 시작하며, 디자이너에서 열립니다 |
| 웹 사이트 또는 서비스 | **ASP.NET Core** 템플릿, **Blazor Web App**, **Web API**, **Worker Service** |
| 테스트 | **xUnit**, **MSTest** 또는 **NUnit** 테스트 프로젝트. [단위 테스트](unit-testing.md) 참조 |
| 휴대폰 또는 크로스 플랫폼 앱 | **.NET MAUI**, **Avalonia**, **Uno Platform** |

6.0.1부터는 macOS와 Linux에서 Microsoft의 WPF 및 Windows Forms 템플릿이 목록의 맨 뒤에 놓이고 **Windows 전용**으로 표시되며, 어디서나 실행되는 OpenAvalon 템플릿의 이름을 알려 줍니다. 그곳에서 이런 프로젝트를 만들면 OpenDevelop이 `EnableWindowsTargeting`을 추가할지 묻습니다. Windows 밖에서 프로젝트를 빌드하려면 이것이 필요합니다. **취소**를 누르면 창으로 돌아갑니다.

WPF와 Windows Forms의 디자이너는 [시각적 디자이너](designers.md)에 설명되어 있습니다.
