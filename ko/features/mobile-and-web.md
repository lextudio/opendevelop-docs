---
title: '브라우저, Android 태블릿, iPad의 OpenDevelop'
description: 무료 OpenDevelop IDE를 설치 없이 Chrome이나 Edge에서 사용해 보세요. Android 태블릿과 iPad용 버전은 곧 나옵니다. 각 버전에서 할 수 있는 것과 빠진 것을 설명합니다.
---

# 브라우저, Android 태블릿, iPad에서 {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop은 **웹 페이지에서**도 실행됩니다. [ide.opendevelop.net](https://ide.opendevelop.net/)에 다음 버전의 미리 보기가 있습니다. **Android 태블릿**용과 **iPad**용 버전은 곧 나옵니다. 모두 축소판이 아니라 실제 IDE입니다. 데스크톱과 같은 워크벤치, 편집기, C# 서비스를 사용하며 [OpenAvalon](/openavalon/)이 화면을 그립니다.

::: info Android와 iPad용 버전은 아직 제공되지 않습니다
지금은 다운로드할 수 없으며 정해진 날짜도 아직 없습니다. 이 페이지는 개발 빌드가 하는 일을 설명합니다. 첫 릴리스 전에 바뀔 수 있습니다.
:::

## 한눈에 보기 {#at-a-glance}

| | 데스크톱 | 브라우저 | Android 태블릿 | iPad |
|---|---|---|---|---|
| 상태 | 출시됨: [설치하기](../manual/installation.md) | 미리 보기: [열기](https://ide.opendevelop.net/) | 곧 출시 | 곧 출시 |
| 필요한 것 | Windows, Apple Silicon의 macOS 또는 Ubuntu와 .NET 11 | 컴퓨터의 Chrome 또는 Edge | Android 11 이상의 ARM64 태블릿 | iPadOS 17 이상 |
| 완성과 오류 표시로 C# 편집 | 예, Visual Basic도 | 예, Visual Basic도 | 예 | 예 |
| 빌드와 NuGet 패키지 복원 | 예 | 예 | 예 | 예 |
| WPF 디자이너 | 예 | 예 | 예 | 아니요 |
| Windows Forms 디자이너 | 예 | 예 | 아니요 | 아니요 |
| 콘솔, WPF, Windows Forms 프로그램 실행과 디버그 | 예 | 예 | 예 | 예 |
| ASP.NET Core 프로그램 실행과 디버그 | [예](../../manual/web-projects.md) | 아니요 | 예 | 예 |
| Hot Reload | [예](../manual/debugging.md#change-code-while-it-runs) | 아니요 | 아니요 | 아니요 |
| 단위 테스트 | [예](../../manual/unit-testing.md) | 아니요 | xUnit.net v3와 MSTest | 아니요 |
| 프로그램 게시 | [예](../../manual/web-projects.md#publish) | 아니요 | 시도하지 않음 | 시도하지 않음 |
| Git | 예, 컴퓨터의 Git으로 모든 서버와 | 예, Git 자체로 GitHub의 리포지토리와 | 예, Git 자체 | 예, 앱에 포함된 Git |
| 코딩 에이전트와의 채팅 | [예](../../manual/chat.md) | 아니요 | 아니요 | 아니요 |
| 터미널 | 예, 시스템의 셸 | 예, 소수의 명령 | 예, Android의 셸 | 예, 소수의 명령 |

## 브라우저에서 {#in-the-browser}

[ide.opendevelop.net](https://ide.opendevelop.net/)을 열면 IDE가 바로 나타납니다. .NET을 포함하여 설치할 것이 없습니다. .NET SDK는 페이지와 함께 제공됩니다.

- **언제든지 아이디어를 시험**해 볼 수 있습니다. C#, Visual Basic, F#으로 콘솔 프로그램, WPF 창, Windows Forms 폼, 라이브러리의 새 프로젝트를 만드세요. [로그인도 준비도 필요 없습니다](../../manual/web.md#make-a-project).
- **컴퓨터를 설정하지 않고 C#을 배웁니다.** 처음 배우는 사람도 Visual Studio, Visual Studio Code, .NET SDK 없이 [첫 번째 프로그램을 작성하고 실행하고 디버그](../../manual/web.md#learn-csharp)할 수 있습니다.
- OpenDevelop 전체와 마찬가지로 MIT 라이선스의 **오픈 소스입니다.** 누구나 [코드](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser)를 받아 고치고 사본을 운영할 수 있습니다.
- **서버가 아니라 페이지 안에서 작동합니다.** IDE, 컴파일러, 사용자의 프로그램은 Chrome 또는 Edge의 샌드박스에서 실행되는 WebAssembly입니다. 서버는 파일을 보내고, Git을 사용할 때 Git의 요청을 GitHub로 전달합니다. 서버는 [아무것도 저장하지 않습니다](../../manual/web.md#open-source). NuGet 패키지는 nuget.org에서 직접 옵니다.
- **프로그램 작업 전체를 위해 만들어졌습니다.** 만들기, 편집, 디자인, 빌드, 실행, 디버그를 할 수 있습니다.
- **주소로 GitHub의 리포지토리를 엽니다.** `https://ide.opendevelop.net/open/<owner>/<repository>` 주소는 리포지토리를 복제하고 솔루션을 엽니다. 변경 내용은 Git으로 커밋하고 푸시합니다. Git에는 [GitHub 로그인](../../manual/web.md#github-sign-in)이 필요하고, 나머지는 모두 로그인 없이 작동합니다.
- C#, Visual Basic, F#으로 된 **콘솔 프로그램을 빌드, 실행, 디버그합니다.** 조건이 있는 중단점, 단계별 실행, 호출 스택, 변수, 예외가 작동합니다.
- **컴퓨터의 폴더를 엽니다.** 변경 내용은 양방향으로 전달됩니다. 이런 폴더에 두지 않은 파일은 브라우저에 남으며, 페이지를 닫은 뒤에도 사이트 데이터를 지울 때까지 유지됩니다.
- [OpenAvalon](/openavalon/)을 사용하는 프로젝트의 **WPF 창과 Windows Forms를 디자인**하고, 프로그램을 별도의 탭이나 창에서 실행하고 디버그합니다.

빠진 것은 채팅, Hot Reload, `dotnet publish`, ASP.NET Core 프로그램 실행입니다. F# 파일에는 색이 표시되지만 완성은 없습니다. Firefox와 Safari는 지원되지 않습니다. 처음 방문할 때는 다운로드 양이 많고, 프로젝트를 열면 SDK가 이어서 다운로드됩니다. 브라우저는 다음 방문을 위해 둘 다 보관합니다.

설명서의 [브라우저의 OpenDevelop](../../manual/web.md)에서 시작하는 방법, 실행할 수 있는 프로젝트, 파일이 있는 위치를 설명합니다. 바뀌는 시점을 직접 정하려면 [웹 버전을 직접 운영하는 서버에 두세요](../../manual/web-server.md).

## Android 태블릿에서 {#on-an-android-tablet}

- NuGet 패키지가 있는 C# 프로젝트를 태블릿에서 바로 **편집하고 빌드합니다.** 빌드에는 컴퓨터도 서버도 필요 없습니다.
- 터치로 **WPF 창을 디자인합니다.** 도구 상자에서 컨트롤을 끌어다 놓고, 옮기고, 속성을 바꿉니다.
- 콘솔, WPF, Windows Forms, ASP.NET Core 프로그램과 xUnit.net v3 및 MSTest 단위 테스트를 **실행하고 디버그합니다.** 창이 있는 프로그램은 실행되는 동안 IDE를 덮습니다.
- IDE와 터미널에서 **Git 자체를 사용합니다.**
- **터미널을 사용합니다.** 화면 키보드에 없는 Esc, Tab, Ctrl 같은 키가 한 줄로 있습니다.

빠진 것은 Windows Forms 디자이너, F# 프로젝트, Hot Reload, 채팅, C# Interactive와 F# Interactive입니다.

이것은 태블릿의 IDE에 대한 내용입니다. 데스크톱 IDE로 Android**용** 앱을 만드는 방법은 [Android 및 iOS 앱](../../features/mobile.md)을 참조하세요.

## iPad에서 {#on-the-ipad}

- 콘솔, WPF, Windows Forms, ASP.NET Core 프로그램을 iPad에서 바로 **편집, 빌드, 실행합니다.** NuGet 패키지가 작동하며, 빌드에는 컴퓨터도 서버도 필요 없습니다.
- 중단점, 단계별 실행, 호출 스택, 변수로 **디버그합니다.** 창이 있는 프로그램은 IDE 옆에 별도의 창으로 열립니다.
- IDE와 터미널에서 **Git을 사용합니다.** Git은 앱의 일부입니다.
- **파일 앱의 폴더를 열고** 그 안의 파일을 바꿉니다.
- 완성 기능으로 **XAML을 편집합니다.**

iPad에서는 모든 것이 한 앱 안에서 실행되어야 합니다. 그래서 디자이너, F# 프로젝트, 단위 테스트, Hot Reload, 채팅이 없고 추가 기능을 설치할 수 없습니다.

## 시도해 본 것 {#what-was-tried}

Android용 개발 빌드는 에뮬레이터에서 실행했고 아직 실제 태블릿에서는 실행하지 않았습니다. iPad용은 iPadOS 17의 iPad 한 대에서 실행했습니다. 이것은 개발자들의 결과이며, 저는 이 페이지를 위해 두 버전을 사용해 보지 않았습니다. 웹 버전의 공개 사이트는 Apple Silicon Mac의 Chromium 기반 브라우저에서 시도했습니다. C#으로 된 콘솔 프로그램과 WPF 프로그램을 빌드하고 실행하고 디버그했으며, C#과 Visual Basic으로 폼을 하나씩 디자인했습니다.
