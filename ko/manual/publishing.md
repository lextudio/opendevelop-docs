# 프로그램 게시

프로그램을 다른 사람에게 줄 준비가 되면 OpenDevelop은 그들이 설치할 것을 만들 수 있습니다. macOS용 디스크 이미지, Windows나 Linux용 패키지, Android 앱, 또는 웹 서버용 폴더입니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Publish an OpenAvalon app](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## 만들 수 있는 것 {#formats}

| 결과물 | 대상 | 만드는 곳 |
|---|---|---|
| 디스크 이미지(`.dmg`) 또는 애플리케이션(`.app`, `.zip`도 가능) | macOS | macOS |
| 패키지(`.msix`) | Windows 및 Microsoft Store | Windows |
| 패키지(`.deb`) | Debian 및 Ubuntu | Linux 또는 macOS |
| 번들(`.aab`) 또는 직접 설치용 파일(`.apk`) | Android 및 Google Play | 모든 시스템 |
| 웹 서버용 폴더 | 브라우저 | 모든 시스템 |

이 명령은 OpenAvalon을 사용하는 프로그램, 데스크톱용 Uno Platform 프로그램, Android 및 브라우저 프로젝트에 있습니다. Windows와 Linux용 패키지에는 `OpenAvalon.Sdk` 12.0.0-preview.236 이상이 필요합니다.

창이 있는 다른 프로그램은 `net10.0` 같은 일반 프레임워크를 대상으로 할 때만 macOS용 형식만 사용할 수 있습니다. `net10.0-windows` 같은 대상의 Microsoft WPF 또는 Windows Forms 프로젝트에는 이 명령이 없습니다. [터미널](terminal.md)에서 `dotnet publish`를 사용하세요. ASP.NET Core 프로젝트에는 [**폴더에 게시...**](web-projects.md#publish)가 있습니다.

## 게시 {#publish}

1. **프로젝트** 패널에서 프로젝트를 마우스 오른쪽 단추로 클릭하고 **게시…**를 선택합니다.
2. **만들 것:** 결과물을 선택합니다. 컴퓨터에서 만들 수 없는 것은 이유와 함께 회색으로 표시됩니다.
3. **애플리케이션 정보:** 이름, `com.example.notes` 같은 응용 프로그램 ID, 버전을 입력합니다. `.deb`의 경우 **관리자**도 `Name <name@example.com>` 형식으로 입력합니다. 패키지를 받는 누구나 읽을 수 있습니다. 이 값은 프로젝트 파일에 저장됩니다.
4. **옵션:** 프로세서와 [서명](#signing)을 선택합니다. 이 선택은 여러분의 것이며 프로젝트를 바꾸지 않습니다.
5. **결과물 폴더**를 선택하고 시작합니다. 그 폴더의 이전 결과물은 유지됩니다.
6. 마지막 페이지에는 단계가 각각의 확인 표시와 시간과 함께 나열됩니다. 완료되면 **폴더에서 보기**가 폴더를 엽니다.

실패하면 **출력** 패널이 이유를 보여 줍니다.

마지막 페이지에는 명령도 표시됩니다. 속성이 있는 `dotnet publish` 하나입니다. 스크립트나 CI에서 똑같이 하려면 복사하세요. 암호는 포함되지 않습니다.

macOS에서 **사용자 지정…**은 `Platforms/macOS/Info.plist` 같은 파일을 프로젝트에 만들며, 거기에 추가 정보를 넣을 수 있습니다. 그때부터 이 파일이 사용됩니다.

## 서명이 필요한가요? {#signing}

서명은 프로그램을 누가 만들었는지 시스템에 알려 줍니다. 처음 시험할 때는 자신의 서명 없이도 가능합니다.

| 대상 | 자신의 서명 없이 | 서명이 있으면 |
|---|---|---|
| macOS | macOS가 처음에는 다운로드를 차단합니다. 사용자는 **시스템 설정 > 개인정보 보호 및 보안**에서 허용합니다 | Apple이 확인한 뒤 정상적으로 열립니다 |
| Windows | Microsoft Store는 패키지를 받아 직접 서명합니다. Store 밖에서는 Windows가 설치하지 않습니다 | 인증서를 신뢰하는 곳에서 Windows가 설치합니다 |
| Linux | `.deb`는 서명하지 않습니다 | |
| Android | 테스트용 키, 시험용으로만 | Google Play가 받아들입니다 |

키와 인증서는 프로젝트가 아니라 여러분의 것입니다. **도구 > 옵션 > 도구**에 종류별 페이지가 있습니다. 암호는 시스템의 비밀 저장소에 보관됩니다. 그런 저장소가 없는 Linux 컴퓨터는 매번 암호를 묻습니다.

### macOS {#macos}

Apple Developer Program의 유료 멤버십과 App Store Connect의 키가 필요합니다. **서명** 옆의 **팀 추가**를 선택하고 단계를 따릅니다. 키에는 **Admin** 액세스가 필요하며, Apple은 파일을 한 번만 제공하므로 안전한 곳에 보관하세요. OpenDevelop은 Mac의 키체인에 보관합니다. 이는 [iOS 앱](ios-apps.md#sign-the-app)이 사용하는 Xcode 로그인이 아닙니다.

Mac에 아직 **Developer ID Application** 인증서가 없으면 OpenDevelop이 요청 과정을 안내합니다. 그런 다음 프로그램에 서명하고, Apple에 확인을 위해 보내고, 응답을 결과물에 첨부합니다.

마지막 페이지의 단계는 서명, 디스크 이미지 만들기, Apple에 보내기, Apple의 확인 대기, 응답 첨부입니다. 서명하는 동안 "60 / 87"처럼 파일 수를 셉니다. Apple의 확인은 보통 몇 분, 때로는 더 오래 걸립니다.

- macOS가 키체인 암호를 물으면 **항상 허용**을 선택하세요. 그렇지 않으면 파일마다 다시 묻습니다.
- macOS는 프로그램 옆 `Contents/MacOS`에 이름에 점이 있는 폴더가 있는 애플리케이션에 서명할 수 없습니다. OpenDevelop은 시작할 때 이를 알려 줍니다. 그런 폴더는 `Contents/Resources`에 두어야 합니다.

이미 빌드한 애플리케이션은 **도구 > Mac 응용 프로그램 서명…**을 사용합니다. 사본에서 작업하며 애플리케이션 자체는 바꾸지 않습니다.

### Windows {#windows}

**Windows 서명**에는 코드 서명용 인증서가 나열됩니다. 키가 서명 토큰에 있으면 토큰의 창이 PIN을 물을 수 있습니다.

**테스트용 인증서 만들기…**는 1년간 유효한 인증서를 만듭니다. OpenDevelop은 Windows의 인증서 저장소가 아니라 파일에 보관합니다. Windows는 인증서를 신뢰하는 컴퓨터에서만 그것으로 서명한 패키지를 설치합니다. **인증서 저장…**을 선택해 파일을 그 컴퓨터로 가져가 직접 신뢰하세요. OpenDevelop은 이 작업을 하지 않습니다.

Microsoft Store의 경우 **서명 안 함(Microsoft Store용)**을 선택하고 Partner Center에 표시된 **게시자**를 입력합니다.

### Android {#android}

**Android 서명**에는 키가 있습니다. **Android 키 추가…**는 새로 만들거나 파일에서 가져옵니다.

::: warning 키의 사본을 보관하세요
앱의 모든 업데이트에는 이전과 같은 키가 필요합니다. 키나 암호를 잃으면 앱을 업데이트하지 못할 수 있습니다. **복사본 저장…**을 사용하세요.
:::

목록에서 키를 제거해도 파일은 삭제되지 않습니다.

## 시험한 내용 {#what-was-tried}

개발자들은 6.0.0 릴리스 전에 다음을 시험했습니다.

| 결과물 | 시험한 내용 |
|---|---|
| `.msix` | Windows x64에서 마법사로 서명 없이 만들었습니다. 그 안의 프로그램은 시작되며, 패키지는 설치하지 않았습니다 |
| `.deb` | ARM64의 Ubuntu 26.04에서 마법사로 만들고 내용을 확인했습니다. 프로그램이 시작됩니다. `apt`로 설치하는 것은 시험하지 않았습니다 |
| `.app` 및 `.zip` | macOS에서 같은 명령으로 인증서 없이 만들었습니다. 프로그램은 시작하지 않았습니다 |
| `.apk` | OpenDevelop이 만든 키로 서명하고 Google의 `apksigner`로 확인했습니다. 설치하지 않았습니다 |
| `.dmg`, `.aab`, 웹 서버용 폴더 | 시험하지 않음 |
| Android 및 Windows 키 페이지 | Windows와 Ubuntu에서 Android 키의 추가, 저장, 제거 |

실제 Apple 인증서로의 서명은 **Mac 응용 프로그램 서명**에서 한 번 시험했습니다. 인증서는 작동했지만, 프로그램 옆에 이름에 점이 있는 폴더가 있어 macOS가 애플리케이션을 거부했습니다. Apple의 확인은 이 창이나 **게시…**에서 시험하지 않았습니다.
