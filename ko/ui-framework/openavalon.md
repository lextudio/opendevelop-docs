# OpenAvalon

[OpenAvalon](/ko/openavalon/)은 LeXtudio가 유지 관리하는 WPF와 Windows Forms의 오픈 소스 배포판입니다. 익숙한 프로그래밍 모델을 데스크톱, 모바일, 브라우저 대상에 제공합니다. OpenDevelop은 OpenAvalon을 사용하며, 다른 애플리케이션은 OpenDevelop 없이 사용할 수 있습니다. 패키지는 미리 보기 릴리스이며 호환성은 애플리케이션과 플랫폼에 따라 다릅니다.

OpenAvalon은 Wiesław Šoltés의 오픈 소스 프로젝트 세 가지(LibreWPF, LibreWinForms, ProGPU)의 코드를 모으고 자체 설계 작업과 패치를 더합니다. 이 프로젝트들에 감사드립니다. 새 작업을 가져오고 저희의 변경을 다시 제공합니다. 패키지 이름은 `OpenAvalon.*`이며 서로 맞으므로 프로그램은 이 패키지만 참조합니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Run a WPF or Windows Forms program on every system](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## 텍스트를 그리는 방식 {#how-text-is-drawn}

레이아웃과 글리프 위치는 OpenAvalon 자체 그래픽 엔진에서 나오므로 모든 모드에서 같은 위치에서 줄이 바뀝니다. 글리프의 픽셀만 다릅니다. 픽셀은 시스템의 래스터라이저에서 올 수 있으며, 그러면 거기의 다른 프로그램의 텍스트처럼 보입니다. 또는 OpenAvalon 자체(ProGPU)에서 올 수 있으며, 그러면 모든 시스템에서 똑같이 보입니다.

Windows에서는 OpenAvalon 자체 렌더러가 그리는 창에 관한 것이며, 이는 선택해서 사용하는 모드입니다. 일반 WPF 창은 거기에서 WPF 자체 렌더러를 사용합니다.

| 시스템 | 모드 | 적합한 용도 | 제한 | 사용 방법 |
|---|---|---|---|---|
| Windows | DirectWrite의 **ClearType**: 빨강, 녹색, 파랑을 따로 처리 | 100%의 일반 LCD 화면에서 가장 선명한 텍스트이며 WPF 프로그램이 보통 보여 주는 것 | 불투명한 창이 필요합니다. 텍스트를 확대하면, 스크린샷에서도 색 테두리가 보입니다 | Windows에서 ClearType이 켜져 있으면 기본값. `UseClearType` = `true` |
| Windows | DirectWrite의 **회색조**: 픽셀마다 하나의 커버리지 | 색 테두리가 없습니다. 투명 창과 캐시된 레이어에서도 올바릅니다. WinUI의 모양 | 100%에서 ClearType보다 약간 부드럽습니다 | Windows에서 ClearType이 꺼져 있으면 기본값. `UseClearType` = `false` |
| macOS | 글꼴 다듬기가 있는 **Core Text**: 픽셀마다 하나의 커버리지 | 네이티브 Mac 프로그램에 가깝고 획이 다소 굵습니다. 색 테두리가 없습니다. 가변 글꼴을 처리합니다 | 다른 시스템의 같은 프로그램과 다르게 보입니다 | `UseNativeGlyphRasterization` = `true` |
| 64비트 Linux | 힌팅 없이 획을 약간 강화한 **FreeType** | 다른 Linux 프로그램에 가깝습니다 | `libfreetype.so.6`이 필요합니다. 가변 글꼴은 OpenAvalon이 그립니다 | `UseNativeGlyphRasterization` = `true` |
| 모두 | **OpenAvalon 자체** | 모든 시스템에서 같은 모양 | 시스템의 다른 프로그램과 다르게 보입니다 | macOS와 Linux의 기본값. Windows에서는 `UseNativeGlyphRasterization` = `false`. iPad, Android, 브라우저에서는 지금까지 유일한 모드 |

어느 것을 선택할까:

- 일반 데스크톱 프로그램은 **Windows에서 아무것도 설정하지 마세요.** 투명 창이나 프로그램의 그림을 만들 때는 거기에서 **회색조를 선택**하세요.
- 프로그램이 거기의 다른 프로그램처럼 보여야 하면 macOS와 Linux에서 **시스템의 래스터라이저를 켜세요.** OpenDevelop은 둘 다에서 그렇게 합니다. macOS에서는 옵션의 **macOS 방식으로 텍스트 그리기**로 끕니다.
- 어디에서나 똑같이 보여야 하면 **OpenAvalon 자체를 선택하세요.**

### 모드 설정 {#set-the-text-mode}

프로젝트 파일에서:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

또는 코드에서 `System.Windows.Media.ProGPU.ProGpuWpfTextRendering` 클래스로:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization`도 같은 두 가지 방법으로 설정합니다. 변경은 창을 다음에 그릴 때 나타납니다.

### 다른 모드로 대체되는 경우 {#when-another-mode-takes-over}

- ClearType이 작동할 수 없는 곳에서는 텍스트가 회색조로 그려집니다. `UseClearType`은 Windows 밖에서는 아무것도 바꾸지 않으며, 거기에서 ClearType을 요청하는 텍스트는 OpenAvalon이 직접 그립니다.
- OpenAvalon은 시스템의 래스터라이저가 그리지 않는 글리프를 그립니다. Windows의 회전한 텍스트, macOS와 Linux의 컬러 글리프와 6 미만 또는 48 초과 물리 픽셀 크기입니다.
- 요소의 `TextOptions.TextRenderingMode`가 설정보다 우선합니다.
- 환경 변수 `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1`은 모든 시스템에서 시스템의 래스터라이저를 끕니다. 비교할 때 사용하세요.

Windows에서 개발자들은 12~24픽셀의 Inter 글꼴로 0~255 척도에서 모드를 DirectWrite와 비교했습니다. ClearType은 최대 4, 회색조는 최대 2, OpenAvalon 자체 그리기는 평균 13~36 차이가 납니다.

이 절은 OpenAvalon 12.0.0-preview.242를 설명합니다. macOS에서 두 설정으로 프로그램을 빌드했지만 각 시스템에서 모드를 비교하지는 않았습니다. 글꼴 가용성과 입력기는 플랫폼에 따라 다릅니다. OpenDevelop의 텍스트 설정은 [글꼴, 색, 테마](/ko/manual/appearance#editor-font)를 참조하세요.

## 한 프로그램의 WPF와 Windows Forms {#wpf-and-windows-forms-in-one-program}

프로그램은 두 프레임워크를 모두 사용할 수 있으며, 리포지토리에 그 샘플(`WpfWinFormsHello`)이 있습니다. 두 프레임워크는 아래 스택의 일부를 공유하며 아직 전부는 아닙니다.

| 계층 | 상태 |
|---|---|
| 텍스트와 렌더링 | 공유: 두 프레임워크 모두 `OpenAvalon.Rendering`과 `OpenAvalon.Text`(글꼴, 셰이핑, 글리프 래스터화, 서식 있는 텍스트)로 그립니다 |
| 입력기와 파일 대화 상자 | 공유: 코드 사본 하나가 WPF와 Windows Forms를 모두 담당 |
| WebView2 | 공유: WPF와 Windows Forms 컨트롤이 같은 WebView2 코어 위에 있음 |
| macOS의 접근성 | 공유: 네이티브 접근성 API로의 브리지 하나가 둘 다 담당 |
| 런타임 어셈블리 | 공유: `System.Private.Windows.Core`와 Accessibility의 사본 하나 |
| 클립보드, 다른 프로그램과의 끌어서 놓기 | 12.0.0-preview.225부터 공유. Windows에서는 WPF가 자체 클립보드 코드를 유지 |
| 창과 팝업, 모니터, 메시지, 색 및 글꼴 대화 상자 | 아직 공유하지 않음: 각 프레임워크가 자체 것을 가짐 |
| `WindowsFormsHost`(WPF 안의 Windows Forms) | macOS와 Linux(arm64, Wayland 및 X11)에서 작동. Windows에서는 호스팅된 폼이 WPF 창에 표시되며, 그 안의 입력, 포커스, 크기 조정은 확인하지 않음 |

리포지토리의 지원 매트릭스에서 읽은 것이며 이 페이지를 위해 샘플을 실행하지는 않았습니다. "서식 있는 텍스트를 공유한다"는 것은 텍스트 스택의 설계이며 따로 확인하지 않았습니다.

## 대규모 프로그램이 매일 사용합니다 {#used-every-day-by-a-large-program}

OpenDevelop은 큰 WPF 프로그램입니다. 도킹, 코드 편집기, 디자이너, 터미널, 디버거, 여러 도구 창이 있는 IDE입니다. Windows, macOS, Linux에서 OpenAvalon 위에서 실행되며, 자체 테스트가 실제 IDE를 시작해 조작합니다. Windows와 Linux에서는 지속적 통합에서, macOS에서는 개발자의 Mac에서 실행됩니다. 따라서 레이아웃, 입력, 텍스트, 팝업, 창의 문제는 OpenDevelop에서 먼저 드러나고 OpenAvalon에서 수정됩니다. 이는 프레임워크 자체 샘플보다 더 많이 사용되는 것입니다. 그렇다고 각 대상에서 자신의 프로그램을 시험하는 일을 대신하지는 않습니다.

## OpenAvalon이 제공하는 것 {#what-openavalon-provides}

OpenAvalon은 데스크톱에서 WPF와 Windows Forms 프로그램을 실행하는 것 외에 다음을 제공합니다.

| 기능 | 얻는 것 | 상태 |
|---|---|---|
| XAML 소스 생성기 | XAML을 코드로 컴파일하며, 데이터 형식이 제공되는 곳에서는 형식화된 바인딩 경로 지원 | Windows, macOS, Linux, iOS, Android에서 실행됨 |
| C#, Visual Basic, F# 모두 | SDK가 세 언어 모두에 시작 코드를 제공합니다. XAML 소스 생성기는 Visual Basic은 Visual Basic을 쓰는 같은 생성기로, F#은 MSBuild 도구로 지원합니다. F# 경로에는 C# 식과 Hot Reload가 없습니다 | F#, 그리고 생성기와 컴파일된 XAML(BAML)을 사용하는 Visual Basic의 샘플은 macOS, Windows, Linux(x64 및 ARM64)에서 창이 열립니다. 올바르게 그려지는지는 macOS에서만 확인했습니다 |
| NativeAOT | 지원되는 애플리케이션 경로에 대한 컴파일된 XAML과 네이티브 게시 | Apple Silicon의 macOS에서의 프로토타입. iOS에서는 앱을 미리 컴파일해 시뮬레이터와 iPad 한 대에서 실행했습니다. 다른 곳은 계획 중입니다. 모든 WPF 기능이 트리밍이나 AOT와 함께 작동하지는 않습니다 |
| 모바일 | 공유 애플리케이션을 실행하는 iOS 및 Android 헤드 | iOS 시뮬레이터와 Android 에뮬레이터에서 실행했으므로 휴대폰은 미리 보기입니다. Android 장치의 프레임 페이싱과 서명된 스토어 빌드는 시험하지 않았습니다 |
| 브라우저 | 브라우저 헤드: .NET 11의 WebAssembly에서 WebGPU 캔버스에 같은 WPF 뷰를 표시하며, 게시에는 Mono AOT를 사용합니다. 입력, 클립보드, 터치, 마우스 커서, 입력기(TextCore를 통해)는 페이지에서 전달됩니다 | 미리 보기. 헤드에는 접근성, 웹 뷰, 인쇄, 파일 대화 상자, Windows Forms가 없습니다. macOS의 Chromium과 Safari, iPhone의 Safari에서 시험했습니다(Mono AOT와 Brotli로 첫 프레임까지 약 12초). `wasm-tools` 워크로드와 WebGPU 및 WebAssembly exnref를 지원하는 브라우저(Chrome 137 이상)가 필요합니다. 시험하지 않음: Firefox, 실제 Android 휴대폰, GPU가 있는 Linux 데스크톱. 브라우저에는 시스템 글꼴이 없으므로 중국어, 일본어, 한국어용 애플리케이션은 자체 글꼴을 제공합니다 |
| 웹 콘텐츠 | 시스템의 웹 뷰를 사용하는 `WebBrowser` 컨트롤 | macOS, iOS, Android에서 작동하며 Linux에서는 작동하지 않습니다. `Document`가 없으며, 페이지는 창에서 WPF가 그리는 모든 것 위에 놓입니다 |
| WebView2 | 시스템의 웹 뷰 위의 `OpenAvalon.Web.WebView2.*`(Core, WPF, Windows Forms)로 제공하는 Microsoft 네임스페이스의 WebView2 API. Microsoft API의 일부(코어의 127개 형식 중 37개)이므로 그 일부만 사용하는 코드만 변경 없이 컴파일됩니다. WPF와 Windows Forms의 `WebBrowser`가 이 위에서 실행됩니다 | preview.199부터: macOS, iOS 시뮬레이터, Android 에뮬레이터, Windows(x64 및 ARM64)에서 쿠키, 호스트 객체, 권한, 다운로드, 새 창 지원. Windows에서 WPF 샘플은 42개 검사 중 40개를 통과했습니다. 실패한 두 개는 다운로드에 관한 것으로, 포함되어 있지만 완전히 검사하지 않았습니다. Windows Forms 컨트롤은 Windows에서 시험하지 않았습니다. Linux나 브라우저용 백엔드는 없습니다 |
| 클립보드와 끌어서 놓기 | WPF와 Windows Forms에서 다른 프로그램과 교환하는 텍스트, HTML, RTF, 이미지, 파일, 자체 형식 | 12.0.0-preview.225부터 Windows, macOS, Linux에서. 휴대폰과 브라우저에서는 다른 프로그램과의 끌기가 작동하지 않습니다. 제한은 [OpenAvalon 메모](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md)에 있습니다. Windows에서 WPF 및 Windows Forms 프로그램으로 시험함: 캡처 도구에서 이미지 붙여넣기, 파일 탐색기에서 파일 끌어다 놓기. 다른 형식, 프로그램 밖으로 끌기, macOS, Linux는 시험하지 않았습니다 |
| WPF의 인쇄 | macOS와 Linux는 CUPS, iOS와 Android는 시스템의 인쇄 화면 | 해당 시스템에서 실행함. Windows Forms는 Windows에서만 인쇄합니다 |
| 접근성 | WPF 자동화 피어에서 네이티브 접근성 API로의 플랫폼 브리지 | Windows, macOS, iOS, Android에서는 부분적이며 Linux와 브라우저에는 없습니다. 아직 어떤 화면 읽기 프로그램도 검증하지 않았습니다. 지원하는 보조 기술로 시험하세요 |
| `WindowsFormsHost` | WPF 안에 Windows Forms 호스팅 | macOS와 Linux(arm64)에서 작동. Windows에서는 호스팅된 폼이 표시되며, 입력, 포커스, 크기 조정은 확인하지 않음 |

최신 샘플과 시험한 구성은 [OpenAvalon 리포지토리](https://github.com/lextudio/openavalon/tree/main/samples)를 참조하세요.

## 패키지 받기 {#get-the-packages}

[OpenAvalon 패키지 사용](use-openavalon.md)에서 패키지 소스, SDK 버전, XAML 소스 생성기를 설명합니다.

## 문제 보고 {#report-a-problem}

[OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose)에 이슈를 여세요. 패키지 버전, 운영 체제와 아키텍처, 문제를 재현하는 작은 프로그램을 포함해 주세요.
