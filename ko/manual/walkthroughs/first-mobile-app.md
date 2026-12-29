<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 첫 모바일 앱

Android 또는 iOS용 도구를 준비한 다음 앱을 빌드, 실행, 디버깅합니다.

IDE의 따라 하기 **첫 모바일 앱** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. .NET 워크로드 설치 {#workload}

"터미널" 패널을 열고 Android용으로 다음 줄을 실행합니다:

```bash
dotnet workload install android
```

iOS용에는 Mac과 다음 줄이 필요합니다:

```bash
dotnet workload install ios
```

명령이 관리자 권한을 요구하면 macOS와 Linux에서는 앞에 sudo를 붙이고, Windows에서는 관리자 권한으로 실행합니다.

## 2. 플랫폼 도구 설치 {#tools}

Android: JDK 17을 설치합니다. 그런 다음 "도구 > Android SDK 관리자"를 선택하고 최신 플랫폼과 Tools 탭의 Platform-Tools, Build-Tools, Emulator를 선택한 다음 "변경 내용 적용"을 누릅니다.

iOS: App Store에서 Xcode를 설치하고 한 번 실행합니다.

## 3. 장치 준비 {#device}

장치 관리자를 열고 Android 에뮬레이터나 iOS 시뮬레이터를 만들어 시작합니다. 처음 시작할 때는 몇 분 걸립니다.

IDE의 단추: **장치 관리자**

## 4. 앱 만들기 {#create}

"파일 > 새로 만들기 > 솔루션"을 선택한 다음 "Android Application" 또는 "iOS Application"을 선택합니다. 이름을 입력하고 솔루션을 만듭니다.

## 5. 실행할 곳 선택 {#target}

도구 모음의 실행 단추 옆 목록에 장치, 에뮬레이터, 시뮬레이터가 있습니다. "자동"은 준비된 것을 사용합니다.

## 6. 앱 실행 {#run}

F5 키를 누릅니다. OpenDevelop이 앱을 빌드해 장치에 설치하고 시작합니다. 처음에는 몇 분 걸리며 진행 상황은 "출력" 패널에 표시됩니다.

## 7. 중단점에서 멈추기 {#breakpoint}

MainActivity.cs의 OnCreate 메서드에, iOS의 경우 AppDelegate.cs의 FinishedLaunching 메서드에 중단점을 설정합니다. F5 키를 다시 누릅니다. 디버거는 이 컴퓨터의 프로그램과 똑같이 동작합니다.

## 8. 앱 바꾸기 {#change}

프로젝트에서 "Hello, Android!" 또는 "Hello, iOS!"를 검색해 원하는 텍스트로 바꾸고 F5 키를 누릅니다.

## 9. 내 휴대폰에서 실행 {#phone}

Android: 휴대폰의 개발자 옵션에서 USB 디버깅을 켜고 연결합니다.

iOS: iPhone 또는 iPad를 Mac과 페어링합니다. 프로젝트에는 서명 ID와 프로비저닝 프로필도 필요합니다.

그러면 휴대폰이 실행 단추 옆 목록에 나타납니다.

[iOS 장치 자세히 알아보기](../../../manual/ios-apps.md)

## 더 읽을거리 {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
