---
title: '프로젝트 없이 C# 파일 하나를 실행하고 디버그하기'
description: .cs 파일 하나를 열고 F5를 누르면 중단점과 함께 실행됩니다. 프로젝트가 필요 없습니다. Windows, macOS, Linux에서 C# Interactive 및 F# Interactive 창도 제공합니다.
---

# 프로젝트 없는 C# 파일

작은 도구나 간단한 시험에는 솔루션도 프로젝트도 필요 없습니다. OpenDevelop에서 `.cs` 파일 하나를 열고 F5를 누르세요. 프로그램이 시작되고 중단점에서 멈춥니다.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

이 페이지는 6.0.0 이상에 해당합니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [C# in a single file](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## 파일 실행 및 디버그 {#run}

파일이 있는 폴더를 연 다음 파일을 엽니다.

| 하려는 일 | 누를 키 |
|---|---|
| 중단점과 변수와 함께 파일 디버그 | F5 |
| **터미널** 패널에서 실행 | Ctrl+F5 |

파일에는 최상위 문 또는 정적 `Main` 메서드가 있어야 하며, 해당 폴더나 상위 폴더에 C# 프로젝트가 없어야 합니다. `dotnet run`이 파일을 실행하는 방식으로 실행되므로 .NET SDK 10 이상이 필요합니다.

### 인수 지정 {#arguments}

**디버그 > 파일 기반 앱 시작 설정**을 선택합니다. OpenDevelop이 `hello.cs`의 경우 `hello.run.json`처럼 프로그램 옆에 파일을 쓰고 엽니다. 인수는 `commandLineArgs`에 넣습니다. F5와 Ctrl+F5 모두 이를 사용하며 `dotnet run`도 마찬가지입니다.

### 폴더 없이 {#no-folder}

폴더를 열지 않았거나 솔루션이 열려 있는 경우, 편집기에서 마우스 오른쪽 단추를 클릭하고 **파일 기반 앱 디버그** 또는 **파일 기반 앱 실행**을 선택합니다.

## 몇 줄 시험해 보기 {#interactive}

**보기 > C# Interactive**와 **보기 > F# Interactive**는 입력하는 대로 코드를 실행하는 창을 엽니다. 파일에 머무른 채로도 할 수 있습니다. **Alt+Enter**를 누르면 캐럿이 있는 줄이 창에서 실행됩니다. 다시 누르면 다음 줄이 실행됩니다.

```text
> var a = 20;
> a + 1
21
```

명령은 [C# Interactive 및 F# Interactive](../manual/interactive.md)에 있습니다.

## 어느 것을 사용할지 {#choose}

| 하려는 일 | 사용 |
|---|---|
| 식이나 몇 줄 시험해 보기 | C# Interactive 또는 F# Interactive |
| 작은 프로그램을 작성하고 중단점에서 멈추기 | `.cs` 파일 하나와 F5 |
| 여러 파일, 테스트, 사용자 인터페이스 다루기 | [프로젝트](../manual/first-project.md) |

파일이 너무 커지면 **빌드 > 파일 기반 앱을 프로젝트로 변환**을 선택합니다. OpenDevelop이 파일 옆 폴더에 프로젝트를 쓰고 파일은 그대로 둡니다.

## 알아 두면 좋은 점 {#good-to-know}

- C# Interactive는 여러분의 프로젝트나 그 패키지를 알지 못합니다.
- F#에는 대화형 창이 있지만, F# 파일 하나는 F5로 시작되지 않습니다.
- 위의 프로그램을 중단점과 인수와 함께, 그리고 두 대화형 창을 Apple Silicon의 macOS에서 IDE 자동화로 시험했습니다. Windows와 Linux는 시험하지 않았습니다.

자세한 내용은 설명서의 [C# 파일 기반 앱](../manual/projects.md#file-based-apps)에 있습니다. 다음: [OpenDevelop 설치](../manual/installation.md).
