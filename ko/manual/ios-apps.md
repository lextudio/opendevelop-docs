# iOS 앱: 빌드하고 시뮬레이터에서 실행하기

이 페이지에서는 템플릿에서 iOS 시뮬레이터까지 작은 iOS 앱을 따라 만듭니다. 먼저 명령줄로, 그다음 OpenDevelop의 **디버그**로 진행합니다. iOS 도구가 Xcode를 사용하므로 Mac이 필요합니다.

![iOS 시뮬레이터에서 실행 중인 템플릿 앱](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## 먼저 필요한 것 {#what-you-need-first}

- 라이선스에 동의하고 시뮬레이터를 설치하도록 한 번 연 **Xcode**가 설치된 Mac.
- .NET **iOS 워크로드**: `dotnet workload install ios`. `dotnet workload list`로 확인합니다.
- 시뮬레이터에는 OpenDevelop에 서명 ID나 Apple 계정이 필요 없습니다. 실제 장치에는 필요합니다. [iPhone 또는 iPad에서 디버그](#debug-on-an-iphone-or-ipad)를 참조하세요.

## 앱 만들고 빌드하기 {#create-and-build-the-app}

터미널에서:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

첫 번째 빌드는 약 1분이 걸렸습니다. Xamarin 설정 파일 `Settings.plist`가 더 이상 사용되지 않는다는 경고 하나가 출력되었지만 빌드는 성공했습니다. 앱은 `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`에 있습니다. Intel Mac에서는 `iossimulator-x64`를 사용합니다.

시뮬레이터에 직접 올리려면:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

앱에는 "Hello, iOS!"가 표시되었습니다.

## OpenDevelop에서 실행하기 {#run-it-from-opendevelop}

1. **파일 > 열기**를 선택하고 `IosApp.csproj`를 고릅니다. OpenDevelop은 그 옆에 `IosApp.sln`을 만듭니다.
2. **디버그 > iOS Simulator**에는 **자동**과 `xcrun simctl`이 나열하는 모든 시뮬레이터가 각 iOS 버전과 함께 있습니다. 부팅된 것에는 점이 있습니다. 하나를 고르거나 **자동**으로 둡니다.
3. **디버그 > 실행**(F5)을 선택합니다. **디버그** 출력에 빌드가 표시된 다음 "Installing on iPhone 17 (iOS 27.2)..."가 표시되고, 앱이 디버거가 연결된 상태로 시뮬레이터에서 시작됩니다.

**처음에는 인내심이 필요합니다.** **자동**에서 OpenDevelop은 한 번도 부팅한 적 없는 iOS 27.2의 iPhone 17을 골랐습니다. 앱이 나타나기 전 설치 단계가 약 5분 걸렸고, 그동안 **디버그** 출력에는 새로운 것이 표시되지 않았습니다. 이전에 부팅한 적이 있는 시뮬레이터와 두 번째 실행은 훨씬 빨랐습니다. 빌드만 7초가 걸렸습니다. 기다림이 걱정되면 첫 실행 전에 시뮬레이터를 직접 한 번 부팅하세요(`xcrun simctl boot ...` 및 `xcrun simctl bootstatus ... -b`).

## iPhone 또는 iPad에서 디버그 {#debug-on-an-iphone-or-ipad}

거기에서 앱은 Mac의 프로세스가 아니므로 디버거가 밖에서 연결할 수 없습니다. OpenDevelop은 작은 에이전트(`SharpDbg.IosAgent`)를 앱에 넣습니다. 에이전트는 앱 안에서 실행되며 USB 케이블이나 Wi-Fi로 IDE와 통신합니다.

**필요한 것.**

- 위의 모든 것과, Mac에 페어링한 장치. USB 케이블로 연결하거나 Mac과 같은 네트워크에 둡니다.
- Xcode가 로그인된 Apple 계정. 앱을 시험해 보는 데는 무료 계정으로 충분합니다. [앱 서명](#sign-the-app)을 참조하세요.

**단계.**

1. **디버그 > iOS 장치** 또는 도구 모음의 **실행** 옆 드롭다운에 `devicectl`이 아는 페어링된 장치가 시뮬레이터 옆에 나열됩니다. 점은 케이블이나 Wi-Fi로 연결할 수 있는 장치를 표시합니다. 장치를 선택합니다. 선택은 프로젝트와 함께 저장됩니다. 앱에 아직 장치용의 유효한 프로비저닝 프로파일이 없으면 F5를 누를 때 OpenDevelop이 [서명 방법](#sign-the-app)을 묻습니다.
2. F5를 누릅니다. OpenDevelop은 에이전트를 포함해 `ios-arm64`용 앱을 빌드하여 iOS SDK가 둘 다 서명하게 합니다. `devicectl`로 앱을 시작하고 에이전트에 연결합니다. 케이블이 꽂혀 있으면 케이블을 사용합니다. 앱의 출력은 **디버그** 패널에 나타납니다.
3. 중단점을 설정하고, 단계별로 실행하고, 변수를 살펴봅니다. **디버그 > 프로세스 종료**는 장치의 앱을 끝냅니다.

**알아 두면 좋은 점.**

- **iOS는 시작에 약 20초가 걸리는 앱을 종료하며,** 중단점에 머문 시간도 포함됩니다. `FinishedLaunching`에서 그보다 오래 멈췄더니 앱이 사라지고 디버그 세션이 끝났습니다. 시작 후에는 그런 제한이 없습니다. 타이머의 중단점에서 앱을 40초 동안 붙잡아 두었는데 계속 실행되었습니다.
- **자동**은 항상 시뮬레이터를 뜻합니다. 선택한 장치가 연결되어 있지 않으면 오류입니다. OpenDevelop은 다른 장치를 대신 고르지 않습니다.
- iOS는 시작이 너무 오래 걸리는 앱을 종료하므로, 앱은 IDE가 연결할 때까지 최대 15초 기다립니다.
- Wi-Fi에서 디버거는 macOS가 Mac과 페어링된 장치 사이에 유지하는 암호화된 터널을 사용합니다. 디버그 포트는 네트워크의 다른 사람에게 열려 있지 않습니다.
- 장치에서 이미 실행 중인 앱에 연결하는 것은 지원하지 않습니다.
- 솔루션을 연 직후의 F5가 `NETSDK1047`로 실패하면 다시 누르세요. 한 번 겪었습니다.

**작동하는 것과 작동하지 않는 것.** Apple Silicon과 Xcode 27.2의 Mac에서 개발 빌드로, USB로 연결한 iOS 17.7의 iPad Pro(10.5형)에서 시험했습니다.

| 작동 | 장치에서 작동하지 않음 |
|---|---|
| 앱 실행 중에 추가한 것을 포함한 중단점, 함수 중단점, 중단점의 로그 메시지 | **지역 변수** 창에서 새 값 지정 |
| 프로시저 단위 실행, 한 단계씩 코드 실행, 프로시저 나가기, **중단** | 다음 문 설정 |
| 지역 변수, 객체의 멤버, 자동, 편집기의 값 | 메모리, 레지스터, 디스어셈블리 |
| 메서드를 호출하거나 `count = 5`처럼 값을 할당하는 것을 포함한 식 계산 | |
| 호출 스택, 스레드, 병렬 스택, 로드된 모듈 | |
| 처리된 예외에서 멈추고 카드에 형식과 메시지 표시 | |
| 앱의 출력, **디버거 없이 실행**, 이미 실행 중인 앱 위에 다시 시작 | |
| 프로젝트를 빌드하고 앱을 다시 시작하는 **다시 시작**. 100초가 걸렸습니다 | |

**Wi-Fi**에서는 iOS 17.7의 iPad 한 대에서 시작, 중단점, 지역 변수, 중단점의 로그 메시지, **다시 시작**, **프로세스 종료**를 시험했습니다.

**시험하지 않음:** iPhone, 최신 iOS 버전, Release 구성, 중단점의 조건, 연결되지 않은 장치.

## 앱 서명 {#sign-the-app}

Apple은 팀이 서명한 앱만 장치에서 실행되게 합니다. Apple은 Xcode만 Apple 계정에 로그인하게 하므로 팀은 Xcode의 계정에서 옵니다.

**도구 > 옵션 > 도구 > iOS 서명**에는 Xcode의 팀이 나열됩니다. 자신의 팀이 없으면 **팀** 옆의 **Xcode로 로그인** 단추를 클릭합니다. 창이 로그인을 안내하며, Xcode에 새 팀이 생기면 완료됩니다. 암호는 Xcode에 입력하며 OpenDevelop은 보지 못합니다. 팀을 제거하려면 Xcode에서 로그아웃하세요.

| 계정 | 알아 두면 좋은 점 |
|---|---|
| 무료 | 프로파일은 7일간 유효하며, 그런 앱은 장치에 최대 3개까지 둘 수 있습니다 |
| Apple Developer Program의 팀(유료) | 없으면 OpenDevelop이 개발 인증서도 만들고 장치도 등록합니다 |

장치용의 유효한 프로파일이 없는 앱을 시작하면 **iOS 장치용 서명** 창이 열립니다.

1. 팀을 선택합니다.
2. `com.example.app` 같은 **응용 프로그램 ID**를 확인합니다. 다른 팀의 것이면 안 됩니다.
3. **만들고 계속**을 선택합니다.

Apple 계정에 응용 프로그램 ID와 개발 프로파일이 만들어집니다. **시뮬레이터 사용**은 이번에는 대신 시뮬레이터에서 앱을 시작합니다.

- **만료되면 자동으로 갱신**을 선택하면, 이전 프로파일이 만료된 후 다음 시작 때 OpenDevelop이 새 프로파일을 만듭니다. 프로파일을 만들지 않게 하려면 옵션의 **프로비저닝 프로파일**에서 **기존 프로파일만 사용**을 선택합니다.
- OpenDevelop은 팀과 응용 프로그램 ID를 프로젝트 파일이 아니라 프로젝트의 자신의 설정에 보관합니다.
- 자체 `CodesignKey`나 `CodesignProvision`을 지정한 프로젝트는 그대로 둡니다.
- App Store Connect의 키는 여기에서 필요하지 않습니다. [Mac 애플리케이션](publishing.md#macos)에만 해당합니다.

Xcode를 통한 로그인은 Mac에서 시험했습니다. 개발자들은 앱용 프로파일을 만들어 iPad에서 실행하기도 했습니다. 다만 F5와 **iOS 장치용 서명** 창이 아니라 명령으로 했으며, 이 창은 시험하지 않았습니다.

## 시험한 내용 {#what-was-tried}

macOS(Apple Silicon)에서 Xcode 27.2, iOS 워크로드 27.2, OpenDevelop 6.0, 위의 템플릿으로 iOS 26.5 시뮬레이터에서 명령줄 빌드, 설치, 시작을 하고, IDE의 **디버그 > 실행**으로 빌드하여 iOS 27.2 시뮬레이터에 설치하고 앱이 실행 중인 "debugging" 상태에 도달했습니다. **시험하지 않음:** 시뮬레이터에서 iOS 앱의 중단점, Hot Reload, 릴리스 빌드와 App Store, Intel Mac, MAUI iOS 앱(MAUI 디자이너는 [디자이너](designers.md) 참조).
