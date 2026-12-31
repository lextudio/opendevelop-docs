# UI 프레임워크

OpenAvalon은 익숙한 WPF 프로그래밍 모델을 데스크톱, 모바일, 브라우저 대상에 제공합니다. OpenDevelop 자체도 OpenAvalon을 사용해 WPF 기반 IDE를 Windows, macOS, Linux에서 실행합니다. OpenAvalon 패키지는 미리 보기 릴리스이므로 릴리스를 계획하기 전에 각 대상에서 애플리케이션을 시험하세요.

각 플랫폼에서 무엇을 제공하는지는 [OpenAvalon 살펴보기](/ko/openavalon/)를 참조하세요.

## 여기에서 시작 {#start-here}

1. [첫 번째 OpenAvalon 프로그램](first-program.md): 작은 프로그램을 만들어 자신의 시스템에서 실행합니다.
2. [WPF 또는 Windows Forms 프로그램 마이그레이션](migrating.md): 기존 프로젝트를 단계별로 바꿉니다.
3. [OpenAvalon](openavalon.md): XAML 컴파일, 모바일과 브라우저 호스트, 접근성, 인쇄를 포함해 제공하는 것.
4. [OpenAvalon 패키지 사용](use-openavalon.md): 패키지 소스를 추가하고 XAML 소스 생성기를 켭니다.

## 구성 요소 {#what-it-is-made-of}

OpenAvalon은 WPF 프로그램과 Windows Forms 프로그램을 Windows, macOS, Linux에서 실행하고, WPF 프로그램을 iOS, Android, 그리고 브라우저의 WebAssembly에서 실행합니다. 프로그램은 WPF, Windows Forms 또는 둘 다 사용할 수 있습니다. 그 아래의 그래픽 엔진은 Metal, Vulkan 또는 Direct3D 12로, 브라우저에서는 WebGPU로 그립니다. 보통 구성 요소를 직접 고를 필요는 없습니다. `OpenAvalon.Sdk`가 가져옵니다.

OpenAvalon은 OpenDevelop처럼 LeXtudio가 유지 관리합니다. 자체 코드는 [MIT 라이선스](https://github.com/lextudio/openavalon/blob/main/LICENSE)를 사용하며, [타사 고지](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md)에 포함된 프로젝트와 라이선스가 나열되어 있습니다.

## 출처 {#where-it-comes-from}

OpenAvalon은 Wiesław Šoltés의 오픈 소스 프로젝트 세 가지(LibreWPF, LibreWinForms, ProGPU)의 코드를 모읍니다. 이들은 MIT 라이선스이며 감사드립니다. LeXtudio는 자체 설계 작업과 패치를 더하고, 이 프로젝트들의 새 작업을 가져오고, 변경을 다시 제공하며, 서로 맞는 패키지를 게시합니다.

## Microsoft의 WPF 및 Windows Forms와 비교 {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| 시스템 | Windows | Windows, macOS, Linux |
| 상태 | 지원 제품 | 미리 보기 |
| .NET SDK의 일부 | 예 | 아니요, 프로젝트 파일이 `OpenAvalon.Sdk` 패키지를 지정 |
| 인쇄와 접근성 | 예 | 배포판과 플랫폼에 따라 다름. [OpenAvalon](openavalon.md) 참조 |

OpenDevelop은 둘 다 작동합니다. 새 프로젝트라면 프로그램이 주로 Windows용이더라도 `OpenAvalon.Sdk`로 시작하는 것을 고려하세요. OpenDevelop에서 가장 잘 작동합니다. 프로젝트 템플릿이 포함되어 있고, 디자인 뷰가 Windows, macOS, Linux에서 작동하며, 나중에 다른 시스템에서도 프로그램을 실행할 수 있습니다. [첫 번째 OpenAvalon 프로그램](first-program.md)이 시작 방법을 보여 줍니다.

미리 보기가 아니라 지원 제품이 필요하면 Microsoft 버전을 선택하세요. 이를 사용하는 프로젝트의 디자인 뷰는 Windows에서만 사용할 수 있습니다.

## 도움 받기 {#getting-help}

질문, 아이디어, 버그 보고는 IDE에 관한 것이든 OpenAvalon에 관한 것이든 모두 [OpenDevelop의 GitHub 이슈](https://github.com/lextudio/OpenDevelop/issues)로 환영합니다. 패키지 버전, 운영 체제와 아키텍처, 문제를 재현하는 작은 프로그램을 포함해 주세요.
