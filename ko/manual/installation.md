---
description: Windows, macOS, Ubuntu에 OpenDevelop을 다운로드하여 설치하고, 필요한 .NET 런타임과 SDK를 선택합니다.
---

# OpenDevelop 설치

아무것도 설치하지 않고 OpenDevelop을 사용해 보려면 Chrome이나 Edge에서 [웹 버전](web.md)을 여세요. 웹 버전은 미리 보기이며 설치하는 버전만큼 안정적이지 않습니다.

## 필요한 것 {#what-you-need}

- Windows, macOS, Ubuntu 중 하나를 실행하는 컴퓨터. [지원되는 시스템](#supported-systems)을 참조하세요. [Android 태블릿](../features/mobile-and-web.md#on-an-android-tablet)용과 [iPad](../features/mobile-and-web.md#on-the-ipad)용 버전은 곧 나옵니다.
- [.NET 11 런타임](https://dotnet.microsoft.com/download/dotnet/11.0). OpenDevelop 자체를 실행합니다.
- .NET SDK. 프로젝트를 빌드합니다. SDK 설치 프로그램에 해당 런타임이 들어 있으므로 .NET 11 SDK 하나로 둘 다 충족됩니다. 새 프로젝트는 .NET 10 런타임도 설치되어 있으면 .NET 10을 대상으로 하고, 그렇지 않으면 설치된 가장 최신 버전을 대상으로 합니다.
- 이미 있는 프로젝트는 [SDK 스타일](projects.md#sdk-style)이어야 합니다. 이전 형식의 프로젝트 파일은 지원되지 않습니다.

## 지원되는 시스템 {#supported-systems}

| 시스템 | 프로세서 | 지원 |
|---|---|---|
| Windows | x64, ARM64 | 공식 |
| macOS | Apple Silicon | 공식 |
| Ubuntu 26.04 이상 | x64, ARM64 | 공식 |
| 다른 Linux 배포판 | x64, ARM64 | 최선 노력 |

**공식**은 이 시스템용으로 OpenDevelop을 빌드하고 테스트하며, 거기서 생기는 결함을 고치기 위해 작업한다는 뜻입니다.

**최선 노력**은 OpenDevelop이 실행될 수도 있지만 저희가 테스트하지는 않는다는 뜻입니다. 배포판에 glibc 2.43 이상이 필요합니다. 결함을 보고할 수 있지만 수정을 약속하지는 않습니다. 같은 결함이 Ubuntu에서도 생기면 보고서에 적어 주세요.

이 설명서에서 Linux의 IDE에 대해 말하는 내용은 Ubuntu에 적용됩니다.

## 다운로드와 시작 {#download-and-start}

[릴리스 페이지](https://github.com/lextudio/OpenDevelop/releases)에서 시스템에 맞는 파일을 다운로드하고, 릴리스 정보의 알려진 문제를 읽어 보세요.

**Windows.** `OpenDevelop-win.7z` 파일의 압축을 풉니다. Windows 11은 `.7z` 파일을 직접 열 수 있고, 이전 버전에는 7-Zip이 필요합니다. `OpenDevelop.exe`를 실행하고, ARM64 컴퓨터에서는 `OpenDevelopARM64.exe`를 실행합니다.

릴리스에는 Windows 11용 `OpenDevelop-setup.exe`도 있습니다. OpenDevelop을 다운로드하고, 폴더를 물어본 다음 그곳에 설치합니다. 최신 릴리스를 가져옵니다. 사용자 프로필의 폴더에 설치할 때는 관리자 권한이 필요 없습니다. 설치 프로그램은 .NET을 설치하지 않으며, 런타임이 없으면 경고합니다. IDE가 시작되지 않으면 [Windows에서 OpenDevelop 시작하기](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md)를 참조하세요.

**macOS.** `OpenDevelop-macos.dmg`를 열고 OpenDevelop을 응용 프로그램 폴더로 복사합니다. 처음 시작하면 macOS가 인터넷에서 받은 프로그램을 열지 묻습니다. **열기**를 선택하세요. 6.0.0부터 OpenDevelop은 서명되어 있으며 Apple의 확인을 거쳤습니다.

macOS가 이전 버전 열기를 거부하면 격리 표시를 제거하고 다시 시작합니다.

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu와 다른 Linux 배포판.** `OpenDevelop-linux-x64.tar.xz` 또는 `OpenDevelop-linux-arm64.tar.xz`의 압축을 풀고 그 안의 `OpenDevelop` 파일을 실행합니다. 시작되지 않으면 필요한 라이브러리를 [Linux에서 OpenDevelop 시작하기](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md)에서 확인하세요.

6.0.1부터 `OpenDevelop` 시작 스크립트는 `~/.dotnet`처럼 `PATH`에 없는 .NET SDK도 찾습니다. .NET 11 런타임을 찾지 못하면 무엇을 설치해야 하는지 알려 줍니다.

파일과 폴더를 열거나 저장하는 대화 상자는 `zenity` 또는 `kdialog`를 사용합니다. 둘 다 설치되어 있지 않으면 대화 상자가 나타나지 않습니다. Ubuntu에서는 `sudo apt install zenity` 명령으로 설치합니다.

## .NET SDK 선택 {#choose-the-net-sdk}

OpenDevelop은 **도구 > 옵션 > 일반 > .NET SDK**에서 선택한 SDK로 프로젝트를 컴파일, 디버그, 테스트합니다. 기본값은 시스템 전체에 설치된 SDK입니다.

이 페이지에는 OpenDevelop이 찾은 SDK가 .NET SDK 11까지 나열됩니다. 더 최신 SDK나 폴더에 압축을 푼 SDK처럼 다른 것을 사용하려면 **사용자 지정 경로 추가...** 단추를 선택합니다.

### Windows의 빌드 도구 {#build-tools}

Windows에서는 같은 페이지에 **빌드 도구** 그룹이 있습니다. .NET 프로젝트를 어떤 프로그램으로 빌드할지 정합니다.

- **.NET CLI로 .NET 프로젝트 빌드**. 기본값입니다.
- **Visual Studio의 MSBuild로 .NET 프로젝트 빌드**. 복원, 빌드, 다시 빌드, 정리, 게시가 이 프로그램으로 실행되며, SDK는 위에서 선택한 것을 씁니다. 이 설정에서의 게시는 아직 시험해 보지 않았습니다.

그 아래에서 사용할 Visual Studio 또는 Build Tools를 고릅니다. 가장 최신 것을 쓰는 **자동**, 목록의 하나, 또는 직접 선택한 폴더입니다. [C++ 프로젝트](cpp-projects.md)와 이를 참조하는 프로젝트는 위의 선택과 관계없이 항상 이것이 필요합니다. 선택한 것이 더 이상 없으면 메시지가 표시됩니다. OpenDevelop이 다른 것을 대신 사용하지는 않습니다. 변경 사항은 다시 시작하지 않아도 바로 적용됩니다.

MSBuild를 사용할 때는 다음에 유의하십시오.

- F# 프로젝트에는 F# 컴파일러가 필요하며, Visual Studio 설치 관리자로 추가합니다. 없으면 .NET CLI를 사용하십시오.
- Visual Studio가 선택한 SDK에 비해 너무 오래되었으면, OpenDevelop은 같은 폴더의 이전 SDK 중에서 그 Visual Studio가 사용할 수 있고 프로젝트에 충분히 새로운 것 가운데 가장 최신 것을 사용합니다. 그런 SDK가 없거나 `global.json`이 SDK를 고정한 경우에는 메시지가 표시됩니다. 이 경우는 아직 시험해 보지 않았습니다.
- OpenAvalon을 사용하는 프로젝트에는 OpenDevelop 6.0.1과 함께 제공되는 OpenAvalon 버전 또는 그 이후 버전이 필요합니다. 이전 버전은 MSBuild로 빌드되지 않습니다.
- 두 번째 언어의 리소스가 있는 프로젝트는 `MSB3086`으로 중단될 수 있습니다. [문제 해결](troubleshooting.md#al-exe)을 참조하십시오.

## 업데이트 {#updates}

**도움말 > 업데이트 확인**은 더 새로운 릴리스를 찾습니다. 업데이트하려면 새 버전을 다운로드하여 이전 버전을 바꿉니다. 설정은 프로그램 폴더가 아니라 사용자 계정의 폴더에 보관됩니다.

::: tip 6.0.0 릴리스 후보를 사용하고 있다면
**업데이트 확인**은 RC9 이상에서 최신 버전을 제안합니다. RC8 이하에서는 최신 버전을 사용하고 있다고 표시하므로, [릴리스 페이지](https://github.com/lextudio/OpenDevelop/releases)에서 최신 버전을 직접 다운로드하세요.
:::

Windows에서 `OpenDevelop-setup.exe`로 OpenDevelop을 설치했다면 다시 실행하여 업데이트합니다. OpenDevelop은 Windows의 **설정 > 앱**에서 제거할 수 있습니다.

## IDE의 언어 {#language-of-the-ide}

메뉴와 창의 언어는 **도구 > 옵션 > 일반 > 사용자 인터페이스 언어**에서 선택합니다. 영어 외에 21개 언어가 있습니다. 중국어(간체, 번체), 체코어, 네덜란드어, 핀란드어, 프랑스어, 독일어, 헝가리어, 이탈리아어, 일본어, 한국어, 노르웨이어, 폴란드어, 포르투갈어(포르투갈, 브라질), 루마니아어, 러시아어, 스페인어(스페인, 멕시코), 스웨덴어, 튀르키예어입니다.

OpenDevelop 6.0.2부터는 메뉴 줄 오른쪽 끝, **로그인** 또는 GitHub 계정 왼쪽에 있는 언어 단추도 사용할 수 있습니다. 각 언어가 자기 이름으로 나열되고 현재 언어에는 확인 표시가 있으며, 선택하면 바로 적용됩니다. 이 단추는 마우스용입니다. 키보드로는 옵션 페이지를 사용하세요.

많은 텍스트는 아직 원어민이 읽어 보지 않은 AI 번역입니다. 틀린 곳이 있으면 [해당 언어의 이슈](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22)에 알려 주세요.

다음: [첫 번째 프로젝트](first-project.md).
