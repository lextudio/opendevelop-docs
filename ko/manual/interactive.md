# C# Interactive 및 F# Interactive

대화형 창은 프로젝트 없이 입력하는 대로 코드를 실행합니다. 식이나 파일의 몇 줄을 시험할 때 사용하세요. OpenDevelop에는 **C# Interactive**와 **F# Interactive**가 있으며 둘 다 [**터미널**](terminal.md) 패널에 있습니다.

둘 다 6.0.0부터 OpenDevelop에 포함됩니다. 이전 버전에는 C# Interactive가 없으며, F# Interactive에는 .NET Framework의 `fsi.exe`가 필요하므로 macOS와 Linux에서 작동하지 않습니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Try C# at once](walkthroughs/csharp-interactive.md), [Learn F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## 열기 {#open}

**보기 > C# Interactive** 또는 **보기 > F# Interactive**를 선택합니다. **도구 > 옵션 > .NET SDK**에서 선택한 .NET SDK로 실행되며, [.NET SDK](dotnet-sdks.md)를 참조하세요. 열려 있는 솔루션의 폴더 또는 열려 있는 폴더에서 작동합니다.

코드를 실행하므로 폴더가 제한 모드인 동안에는 시작되지 않습니다. [작업 영역 신뢰](workspace-trust.md)를 참조하세요.

## 코드 입력 {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- C#에서는 마지막 세미콜론을 생략하면 식의 값이 보입니다. 세미콜론이 있는 줄은 아무것도 보여 주지 않습니다.
- 정의한 것은 다음 입력에서도 계속 사용할 수 있습니다.
- 완성되지 않은 입력은 점으로 시작하는 다음 줄로 이어집니다. 완성되면 실행됩니다.
- C# Interactive는 새 콘솔 프로젝트의 네임스페이스를 알고 있으므로 `List<int>`나 `File`에 `using`이 필요 없습니다.
- F#에서는 입력을 `;;`로 끝냅니다.

## 편집기에서 코드 보내기 {#send-code}

C# 또는 F# 파일에서 코드를 선택하고 **Alt+Enter**를 누르거나, 편집기의 마우스 오른쪽 단추 메뉴 또는 **편집** 메뉴에서 **C# Interactive로 보내기** 또는 **F# Interactive로 보내기**를 선택합니다. Mac에서 Alt는 Option 키입니다.

선택 영역이 없으면 OpenDevelop은 캐럿이 있는 줄을 보내고 캐럿을 다음 줄로 옮기므로, 키를 반복해서 눌러 파일을 진행할 수 있습니다. 창이 열려 있지 않으면 열리며, 키보드 포커스는 편집기에 남습니다. F#의 경우 OpenDevelop이 `;;`를 추가합니다.

C# Interactive는 여러분의 프로젝트를 알지 못합니다. 프로젝트 자체의 형식이나 패키지에 대한 참조가 없습니다.

## C# Interactive의 명령 {#commands}

| 명령 또는 키 | 하는 일 |
|---|---|
| `#help` | 명령을 나열하고 폴더와 .NET 버전을 표시합니다 |
| `#reset` | 모든 것을 잊고 다시 시작합니다 |
| `#clear` | 화면을 비웁니다 |
| `#r "path.dll"` | 참조를 추가합니다 |
| `#load "file.csx"` | 창에서 파일을 실행합니다 |
| `#exit` | 끝냅니다 |
| Tab | 이름을 완성합니다 |
| Alt+Up, Alt+Down | 이전 및 이후 입력 |
| Ctrl+C | 실행 중인 코드를 중지합니다 |

Ctrl+C 후 2초 안에 코드가 멈추지 않으면 C# Interactive가 다시 시작하고 변수는 사라집니다. 무한 루프가 이렇게 됩니다.

F# Interactive는 SDK의 `dotnet fsi`입니다. `#help;;`는 명령을 나열하고 `#quit;;`는 끝냅니다. 코드를 다시 보내면 새로 시작합니다.

중단점에서 멈추려면 대신 파일을 디버그하세요. [C# 파일 기반 앱](projects.md#file-based-apps)을 참조하세요.

## 시험해 본 내용 {#what-i-tried}

Apple Silicon의 macOS와 .NET SDK 11에서 6.0.0 테스트 버전으로 시험했습니다. 두 창, 두 언어의 줄 단위 Alt+Enter, C# 오류와 예외, `#help`, 무한 루프에서의 Ctrl+C, `#quit;;` 후 F# Interactive 다시 시작입니다. `#r`, `#load`, `#reset`, 완성, Windows와 Linux는 시험하지 않았습니다.
