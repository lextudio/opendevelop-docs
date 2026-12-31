# OpenDevelop, 2026년부터

## 재시작 {#the-restart}

LeXtudio는 2026년 7월 3일에 SharpDevelop을 포크했습니다. 같은 날 Lex Li의 첫 커밋은 첫 프로젝트들을 .NET 11로 옮기고 Windows Forms를 제거하기 시작했습니다. 포크는 git 기록 전체를 유지하므로, SharpDevelop 팀의 작업이 여전히 그 안에 보입니다.

버전 번호도 이어집니다. OpenDevelop의 첫 릴리스는 SharpDevelop 5.1 다음의 5.2였습니다.

OpenDevelop은 MonoDevelop이 아니라 SharpDevelop을 이어 갑니다. MonoDevelop 계열은 dotdevelop에서 별도로 이어지고 있습니다. [MonoDevelop, 별개의 계열](sharpdevelop.md#monodevelop-a-separate-line)을 참조하세요.

그 계열을 살려 두는 어려움은 2026년 재시작 전부터 있었습니다. Microsoft는 2020년 1월에 공개 MonoDevelop 리포지토리의 개발을 끝냈고, 커뮤니티가 dotdevelop으로 이어 갔습니다. 이후 Microsoft는 2023년에 Visual Studio for Mac의 사용 중지를 발표했고, 지원은 2024년에 종료되었습니다([Microsoft 발표](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). 별개의 사건이지만, 이 도구 계열에 의존하던 개발자들은 점점 좁아지는 앞길을 마주하게 되었습니다. Lex Li는 SharpDevelop 코드베이스로 돌아오기 전에 dotdevelop에서 작업했습니다. 그 [GTK 현대화][gtk3]는 끝나지 못했고, Mono 의존성 때문에 MSBuild를 업데이트하기도 더 어려웠습니다. 디버거도 또 다른 제약이었습니다. Microsoft가 vsdbg 라이선스를 지정된 제품으로 제한했기 때문에, Lex Li는 2019년에 Samsung의 오픈 소스 netcoredbg를 MonoDevelop에 연결했습니다([Lex Li의 글](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [라이선스 설명](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop와 Project Roma {#unodevelop-and-project-roma}

LeXtudio의 이전 실험 두 가지는 WPF 대신 [Uno Platform](https://platform.uno)을 사용했습니다. 시작할 당시에는 macOS와 Linux용 오픈 소스 WPF가 없었습니다.

- [Project Roma][roma]는 ILSpy와 Uno Platform을 기반으로 한 Windows 및 macOS용 어셈블리 브라우저 겸 디컴파일러였습니다. 2026년 8월 13일에 보관 처리되었으며 OpenDevelop으로 대체되었다고 표시되어 있습니다. 그 아이콘은 지금 [OpenDecompile](../tools/opendecompile.md)의 아이콘입니다.
- [UnoDevelop][unodevelop]는 2026년 7월에 시작한 SharpDevelop의 Uno Platform 이식판이었습니다. MonoDevelop(T4와 NuGet 확장)과 XAML Studio의 MIT 라이선스 코드도 사용했습니다. 2026년 8월 30일에 보관 처리되었습니다.

Wiesław Šoltés는 2026년 7월 4일에 LibreWPF를 발표했습니다([발표][librewpf-announce]). 덕분에 SharpDevelop의 WPF 사용자 인터페이스를 유지할 수 있었으므로, OpenDevelop은 SharpDevelop을 LibreWPF로 옮겼고, 몇 주 동안 두 프로젝트가 나란히 진행되었습니다. UnoDevelop의 [동기화 기록][unosync]에는 "UI가 없는 서비스와 계약은 먼저 OpenDevelop으로 옮긴 다음 UnoDevelop에 다시 연결한다"라는 규칙이 있습니다. Microsoft.Testing.Platform으로 단위 테스트를 찾고 실행하는 서비스가 그렇게 OpenDevelop에 들어왔고, 사용자 인터페이스가 없는 다른 서비스도 같은 방식으로 공유되었습니다. 이 작업은 UnoDevelop이 끝난 뒤에도 OpenDevelop에 남았습니다.

## 크로스 플랫폼이 되기 {#becoming-cross-platform}

WPF가 Windows에서만 실행되므로 SharpDevelop은 Windows 프로그램이었습니다. OpenDevelop은 WPF와 Windows Forms를 해당 시스템에 가져다주는 [LibreWPF](https://github.com/wieslawsoltes/LibreWPF)와 [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms)를 사용해 macOS와 Linux에서 실행됩니다. [UI 프레임워크](../ui-framework/README.md)를 참조하세요.

LibreWPF와 LibreWinForms는 Wiesław Šoltés의 프로젝트입니다. LibreWPF는 레이아웃, 컨트롤, 바인딩, XAML 등 WPF의 관리 코드 부분을 유지하고, Windows 전용 렌더링을 WebGPU로 그리는 [ProGPU][progpu]로 대체합니다([LibreWPF README][librewpf-arch]). 초기 버전에는 IDE라면 곧바로 마주치는 결함이 많았습니다. 2026년 7월에 Lex Li는 macOS에서 하위 메뉴가 열리지 않는 문제([#1][lw1]), 아이콘 누락([#12][lw12]), 도킹 창([#26][lw26]), 창 포커스([#43][lw43]) 등을 보고했습니다. LeXtudio는 이런 결함을 자체 분기에서 고치고 업스트림에 수정안을 제안했습니다. 예를 들어 Wiesław Šoltés는 2026년 8월 12일에 ProGPU의 선 배율 조정 수정([#86][pg86])을, 2026년 10월 11일에 LibreWPF의 macOS에서 중국어, 일본어, 한국어 글꼴 대체(fallback) 처리([#262][lw262])를 병합했습니다. 2026년 8월에 Lex Li는 LeXtudio에서 [OpenAvalon][openavalon]을 시작했습니다. OpenAvalon은 LibreWPF, LibreWinForms, ProGPU 소스를 조율하고, OpenDevelop이 사용하는 버전을 맞춘 OpenAvalon 패키지 세트를 게시합니다. OpenAvalon 분기의 변경 사항은 업스트림 LibreWPF에 포함되지 않습니다.

다른 부분들은 오늘날 .NET 세계에서 사용하는 도구로 대체되었습니다.

- C#과 Visual Basic을 이해하기 위해 NRefactory 대신 Roslyn
- 기존 테스트 실행기 대신 Microsoft.Testing.Platform
- 기존 디버거 대신 Debug Adapter Protocol을 통한 SharpDbg
- 하나에 결함이 생겨도 IDE가 멈추지 않도록 자체 프로세스에서 실행되는 디자이너

MonoDevelop도 Microsoft가 Roslyn을 오픈 소스로 만든 뒤에 NRefactory에서 Roslyn으로 옮겼습니다(Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, 16장, 중국어).

[SharpDbg][sharpdbg]는 Matt Parker가 전부 C#으로 작성한 Windows, macOS, Linux용 오픈 소스 .NET 디버거입니다. 2025년 12월에 자신의 IDE인 SharpIDE를 위해 시작했으며, `DebuggerDisplay`와 `DebuggerTypeProxy`로 변수를 표시합니다. OpenDevelop은 자체 변경을 더한 LeXtudio의 [포크](https://github.com/lextudio/sharpdbg)를 사용합니다. 디버그할 프로그램을 시작하는 LeXtudio의 첫 변경은 2026년 1월 25일에 SharpDbg에 병합되었습니다([#6][sd6]). 이후 여러 변경은 Matt Parker가 main 분기에 직접 구현했습니다([예][sd65]).

SharpIDE와 원래의 SharpDbg는 별도의 프로젝트로 남아 있습니다. LeXtudio의 SharpDbg 포크는 모바일 디버깅과 관리/네이티브 혼합 디버깅을 포함해 OpenDevelop용 기능을 추가했습니다. 각 유지 관리자가 스스로 우선순위를 정하며, [업스트림 리포지토리](https://github.com/MattParkerDev/sharpdbg)와 [포크](https://github.com/lextudio/sharpdbg)는 별도의 기록을 유지합니다.

디컴파일러는 SharpDevelop 팀의 일부로 시작한 ILSpy 팀의 작업인 ILSpy 엔진입니다.

일부는 SharpDevelop에서 시작했던 프로젝트인 MonoDevelop에서 가져왔습니다. README는 OpenDevelop이 기반으로 하는 프로젝트로 MonoDevelop과 Visual Studio for Mac을 언급하며([README][readme]), [타사 고지 사항][notices]에는 각 패키지와 라이선스가 적혀 있습니다. Xamarin이 Visual Studio for Mac에도 가져왔던 Visual Studio 편집기 API(*.NET 传奇*, 1권, 16장)는 Microsoft의 MIT 라이선스 소스에서 빌드합니다. 아직 없는 것은 [기술 노트][editor-gap]에 정리되어 있습니다. 도킹 창은 Adolfo Marinucci가 만든 [AvalonDock][avalondock]을 별도로 유지 관리하는 포크에서 사용합니다.

## 더 넓은 열린 플랫폼 {#a-broader-open-platform}

WPF 워크벤치를 유지한 것은 시작에 불과했습니다. OpenAvalon은 이제 `OpenAvalon.Sdk`와 그에 맞는 시험판 패키지를 게시하며, 선택적으로 사용하는 XAML 소스 생성기를 추가합니다. 예제에는 macOS ARM64 Native AOT 애플리케이션이 있습니다. 프로젝트는 결과와 함께 그 AOT 하위 집합 밖의 기능도 기록합니다([OpenAvalon README][openavalon]).

OpenDevelop은 T4 구성 요소 같은 MonoDevelop의 작업을 재사용하고, Roslyn, Visual Studio 편집기 API, [CPS shim이 있는 .NET 프로젝트 시스템](https://github.com/lextudio/cps-shims) 같은 열린 Microsoft 프로젝트를 기반으로 합니다. 디버거는 Debug Adapter Protocol로 연결합니다. 선택적인 [HTML 언어 서버](../manual/html-intellisense.md)는 VS Code 계열에서 온 것으로 별도로 설치합니다. 이들은 각자 작성자, 버전, 라이선스를 가진 별개의 프로젝트이며, Visual Studio 전체가 오픈 소스라는 주장이 아닙니다. SharpDevelop 워크벤치와 함께, 이들은 옛 IDE만 이식하는 것보다 훨씬 넓은 기반을 프로젝트에 제공했습니다([타사 고지 사항][notices]; [편집기 API 작업][editor-gap]).

작업은 데스크톱을 넘어섰습니다. 2026년 12월 문서 기준으로 OpenDevelop에는 [Chromium 브라우저 미리 보기](../features/mobile-and-web.md)가 있으며, iPad와 Android 태블릿용 IDE 빌드를 개발 중입니다. 이는 데스크톱 IDE로 iOS 및 Android *용* 앱을 빌드하고 디버그하는 것([모바일 개발](../features/mobile.md))과는 별개입니다. 개발 과정에서 C# 및 XAML Hot Reload와 [관리/네이티브 혼합 디버깅](../manual/debugging.md#native-code)도 생겼습니다. 후자는 Windows x64용으로 문서화되어 있으며 이 모드에서는 Hot Reload를 사용할 수 없습니다. Hot Reload는 대상과 구성에 따라 다르며, 브라우저 미리 보기는 지원하지 않습니다. 태블릿과 브라우저 경로에는 자체 릴리스 및 테스트 한계가 있으며, 연결된 페이지에 기록되어 있습니다.

Lex Li는 OpenAvalon의 발전도 이끌며, LibreWPF 포크를 유지 관리하고 OpenDevelop과 함께 릴리스를 조율합니다. 덕분에 IDE와 그 UI 기반을 함께 바꿀 수 있습니다. Lex Li에게 이는 개방성에 관한 선택입니다. 개발자는 자신의 도구가 의존하는 계층을 살펴보고, 고치고, 유지할 수 있어야 한다는 것입니다. Lex Li는 이것이 Avalonia의 상업 생태계에 의존하는 것보다 OpenDevelop 생태계에 더 많은 자유와 유연성을 준다고 봅니다. Avalonia 자체는 MIT 라이선스이고, 그 생태계에는 상업용 도구가 있으며 개별 제품에는 고유한 라이선스가 있습니다. OpenDevelop의 답은 열린 IDE, 디버거, UI 기반을 함께 제공하고, 이를 계속 유지 관리할 책임을 지는 것입니다.

이 조합은 .NET 생태계의 오랜 빈틈을 메웁니다. OpenDevelop 이전에도 오픈 소스 구성 요소는 있었습니다. Samsung의 [netcoredbg](https://github.com/Samsung/netcoredbg)는 .NET 디버거를 제공했고, MonoDevelop과 dotdevelop 같은 프로젝트는 IDE 계열을 이어 갔습니다. 그러나 살펴볼 수 있는 디버거와 UI 기반을 갖춘 완전하고 현대적인 크로스 플랫폼 .NET IDE를 만들고 유지하는 것은 여전히 어려웠고, 위에서 말했듯 Microsoft의 디버거는 지정된 제품만 사용할 수 있습니다. SharpDbg와 OpenDevelop은 그 이전 작업을 바탕으로 함께 이 빈틈을 채우는 데 도움을 줍니다. 하나는 독립적으로 발전할 수 있는 디버거를 제공하고, 다른 하나는 편집기, 프로젝트 시스템, 디자이너와 함께 그 디버거를 IDE에 담습니다.

netcoredbg의 개발 속도도 걱정거리가 되었습니다. Lex Li의 평가로는 개발이 느려졌습니다. 2026년 말에 기본 분기 기록을 확인했을 때, 나열된 최신 netcoredbg 커밋은 6월 19일이었고 SharpDbg의 것은 12월 15일이었습니다([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). 이 날짜는 그 시점의 공개 커밋을 설명할 뿐이며, 차이의 이유나 어느 프로젝트가 끝났다는 선언이 아닙니다. LeXtudio의 SharpDbg 포크는 OpenDevelop을 지원하기 위해 별도로 계속되었습니다.

이러한 개방성은 현실적인 필요에 답합니다. IDE에 의존하는 팀에게는 실행하는 방법만으로는 부족합니다. 플랫폼이 바뀌거나 결함이 작업을 막을 때, 문제를 이해하고 도구를 계속 쓸 수 있게 만드는 길이 필요합니다. OpenDevelop과 그 열린 기반이 있으면 개발자는 해당 라이선스에 따라 코드를 살펴보고, 수정을 제안하거나, 자체 변경을 유지할 수 있습니다. 이 작업에는 여전히 사람과 테스트가 필요하며, 업스트림 유지 관리자가 모든 기여를 받아들일 의무는 없습니다. 그러나 행동할 수 있다는 것은 부가 기능이 아니라 도구 가치의 일부입니다.

Visual Studio, Rider, C# Dev Kit에는 각자의 제품 약관이 있습니다. C# Dev Kit은 오픈 소스인 VS Code 소스 및 Microsoft의 C# 확장과 별개입니다([C# Dev Kit FAQ](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop은 열린 디버거와 UI 기반이 뒷받침하는, 열린 방식으로 유지 관리할 수 있는 .NET IDE가 데스크톱, 모바일, 브라우저 개발 전반에 여전히 필요하기 때문에 존재합니다.

## 릴리스 {#releases}

| 버전 | 날짜 | 주요 변경 |
|---|---|---|
| 5.2 | 2026년 8월 13일 | macOS와 Linux, Roslyn, 새 테스트 플랫폼, ILSpy 통합 |
| 5.3 | 2026년 8월 21일 | HTML, CSS, JavaScript, TypeScript; 자체 프로세스의 디자이너; Visual Studio 편집기 API |
| 5.4 | 2026년 8월 28일 | 추가 기능용 SDK; MewUI와 GTK 4용 디자이너 |
| 5.5 | 2026년 9월 2일 | 실험적 Windows 빌드 |
| 5.6 | 2026년 10월 17일 | 디자이너 개선, WPF용 향상된 XAML 파서 |
| 5.7 | 2026년 10월 30일 | 통합 터미널; x64 및 ARM64용 Linux 패키지 |
| 5.8 | 2026년 11월 12일 | 시작 프로필, Android 및 iOS 앱 디버깅, 장치 관리자, 새 NuGet 창 |
| 5.9 | 2026년 11월 15일 | .NET 11에서 실행; 이후 업데이트에서 Razor, `.editorconfig`, OpenMono 글꼴 추가 |
| 6.0 | 2026년 12월 | 새 [확장 API](../extensibility/README.md); SharpDevelop에서 물려받은 추가 기능 API는 사용 중단 |

모든 릴리스의 정보는 [릴리스 페이지](https://github.com/lextudio/OpenDevelop/releases)에 있습니다.

6.0은 OpenDevelop이 ILSpy를 사용하는 방식을 바꾸었습니다. 어셈블리는 **프로젝트** 패널에서 읽기 전용 프로젝트로 열리며, 디컴파일된 코드에 중단점을 설정할 수 있습니다(릴리스 후보의 [릴리스 정보][rc10]). 이 정보에는 제한 사항도 있습니다. .NET 11 런타임이 필요하고, .NET 10 프로젝트에는 옵션에서 선택한 .NET 10 SDK가 필요합니다. Linux에서는 "문제가 많을 수 있습니다". 디컴파일한 .NET Standard 어셈블리에서 저장한 프로젝트는 빌드하기 전에 직접 수정해야 할 수 있습니다. **프로젝트** 패널에는 어셈블리의 네임스페이스, 형식, 멤버가 나열됩니다([소스 없이 어셈블리 읽기](../manual/assemblies.md)). README는 OpenDevelop이 "아직 Visual Studio나 Rider를 완전히 대체하지는 못한다"라고 말합니다([README][readme]).

## 사람과 도구 {#people-and-tools}

Lex Li가 LeXtudio에서 OpenDevelop을 시작했지만, OpenDevelop이 실행되는 대부분의 기반은 다른 사람들의 작업입니다. SharpDevelop 팀, MonoDevelop 및 Visual Studio for Mac 개발자, ILSpy 팀, LibreWPF, LibreWinForms, ProGPU의 Wiesław Šoltés, SharpDbg의 Matt Parker, Roslyn 팀입니다. 각 프로젝트는 자체 라이선스와 유지 관리자를 둡니다.

작업에는 AI 코딩 도구를 사용합니다. 개발은 Anthropic의 Claude for Open Source 프로그램을 통해 지원받으며([README][readme]), 일부 커밋에는 Claude가 공동 작성자로 적혀 있습니다. 예를 들어 AvalonDock의 회전된 자동 숨기기 탭이 클릭에 반응하도록 한 ProGPU 수정([커밋][pg-claude])이 그렇습니다. 이런 표시는 도구가 도왔다는 뜻이지, 각 줄을 누가 썼는지 보여 주지는 않습니다. 도구는 낯선 코드를 읽고 변경을 시도하는 일을 빠르게 해 줍니다. 방향을 정하고 결과를 검토하고 테스트하는 것은 사람입니다.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
