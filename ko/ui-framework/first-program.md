# 첫 번째 OpenAvalon 프로그램 {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

이 페이지에서는 작은 창을 만들어 실행합니다. 단계는 Windows, macOS, Linux에서 같습니다.

OpenDevelop 6.0.0 이상과 .NET 10 SDK 이상이 필요합니다. [OpenDevelop 설치](../manual/installation.md)를 참조하세요. 패키지는 nuget.org에서 오므로 따로 설정할 것이 없습니다. 프레임워크가 무엇인지는 [OpenAvalon](openavalon.md)에 있습니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first WPF program](../manual/walkthroughs/first-wpf-program.md), [Show data in a WPF window](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## 프로젝트 만들기 {#create-the-project}

1. **파일 > 새로 만들기 > 솔루션**을 선택합니다.
2. 검색 상자에 `openavalon`을 입력하고 OpenAvalon의 C# **WPF Application**을 선택합니다.
3. 프로젝트 이름 `HelloWpf`를 입력하고 위치를 선택합니다.
4. **Framework** 옵션을 가지고 있는 .NET 버전으로 설정합니다.
5. **만들기**를 선택합니다.

## Microsoft WPF 프로젝트를 대신 사용하기 {#switch-to-librewpf}

다른 **WPF Application** 템플릿은 Windows에서만 실행되는 Microsoft WPF용 프로젝트를 만듭니다. 한 줄로 바꿀 수 있습니다. **프로젝트** 패널에서 프로젝트를 마우스 오른쪽 단추로 클릭하고 **프로젝트 파일 편집**을 선택한 다음 첫 줄 `<Project Sdk="Microsoft.NET.Sdk">`를 다음으로 바꿉니다.

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

슬래시 뒤의 숫자는 버전입니다. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk)에 더 새 버전이 나열됩니다. [프로그램 마이그레이션](migrating.md)에 더 자세한 내용이 있습니다.

## 텍스트 추가 {#add-some-text}

`MainWindow.xaml`을 열고 `Title`부터의 마지막 줄을 다음으로 바꿉니다.

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## 빌드하고 실행 {#build-and-run}

1. **빌드 > 솔루션 빌드**를 선택합니다. 첫 빌드는 패키지를 다운로드하므로 몇 분 걸릴 수 있습니다.
2. `MainWindow.xaml`의 **디자인** 탭을 선택합니다. 텍스트가 있는 창이 보입니다.

   ![디자인 뷰에 텍스트가 있는 창이 표시됩니다](../../ui-framework/images/first-program.png)

3. **디버그 > 디버거 없이 실행**을 선택합니다. 창이 열립니다.

첫 빌드 전에는 편집기가 WPF 형식과 다른 이름을 오류로 표시할 수 있습니다. 빌드가 패키지를 다운로드하고 없는 코드를 만들면 표시가 사라집니다.

## 다음 단계 {#next-steps}

- [이미 있는 프로그램 마이그레이션](migrating.md).
- [코드 편집](../manual/editor.md)과 [디버깅](../manual/debugging.md)은 다른 모든 프로젝트처럼 작동합니다.

Apple Silicon과 .NET 11의 macOS에서 6.0.0 테스트 버전으로 IDE 자동화를 통해 이 템플릿의 프로젝트를 시험했습니다. 디자이너에서 열렸고 시작되었습니다. 프로젝트는 대화 상자가 아니라 명령줄에서 만들었습니다. OpenAvalon 12.0.0-preview.242로는 macOS에서 빌드만 했습니다. Windows에서는 12.0.0-preview.225로 새 프로젝트를 빌드하고 시작했습니다. Linux는 시험하지 않았습니다.
