# Android SDK와 에뮬레이터

OpenDevelop의 두 창이 Android 도구를 다룹니다. **Android SDK 관리자**는 Android SDK의 구성 요소를 설치하고 제거하며, **장치 관리자**는 Android 에뮬레이터를 포함하여 디자이너가 대상으로 할 수 있는 장치를 나열합니다. 둘 다 Android SDK의 명령줄 도구(`sdkmanager`, `avdmanager`)를 시작하고 그 보고 내용을 표시합니다.

이 창들은 아래에 적은 대로, 이미 `~/Library/Android/sdk`에 설치된 Android SDK가 있는 macOS(Apple Silicon)에서 OpenDevelop 5.9.8과 6.0.0 테스트 버전으로 시험했습니다. Windows와 Linux는 시험하지 않았습니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## 창 열기 {#open-the-windows}

두 항목 모두 **도구** 메뉴에 있습니다. **Android SDK 관리자...**와 **장치 관리자...**입니다.

## 어떤 Android SDK를 사용하는가 {#which-android-sdk-is-used}

IDE의 빌드와 디버깅은 같은 SDK를 사용합니다. IDE는 다음 중 첫 번째를 사용합니다.

1. 프로젝트가 설정한 경우 `AndroidSdkDirectory`.
2. IDE를 시작할 때의 환경 변수 `AndroidSdkDirectory`.
3. Android SDK 관리자에서 선택한 폴더.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. 시스템의 일반적인 폴더(예: macOS의 `~/Library/Android/sdk`).

항목 3~6의 폴더 중 `platform-tools/adb`가 없거나 `platforms`가 없는 폴더는 건너뛰며, 이를 알리는 메시지는 없습니다. 명령줄 빌드는 SDK 관리자의 선택을 읽지 않습니다.

Apple Silicon의 macOS에서 SDK 설정이 없는 새 Android 앱은 IDE에서는 빌드되었지만, 같은 컴퓨터의 명령줄 `dotnet build`는 XA5207로 실패했습니다. 위의 순서나 디버깅은 시험하지 않았습니다.

## Android SDK 관리자 {#android-sdk-manager}

![Android SDK 관리자 창](../../manual/images/android-sdk-manager.png)

창의 제목은 **Android SDK 및 도구**입니다. 위에서 아래로 다음과 같습니다.

- **Android SDK Location**은 드롭다운 목록이 있는 상자이며, **...** 단추로 폴더를 찾아봅니다. 시험에 사용한 `~/Library/Android/sdk`의 SDK는 설정 없이 찾았습니다.
- **플랫폼** 및 **도구** 탭. 각각 Name, 버전, 크기, 상태 열이 있는 트리입니다. 트리 위의 안내에는 "Check or uncheck items to install or remove."라고 적혀 있습니다.
- 왼쪽 아래의 단추(예: "2 Updates Available"), "Install: 0" 카운터, **변경 내용 적용** 단추. 아무것도 선택하지 않은 스크린샷에서는 **변경 내용 적용**이 흐리게 표시됩니다.

**플랫폼** 탭에는 API 수준마다(예: "API Level 36", "Android 15.0 (API 35)") 노드가 하나씩 있고, 미리 보기마다 노드가 있습니다. 확인란의 채워진 사각형은 노드 아래 패키지 중 일부만 설치되어 있다는 뜻입니다.

시험한 컴퓨터에서 도구는 613개의 패키지를 나열했고 그중 13개가 설치되어 있었습니다. 플랫폼 3개, Build-Tools 버전 4개, Platform-Tools, Command-line Tools 버전 2개, Emulator, 시스템 이미지 1개, NDK 1개입니다. 목록을 읽는 데 몇 초가 걸립니다.

### 패키지 설치 및 제거 {#install-and-remove-packages}

패키지를 선택하거나 설치된 패키지의 선택을 해제하고 **변경 내용 적용**을 누릅니다. 설치가 진행되는 동안 상태 열에는 "설치 예정"이 표시된 다음 "설치됨"이 표시되었습니다. 제거할 때의 텍스트는 보지 못했습니다.

작은 패키지 `sources;android-30`("Sources for Android 30")으로 시험했습니다. "설치 예정"이 표시된 다음 약 20초 후에 "설치됨"이 표시되었고, `~/Library/Android/sdk/sources/android-30` 폴더가 생겼습니다. 같은 방법으로 다시 제거했더니 폴더가 없어졌습니다. 이는 6.0.0 테스트 버전에서 한 것입니다. OpenDevelop 개발자에 따르면 5.9.8에서는 패키지 설치가 "Broken pipe"로 실패할 수 있습니다. 5.9.8에서는 시험해 보지 않았습니다. 더 큰 패키지와 시스템 이미지는 시험하지 않았습니다.

시험하지 않은 것: **도구** 탭, **...** 단추, 다른 SDK 위치 선택, "Updates Available" 단추.

## 장치 관리자 {#device-manager}

![장치 관리자 창](../../manual/images/android-device-manager.png)

창의 제목은 **장치 관리**입니다. 모든 종류의 장치를 하나의 목록에 표시합니다.

- **이 컴퓨터**,
- **iOS 시뮬레이터**와 그 런타임 및 상태,
- **Android 에뮬레이터**와 그 API 수준 및 상태.

목록 위의 줄은 각 원본이 준비되었는지 알려 줍니다(예: "iOS simulators: ready   Android emulators: ready"). Android 에뮬레이터 목록은 창을 연 뒤 몇 초 후에 나타납니다. 창은 `avdmanager list avd`를 실행해 목록을 읽습니다. 시험한 컴퓨터에서는 존재하는 가상 장치 하나인 `maui_preview_35`가 런타임 "Android API 35", 상태 Shutdown으로 표시되었습니다. `avdmanager`도 같은 장치를 나열하는 것을 확인했습니다.

오른쪽의 단추는 **시작**, **중지**, **편집...**, **삭제...**, **선택기에서 숨기기**, 그다음 **New iOS simulators...**와 **새 Android 에뮬레이터...**, 그리고 **새로 고침**입니다. 앞의 다섯 개는 선택한 줄에 작동하며, 선택한 것이 없으면 흐리게 표시됩니다. **새로 고침**은 모든 원본을 다시 읽습니다. 시험해 보니 목록은 그대로였습니다.

시험에서 마우스로 줄을 선택할 수 없었으므로 **시작**, **중지**, **편집...**, **삭제...**, **선택기에서 숨기기**는 시험하지 않았습니다.

### 새 Android 에뮬레이터 {#new-android-emulator}

![Create Android Virtual Device 창](../../manual/images/android-new-emulator.png)

**새 Android 에뮬레이터...**는 **Create Android Virtual Device** 창을 엽니다.

- 왼쪽: **이름**, **Base Device**, **프로세서**, **OS**, 그리고 **Google API**와 **Google Play 스토어** 확인란.
- 가운데: 각 속성과 값의 표(Battery, 카메라, CPU 코어, GPS, GPU 에뮬레이션 모드, LCD 밀도, Memory (RAM), SD 카드 크기 등), 각 행 끝의 제거 단추, 그리고 더 추가하기 위한 **Add Property**와 **추가** 단추.
- 오른쪽: **세부 정보**.
- 아래쪽의 **취소**와 **저장**.

시험에서 창이 열렸을 때 **Base Device**와 **OS** 상자는 비어 있었고, Mac의 프로세서가 arm64이고 설치된 시스템 이미지가 arm64용인데도 **프로세서**에는 `x86_64`가 표시되었습니다. 설치된 이미지는 `arm64-v8a` 하나뿐이었으며, 창이 이를 제공하는지는 확인하지 않았습니다. 폼을 채우거나 **저장**을 누르거나 에뮬레이터를 시작하지 않았습니다.

## 시험하지 않은 것 {#what-was-not-tried}

- 가상 장치 만들기, 편집, 시작, 중지, 삭제.
- Windows와 Linux의 장치 관리자, 그리고 macOS 이외 시스템의 Android SDK 관리자.
- 에뮬레이터나 휴대폰에서 프로그램 실행.
