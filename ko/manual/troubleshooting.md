# 문제 해결

증상을 찾은 다음 링크를 따라가세요. 각 항목은 지금의 OpenDevelop에서 일어나는 일을 설명합니다.

## 빌드가 시작되지 않거나 바로 실패함 {#the-build-does-not-start-or-it-fails-at-once}

- **솔루션이 제한 모드입니다.** OpenDevelop이 신뢰하지 않는 솔루션은 읽고 편집할 수 있지만 빌드, 실행, 디버그, 테스트는 할 수 없습니다. 폴더를 신뢰하려면 **도구 > 작업 영역 신뢰**를 선택합니다. [첫 번째 프로젝트](first-project.md#open-a-project-you-already-have)를 참조하세요.
- **프로젝트에 더 새로운 .NET이 필요합니다.** 빌드는 **도구 > 옵션 > 일반 > .NET SDK**에서 선택한 SDK를 사용합니다. 프로젝트가 이 SDK에서 지원하지 않는 .NET 버전을 대상으로 하면 다른 SDK를 선택하거나, 폴더에 있는 SDK는 **사용자 지정 경로 추가**를 선택합니다. [OpenDevelop 설치](installation.md#choose-the-net-sdk)와 [빌드](building.md)를 참조하세요.
- **프로젝트 파일이 이전 형식입니다.** OpenDevelop은 SDK 스타일 프로젝트만 지원합니다. [이전 프로젝트를 알아보고 변환하는 방법](projects.md#sdk-style)을 참조하세요.

## 빌드가 MSB3086과 al.exe 때문에 중단됨 {#al-exe}

Windows에서 [Visual Studio의 MSBuild](installation.md#build-tools)를 사용하면, `Strings.de.resx`처럼 두 번째 언어의 리소스가 있는 프로젝트가 `MSB3086: Task could not find al.exe`로 중단될 수 있습니다. `al.exe`는 .NET Framework SDK 도구에 속합니다. OpenDevelop 밖에서 MSBuild를 써도 마찬가지입니다. 다음 중 하나를 하십시오.

- Visual Studio 설치 관리자로 .NET Framework SDK 도구를 설치합니다.
- 프로젝트 파일에 다음을 추가합니다. 그러면 .NET SDK가 `al.exe` 없이 이 파일들을 직접 씁니다.

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## 첫 빌드가 오래 걸림 {#the-first-build-takes-a-long-time}

프로젝트를 처음 빌드하면 NuGet 패키지를 다운로드하므로 몇 분이 걸릴 수 있습니다. OpenAvalon을 사용하는 프로젝트는 그것도 다운로드합니다. 그다음 빌드는 빠릅니다. [빌드](building.md#packages)를 참조하세요.

## 빌드에는 없는 오류를 편집기가 표시함 {#the-editor-marks-errors-that-the-build-does-not-have}

첫 빌드 전에는 편집기가 아직 찾지 못한 형식과 다른 이름을 오류로 표시할 수 있습니다. 빌드가 패키지를 다운로드하고 빠진 코드를 만들면 표시가 사라집니다. 솔루션을 빌드하세요. [첫 번째 OpenAvalon 프로그램](../ui-framework/first-program.md)을 참조하세요.

## 디자인 뷰가 비어 있거나 그릴 수 없다고 표시됨 {#the-design-view-is-empty-or-says-it-cannot-draw}

- **한 번도 빌드하지 않은 프로그램에는 표시할 것이 없습니다.** 먼저 솔루션을 빌드하세요. [시각적 디자이너](designers.md)를 참조하세요.
- **macOS와 Linux에서는 Microsoft WPF를 사용하는 프로그램을 그릴 수 없습니다.** 디자인 뷰에 그렇게 표시됩니다. 프로젝트를 OpenAvalon으로 바꾸세요. [WPF 또는 Windows Forms 프로그램 마이그레이션](../ui-framework/migrating.md)을 참조하세요.
- **프로젝트가 IDE보다 새로운 OpenAvalon을 사용합니다.** 이때 디자인 뷰는 OpenDevelop을 업데이트하라고 요청합니다. 프로그램을 빌드하고 실행하는 것은 계속 됩니다. [업데이트](installation.md#updates)를 참조하세요.
- **Windows 폼에 컨트롤 대신 상자가 표시됩니다.** 느린 컴퓨터에서는 OpenAvalon을 사용하는 프로젝트에서 IDE를 시작한 뒤 처음 여는 폼이 와이어프레임으로 남아 있을 수 있습니다. 그림이 준비되면 디자인이 폼을 저절로 그립니다. 코드에는 영향이 없습니다.

## Linux에서 메시지 상자가 화면에 남아 있음 {#message-box-stays}

X11에서는 대화 상자 위의 메시지 상자가 **확인**을 선택한 뒤에도 다음 창이 열릴 때까지 계속 보일 수 있습니다. 더 이상 아무 기능이 없으며, 잃는 것도 없습니다. 이는 OpenDevelop 6.0.1의 알려진 제한 사항입니다.

## Wayland를 사용하는 Linux에서 창이 깜박이거나 검은 화면으로 남는 경우 {#wayland}

6.0.1부터 Wayland에서는 창이 새로운 방식으로 표시되며, Mesa 드라이버를 사용하는 GNOME에서만 테스트했습니다. 창이 깜박이거나 검은 화면으로 남거나 갱신되지 않으면 다음과 같이 OpenDevelop을 시작하고, 사용 중인 드라이버와 데스크톱 환경을 [알려 주세요](https://github.com/lextudio/OpenDevelop/issues).

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Wayland에서는 핫 리로드 배지의 **라이브 시각적 트리** 단추를 눌러도 OpenDevelop이 앞으로 나오지 않습니다. 해당 창으로 직접 전환하세요.

## GNOME에서 메뉴나 키가 이상하게 동작하는 경우 {#gnome}

- 바탕 화면을 클릭한 후에도 열린 메뉴가 닫히지 않습니다. Esc 키를 눌러 닫으세요.
- GNOME 자체가 Ctrl+Alt+F10을 사용합니다. **커서까지 강제 실행**에는 **도구 > 옵션 > 일반 > 키보드**에서 다른 키를 지정하세요.

## 단위 테스트 패널에 테스트가 표시되지 않거나 실행되지 않음 {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

이 패널은 Microsoft.Testing.Platform을 통해서만 테스트를 실행합니다. .NET 10의 xUnit, MSTest, NUnit 템플릿으로 만든 프로젝트는 이전 VSTest 실행기를 사용합니다. [Microsoft.Testing.Platform 사용](unit-testing.md#microsoft-testing-platform)을 참조하세요.

## 중단점에서 멈추지 않음 {#a-breakpoint-is-never-hit}

Debug 구성으로 빌드하고, 마지막 빌드 이후 코드가 바뀌었으면 다시 빌드하세요. [디버깅](debugging.md#if-a-breakpoint-is-not-hit)을 참조하세요.

## 파일에 제안이나 색이 없음 {#no-suggestions-or-no-colors-in-a-file}

파일의 언어는 확장명으로 인식됩니다. 먼저 확장명을 확인하세요. 제한 모드의 솔루션에는 기본 색 지정만 있습니다. [글꼴, 색, 테마](appearance.md)와 [HTML IntelliSense](html-intellisense.md)를 참조하세요.

<a id="known-problems-in-60-rc2"></a>

## 그래도 해결되지 않으면 {#still-stuck}

[GitHub](https://github.com/lextudio/OpenDevelop/issues)에 이슈를 여세요. **도움말 > 정보**에 나오는 버전, 운영 체제, 무엇을 했는지 적어 주세요. 질문과 아이디어도 환영합니다.
