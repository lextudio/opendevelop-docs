# Android 앱: 빌드하고 에뮬레이터에서 실행하기

이 페이지에서는 템플릿에서 Android 에뮬레이터까지 작은 Android 앱을 따라 만듭니다. 먼저 명령줄로, 그다음 OpenDevelop의 **디버그**로 진행합니다. Android SDK 설치와 에뮬레이터 만들기는 [Android SDK와 에뮬레이터](android.md)를 참조하세요.

![Android 에뮬레이터에서 실행 중인 템플릿 앱](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first mobile app](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## 먼저 필요한 것 {#what-you-need-first}

- .NET **Android 워크로드**: `dotnet workload install android`.
- 템플릿이 대상으로 하는 플랫폼이 있는 Android SDK([Android SDK와 에뮬레이터](android.md) 참조)와 에뮬레이터(AVD).
- **JDK 17**. 빌드 도구는 일부 다른 버전을 거부합니다. 여기에서 사용한 컴퓨터에는 JDK 8, 11, 17, 25가 설치되어 있었고, 17을 사용했습니다.

## 앱 만들고 빌드하기 {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**처음에는 실패했습니다.** `error XA5207: Could not find android.jar for API level 37.0` 오류가 났습니다. 템플릿은 최신 API 수준을 대상으로 하는데, 빌드는 Android Studio와 OpenDevelop의 SDK 관리자가 SDK를 두는 `~/Library/Android/sdk`가 아니라 `~/Library/Developer/Xamarin/android-sdk-macosx`에서 SDK를 찾았습니다. IDE 자체의 빌드는 그 폴더를 찾습니다([어떤 Android SDK를 사용하는가](android.md#which-android-sdk-is-used) 참조). 명령줄에서는 메시지가 말하는 플랫폼을 설치하거나 SDK 위치를 빌드에 알려 주세요.

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

이 빌드는 약 1분이 걸렸고 `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk`를 만들었습니다. `EmbedAssembliesIntoApk`를 사용하면 일반 `adb install`로 APK를 설치할 수 있습니다. 이 설정이 없으면 Debug 빌드는 IDE의 빠른 배포를 기대합니다.

에뮬레이터를 시작하고(**도구 > 장치 관리자...** 또는 `emulator -avd NAME`; 창 없는 에뮬레이터는 `-no-window` 추가) 다음을 실행합니다.

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

활동(activity) 이름에는 생성된 해시가 있습니다. `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp`으로 자신의 이름을 확인할 수 있습니다. 앱에는 "Hello, Android!"가 표시되었습니다.

## OpenDevelop에서 실행하기 {#run-it-from-opendevelop}

1. **파일 > 열기**를 선택하고 `AndroidApp.csproj`를 고릅니다. OpenDevelop은 그 옆에 `AndroidApp.sln`을 만듭니다.
2. 에뮬레이터를 시작합니다. 프로젝트의 장치 선택 항목에는 **자동**과 연결된 각 장치 또는 에뮬레이터(여기서는 `emulator-5554`)가 있습니다.
3. **디버그 > 실행**(F5)을 선택합니다. **디버그** 출력에 "Connecting to Android debug adapter..."가 표시된 다음, 시작하고 약 1분 뒤에 "Connected to Android debug adapter"가 표시되었고, 앱이 에뮬레이터에서 실행 중이었습니다.

## 시험한 내용 {#what-was-tried}

macOS(Apple Silicon)에서 Android 워크로드 37.2, arm64 Android 15 에뮬레이터, OpenDevelop 6.0으로 명령줄 빌드, 설치, 시작, 그리고 디버그 어댑터를 연결하고 앱을 실행한 **디버그 > 실행**을 시험했습니다. IDE 실행은 위의 명령줄 빌드 뒤에 했으므로 **디버그** 패널에는 빌드 출력이 표시되지 않았습니다. IDE가 스스로 같은 SDK 설정으로 빌드하는지는 확인하지 **않았습니다**. **시험하지 않음:** Android 앱의 중단점, Hot Reload, 실제 장치, 릴리스 빌드와 서명, Windows와 Linux, MAUI Android 앱.
