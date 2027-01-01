# 옵션 창

**도구 > 옵션**은 OpenDevelop의 설정 창을 엽니다. 왼쪽 트리에 페이지가 범주별로 나열되고, 선택한 페이지가 오른쪽에 표시됩니다. 이 설명서에서 **도구 > 옵션 > 텍스트 편집기 > 일반**은 창을 열고 **텍스트 편집기**, 그다음 **일반**을 선택한다는 뜻입니다.

어떤 페이지가 보이는지는 시스템과 설치된 [추가 기능](addins.md)에 따라 다릅니다. 예를 들어 **macOS Window**는 macOS에만 있습니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
IDE에서 단계를 따라가려면 따라 하기를 사용하세요: [OpenDevelop 알아보기](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## 일반 {#general}

| 페이지 | 설정하는 것 |
|---|---|
| **사용자 인터페이스 언어** | 메뉴와 창의 언어. 6.0.1부터는 목록의 각 언어가 자기 언어로 된 이름을 가집니다. 6.0.2부터는 [메뉴 줄의 단추](installation.md#language-of-the-ide)에서도 같은 선택을 할 수 있습니다. |
| **모양** | 시각 스타일, 상태 표시줄과 도구 모음, 문서 탭의 위치. |
| **IDE 테마** | 창의 밝은, 어두운, 파란 테마. [글꼴, 색, 테마](appearance.md) 참조. |
| **키보드** | 바로 가기 키와, 6.0.1부터는 키 구성표. [바로 가기 키](shortcuts.md) 참조. |
| **프로젝트와 솔루션** | 프로젝트 빌드 방식. [빌드](building.md#build-options) 참조. |
| **.NET SDK** | 프로젝트를 빌드, 디버그, 테스트하는 SDK. [OpenDevelop 설치](installation.md#choose-the-net-sdk) 참조. |
| **읽기/저장** | 사용자 데이터 로드, IDE 밖에서의 변경 감지, 기본 파일 인코딩, 삭제한 파일을 [휴지통](projects.md#delete)에 넣을지 여부. |
| **출력창** | **출력** 패널의 형식, 자동 줄 바꿈, 글꼴. |
| **작업 목록** | **작업 목록** 패널이 모으는 주석 태그. |
| **업데이트** | 새 버전 확인. [OpenDevelop 설치](installation.md#updates) 참조. |

새 **사용자 인터페이스 언어**는 메뉴 모음, 패널 제목, 상태 표시줄, 어셈블리 브라우저, **채팅** 패널에 다시 시작하지 않아도 적용됩니다. macOS에서 영어, 중국어 간체, 일본어 사이를 전환해 보았습니다. 상태 표시줄에 이미 표시된 제한 모드 메시지와 **단위 테스트** 패널의 합계처럼 일부 텍스트는 다시 시작할 때까지 이전 언어로 남습니다.

**macOS Window**와 **터미널**은 [글꼴, 색, 테마](appearance.md)에 설명되어 있습니다. 이 범주에는 **미리 보기 기능**도 있습니다.

## 코드 작성 {#coding}

**코드 생성**, **표준 헤더 편집**, **코드 템플릿**. 템플릿은 [코드 편집](editor.md#code-templates)에 설명되어 있습니다.

## 텍스트 편집기 {#text-editor}

**코드 자동 완성**, **일반**, **표시자와 눈금자**, **동작 방식**은 [코드 편집](editor.md#display-options)에 설명되어 있습니다. **구문 테마**와 **구문강조**는 [글꼴, 색, 테마](appearance.md)에 설명되어 있습니다. 이 범주에는 **글꼴 및 색**, **XML 옵션**, **XML 스키마**, **WPF 편집기**도 있습니다.

## 도구 {#tools}

**iOS 서명**, **Android 서명**, **Windows 서명**은 팀, 키, 인증서를 보관합니다. [프로그램 게시](publishing.md#signing)와 [iOS 앱 서명](ios-apps.md#sign-the-app)을 참조하세요.

**외부 도구**는 OpenDevelop에서 시작하는 프로그램을 나열합니다. **서비스 참조**는 서비스 참조를 만드는 도구의 경로를 설정합니다. **단위 테스트**에는 [단위 테스트 패널](unit-testing.md)의 옵션이 있습니다.

## 패키지 관리 {#package-management}

**일반**과 **패키지 소스**. [빌드](building.md#packages)를 참조하세요.

## 추가 기능 {#addins}

**일반**과 **신뢰하는 리포지토리**. [추가 기능](addins.md)을 참조하세요.

## 디버깅 {#debugging}

**일반**에서는 저장할 때마다 Hot Reload 변경을 적용할 수 있습니다. [디버깅](debugging.md#change-code-while-it-runs)을 참조하세요. 이 범주에는 **기호**도 있습니다.

## 디자이너와 버전 관리 {#designers-and-version-control}

**Windows 폼 디자이너**에는 **일반**, **격자 옵션**, **지역화 모델** 페이지가 있습니다. **디자이너 캔버스**에는 WPF 디자이너의 옵션이, **Git AddIn**에는 Git 명령의 옵션이 있습니다. [시각적 디자이너](designers.md)와 [Git](git.md)을 참조하세요.
