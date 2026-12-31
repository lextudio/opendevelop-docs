# WPF 또는 Windows Forms 프로그램 마이그레이션

많은 프로그램은 프로젝트 파일 한 줄로 [OpenAvalon](openavalon.md)으로 마이그레이션됩니다. 이 페이지는 작은 샘플 두 개로 OpenDevelop에서 그렇게 합니다. 그림은 macOS의 것입니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Run a WPF or Windows Forms program on every system](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## 시작하기 전에 {#before-you-start}

- OpenDevelop 6.0.0 이상을 사용합니다.
- 되돌아갈 수 있도록 작업을 커밋합니다.
- 프로젝트 파일은 SDK 스타일이어야 합니다. 첫 줄에 `Sdk`가 지정됩니다. 먼저 Windows에서 [이전 프로젝트를 변환](../manual/projects.md#sdk-style)하세요.
- 프로젝트는 .NET 10 또는 .NET 11을 대상으로 해야 합니다. .NET Framework나 이전 .NET을 대상으로 하면 먼저 Windows에서 업그레이드하고 여전히 작동하는지 확인하세요.
- [추가 작업이 필요한 것](#what-needs-more-work)에서 해당 부분을 찾아보세요.

## WPF {#wpf}

샘플은 텍스트 상자, 슬라이더, 데이터 바인딩이 있는 창인 [TipCalculator](../../ui-framework/samples/TipCalculator)입니다.

### 1. 프로젝트 열기 {#1-open-the-project}

**파일 > 열기 > 프로젝트/솔루션**을 선택하고 `TipCalculator.csproj`를 선택합니다. macOS와 Linux에서 `MainWindow.xaml`의 디자인 뷰는 Microsoft WPF용 프로젝트를 표시할 수 없다고 알립니다.

![디자인 뷰에 프로젝트가 Windows에서만 실행되는 Microsoft WPF를 사용한다고 표시됩니다](../../ui-framework/images/wpf-before.png)

**빌드 > 솔루션 빌드**도 거기에서는 실패합니다. **오류 목록** 패널에 Windows를 대상으로 하는 프로젝트는 이 운영 체제에서 빌드할 수 없다고 표시됩니다. Windows에서는 둘 다 작동합니다.

### 2. SDK 바꾸기 {#2-change-the-sdk}

**프로젝트** 패널에서 프로젝트를 마우스 오른쪽 단추로 클릭하고 **프로젝트 파일 편집**을 선택합니다. 첫 줄만 바꾸고 다른 것은 바꾸지 마세요.

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

파일을 저장합니다. OpenDevelop이 프로젝트를 다시 로드합니다.

![새 첫 줄이 있는 프로젝트 파일과 그 아래 마지막 빌드의 오류](../../ui-framework/images/wpf-project-file.png)

대상 프레임워크는 `net10.0-windows`로 남고 `UseWPF`도 남습니다. 프로그램은 여전히 모든 시스템에서 실행됩니다.

### 3. 빌드하고 창 확인하기 {#3-build-and-look-at-the-window}

**빌드 > 솔루션 빌드**를 선택합니다. 첫 빌드는 OpenAvalon을 다운로드합니다. 그러면 `MainWindow.xaml`의 디자인 뷰에 창이 표시되고, 아래 줄에 OpenAvalon이 표시됩니다.

![디자인 뷰에 팁 계산기의 창이 표시됩니다](../../ui-framework/images/wpf-after.png)

### 4. 실행 {#4-run-it}

**디버그 > 디버거 없이 실행**을 선택합니다. XAML과 C# 파일은 이전 그대로입니다.

## Windows Forms {#windows-forms}

샘플은 텍스트 상자, 단추, 목록이 있는 폼인 [Notes](../../ui-framework/samples/Notes)입니다. 단계는 같고 바꾸는 줄도 같습니다.

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms`와 대상 프레임워크는 그대로입니다.

빌드 후 디자인 뷰에 폼이 표시됩니다.

![디자인 뷰에 메모 프로그램의 폼이 표시됩니다](../../ui-framework/images/winforms-after.png)

## 여러 프로젝트가 있는 솔루션 {#solutions-with-several-projects}

솔루션 폴더의 `global.json` 파일에 버전을 한 번만 적습니다.

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

그러면 프로젝트는 버전 없이 `Sdk="OpenAvalon.Sdk"`를 사용합니다. 이미 `global.json`이 있으면 `msbuild-sdks` 부분을 추가합니다. WPF 또는 Windows Forms를 사용하는 모든 프로젝트를 바꿉니다. 둘 다 사용하지 않는 프로젝트는 그대로 둡니다.

## 편집기에 여전히 오류가 보이는 경우 {#if-the-editor-still-shows-errors}

솔루션을 빌드합니다. 빌드가 패키지를 다운로드하고 없는 코드를 만들기 전까지 편집기가 새 SDK의 형식과 다른 이름을 오류로 표시할 수 있습니다.

## 추가 작업이 필요한 것 {#what-needs-more-work}

빌드되는 프로그램이 완성된 것은 아닙니다. 다음 부분은 Windows에 의존하므로 하나씩 살펴보세요.

| 프로그램이 사용하는 것 | 예상되는 것 |
|---|---|
| `DllImport`를 통한 Windows 함수, 창 핸들(`HWND`) 또는 COM | macOS와 Linux에는 없습니다. 바꾸거나 Windows에서만 호출하세요. |
| `D3DImage`, Direct3D 또는 창 안의 네이티브 컨트롤 | 이식할 수 없습니다. 대체 방안을 계획하세요. |
| WPF 프로그램의 인쇄 | macOS와 Linux에서는 CUPS를 사용합니다. 자신의 문서로 시험하세요. |
| Windows Forms 프로그램의 인쇄 | Windows에서만 작동합니다. 12.0.0-preview.225부터 인쇄 미리 보기는 macOS와 Linux에서도 열리지만, 거기에서 **Print** 단추는 실패합니다. |
| 알림 영역의 아이콘인 `NotifyIcon` | 프로그램은 macOS와 Linux에서 실행되지만 아이콘이 보이지 않습니다. 창을 열거나 닫는 유일한 방법으로 만들지 마세요. |
| 예를 들어 창을 그림으로 저장하는 `RenderTargetBitmap` | macOS의 작은 프로그램에서 작동했습니다. 다른 시스템에서 시험하세요. |
| 화면 읽기 프로그램과 기타 접근성 도구 | Windows와 macOS에서는 부분적이며 Linux에서는 아직 없습니다. |
| 다른 회사의 라이브러리 | 많은 라이브러리가 변경 없이 작동합니다. 특히 Windows를 직접 호출하는 경우 각각 시험하세요. |
| 파일 경로 | `Path.Combine`을 사용하세요. 대부분의 Linux 시스템에서 파일 이름은 대/소문자를 구분합니다. |

각 부분의 상태는 [OpenAvalon이 제공하는 것](openavalon.md#what-openavalon-provides)에 있습니다.

그런 다음 지원하려는 모든 시스템에서 프로그램을 시험하세요.

Microsoft 버전에서는 작동하는데 여기에서는 작동하지 않으면, 이를 보여 주는 작은 프로그램과 함께 [이슈를 여세요](README.md#getting-help).

Apple Silicon의 macOS에서 6.0.0 테스트 버전으로 IDE 자동화를 통해 두 샘플을 시험했습니다. .NET 11에서는 빌드되고, 디자이너에서 열리고, 시작되었습니다. .NET 10에서는 빌드되고 시작되었습니다. 12.0.0-preview.220에서의 결과입니다. 12.0.0-preview.242로는 빌드만 했습니다. Windows와 Linux는 시험하지 않았습니다.
