---
description: OpenDevelop의 F#. 완성, 파일 순서, C# 참조, F# Interactive, 스크립트, 테스트와 디버깅, 그리고 작동하지 않는 것.
---

# F# 프로젝트

OpenDevelop은 F# 프로젝트를 열고, 편집하고, 빌드하고, 실행하고, 디버그합니다. F# 지원은 함께 제공되며 .NET SDK만 필요합니다. 이 페이지는 작동하는 것과 작동하지 않는 것을 설명합니다.

| 부분 | 지원 |
|---|---|
| 프로젝트와 [템플릿](#create-a-project) | 예 |
| [파일 순서](#file-order) | 예, **프로젝트** 패널에 표시되고 바꿀 수 있음 |
| [완성, 오류, 탐색, 이름 바꾸기](#edit-code) | 예 |
| [C# 프로젝트 참조](#use-a-csharp-project) | 예. 편집기는 빌드 후에 C# 코드의 변경을 인식 |
| [서식 지정](#format-code) | 직접 설치하는 Fantomas 사용 |
| [F# Interactive](#interactive) | 예 |
| [스크립트(`.fsx`)](#scripts) | 일부: 다른 F# 파일처럼 편집하고 F# Interactive로 보냅니다. F5로는 실행되지 않습니다 |
| [단위 테스트](#test) | 예, Microsoft.Testing.Platform 사용 |
| [디버깅](#debug) | 예. 식은 C#으로 작성하며, [F#의 연산자 세 개](#expressions)를 사용할 수 있음 |
| [WPF 창](vb-fsharp-desktop.md#events-in-an-f-window) | 예, 디자이너 사용 |
| Windows Forms 디자이너 | 아니요. 폼은 코드로 작성 |
| 다른 패키지의 [분석기](#analyzers) | 편집기에서는 안 됨 |
| [형식 공급자](#type-providers) | 실제 형식 공급자로는 시험하지 않음 |
| F# 코드의 Hot Reload | 아니요 |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Learn F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## 프로젝트 만들기 {#create-a-project}

**파일 > 새로 만들기 > 솔루션**을 선택하고 언어 상자를 F#으로 설정합니다. 목록은 .NET SDK에서 옵니다. SDK 11에는 F#용 템플릿이 있습니다. **Console App**, **클래스 라이브러리**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)**, 그리고 xUnit, NUnit, MSTest의 테스트 프로젝트입니다. OpenAvalon은 [WPF 및 Windows Forms 앱](vb-fsharp-desktop.md#templates)을 추가합니다.

프로젝트 옵션의 **컴파일** 페이지에는 F# 컴파일러의 설정이 있습니다. [빌드](building.md#project-options)를 참조하세요.

## 파일의 순서 {#file-order}

F#은 프로젝트의 파일을 프로젝트 파일의 순서대로 컴파일합니다. 파일은 자신보다 위에 있는 파일의 것만 사용할 수 있습니다.

- **프로젝트** 패널은 파일을 이 순서로 나열합니다.
- 순서를 바꾸려면 파일을 마우스 오른쪽 단추로 클릭하고 **위로 이동** 또는 **아래로 이동**을 선택합니다. 파일은 이웃을 지나 이동하며, 이웃이 폴더이면 폴더 전체를 지납니다. 폴더 안의 파일은 폴더 안에 남습니다.
- 파일을 만들려면 프로젝트를 마우스 오른쪽 단추로 클릭하고 **추가 > 새 항목**을 선택한 다음 **F# Source File (.fs)** 또는 **F# Script (.fsx)**를 선택합니다.
- 새 파일은 해당 폴더의 다른 파일 위에 들어갑니다. 다른 파일 중 하나가 필요하면 아래로 옮기세요.

다른 파일의 이름이 "not defined"이면 먼저 순서를 확인하세요. 편집기는 다시 시작하지 않아도 새 순서를 따릅니다.

## 코드 편집 {#edit-code}

| 작동하는 것 | 참고 |
|---|---|
| 완성과 매개 변수 도움말 | C# 프로젝트와 패키지의 형식에도 작동합니다. 저절로 열린 목록에서는 글자를 입력하기 전까지 Space와 Enter가 아무것도 선택하지 않고 Tab이 선택합니다 |
| 입력하는 동안의 오류와 경고 | |
| 호버 | 이름의 형식, 문서, 어셈블리 |
| 정의, 형식 또는 구현으로 이동 | FSharp.Core 안으로도 |
| 참조 찾기, 강조 표시, 이름 바꾸기 | F# 프로젝트의 모든 파일에서 |
| 함수의 호출자 | |
| 이름 뒤의 `: float`처럼 줄 안의 형식 | [인레이 힌트](editor.md#hints-while-you-read) |
| 접기, `#if`가 제외한 코드의 흐리게 표시 | |
| 사용하지 않는 `open` 줄과 사용하지 않는 이름의 회색 표시 | |
| 전구 | `StringBuilder`에 `open System.Text`처럼 알 수 없는 이름의 `open` 줄을 추가하거나 비슷한 이름으로 바꿉니다. `match`의 빠진 사례, 레코드의 빠진 필드, 인터페이스의 멤버를 추가합니다. 불필요한 괄호를 제거합니다 |
| Enter | `=`, `->`, `then`, `do` 또는 여는 괄호로 끝나는 줄 뒤에서 다음 줄은 한 단계 더 오른쪽에서 시작합니다 |

**기본 기호 찾기**와 **파생 기호 찾기**는 작동하지 않습니다.

F#에 대한 편집기의 지식은 OpenDevelop에 포함된 언어 서버 FsAutoComplete에서 옵니다. 폴더가 [제한 모드](workspace-trust.md)인 동안에는 시작되지 않습니다.

## C# 프로젝트 사용 {#use-a-csharp-project}

F# 프로젝트는 C# 프로젝트를 참조할 수 있습니다. F# 파일에서 완성, 호버, 매개 변수 도움말, 오류가 C# 형식을 압니다. 그런 형식이나 멤버의 **정의로 이동**은 솔루션의 C# 파일을 열며, Visual Basic 프로젝트도 마찬가지입니다. **한 단계씩 코드 실행**도 F#에서 C# 파일로 들어갑니다.

**C# 코드를 바꾼 뒤에는 빌드하세요.** 편집기는 C# 프로젝트의 빌드된 라이브러리를 읽습니다. 새 C# 메서드는 빌드하기 전까지 F# 파일에서 "not defined"입니다.

## 코드 서식 지정 {#format-code}

**편집 > 형식 > 서식 다시 지정**(Ctrl+Shift+I)에는 F#의 서식 도구인 [Fantomas](https://fsprojects.github.io/fantomas/)가 필요합니다. 없으면 아무것도 바뀌지 않으며, 설치를 제안하는 메시지가 표시됩니다. 솔루션 폴더에서 직접 솔루션용으로 설치할 수도 있습니다.

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

모든 솔루션에서 사용하려면 대신 `dotnet tool install --global fantomas`를 사용합니다. 첫 번째 방법은 시험했지만 두 번째 방법과 메시지의 단추는 시험하지 않았습니다.

## F# Interactive {#interactive}

**보기 > F# Interactive**는 **터미널** 패널에서 `dotnet fsi`를 엽니다. F# 파일의 코드를 선택하고 Alt+Enter를 눌러 거기에서 실행합니다. 자세한 내용은 [C# Interactive 및 F# Interactive](interactive.md)에 있습니다.

F# Interactive는 여러분의 프로젝트를 알지 못합니다. 필요한 것을 먼저 로드하세요.

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## 스크립트 {#scripts}

`.fsx` 파일에는 프로젝트 밖에서도 완성, 호버, 오류 표시가 있으며, Alt+Enter는 그 줄을 F# Interactive로 보냅니다. F5는 파일을 시작하지 않습니다. **오류 목록** 패널에 단일 파일은 지원하지 않는다고 표시됩니다. 스크립트 전체를 실행하려면 **터미널** 패널을 사용합니다.

```bash
dotnet fsi script.fsx
```

스크립트에서는 중단점에서 멈출 수 없습니다. 그러려면 코드를 콘솔 프로젝트에 넣으세요. C#에는 더 많은 기능이 있습니다. [C# 파일 기반 앱](projects.md#file-based-apps)을 참조하세요.

## 테스트 {#test}

테스트 프로젝트가 [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform)을 사용하면 **단위 테스트** 패널은 C#과 마찬가지로 F#에서도 작동합니다. 새 프로젝트는 **xUnit Test Project**를 선택하고 옵션에서 xUnit **v3**를 선택합니다. 테스트는 모듈의 함수나 클래스의 멤버이며, 패널은 다음처럼 작성한 그대로의 이름을 보여 줍니다.

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

모듈에는 프로젝트와 다른 이름을 지정하세요. xUnit v3에서는 `Tests` 프로젝트의 `Tests` 모듈이 FS0247 오류로 빌드를 중단합니다.

## 디버그 {#debug}

[디버깅](debugging.md)은 C#처럼 작동합니다. 중단점, 함수 중단점, 로그 메시지, 단계 실행, 호출 스택, 변수 변경, 예외입니다. 지역 변수는 F#이 쓰는 방식으로 F# 값을 보여 줍니다. 예를 들면 다음과 같습니다.

| 값 | 표시 |
|---|---|
| 레코드 | `{ Name = "Ada" Age = 36 }`, 아래에 필드 |
| 공용 구조체(union)의 사례 | `Circle 1.0` |
| 옵션 | `Some(Circle 1.0)` |
| 목록 | `Length = 2` |

함수에서 나온 뒤에는 반환한 값도 볼 수 있습니다.

### 식은 C#으로 작성 {#expressions}

**조사식**, **간략한 조사식**, **콘솔**, 중단점의 조건은 F#이 아니라 C#을 읽습니다. 프로그램이 F# 코드에서 일시 중지된 동안 세 연산자는 F#의 것입니다.

| 연산자 | 의미 |
|---|---|
| `n = 2` | F#처럼 비교합니다. `n == 2`도 작동합니다 |
| `n <> 2` | 같지 않음. `n != 2`도 작동합니다 |
| `n <- 2` | `n`에 값 2를 줍니다 |

그 밖의 모든 것은 C#으로 작성합니다.

| F# 대신 | 작성 |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` 또는 <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### 기타 제한 {#debug-limits}

- `async` 블록에서는 블록의 나머지가 아직 사용하는 값만 보입니다. `task` 블록에서는 **지역 변수**의 `this` 아래를 보거나 **조사식**에 이름을 입력하세요.
- 프로그램이 일시 중지된 동안 C#에 있는 각 줄 끝의 값은 F#에는 없습니다.

## 분석기 {#analyzers}

편집기는 불필요한 괄호와 `#if`가 제외한 코드를 표시합니다. FSharp.Analyzers SDK로 만든 것처럼 패키지의 F# 분석기는 로드하지 않으며, 자체 검사를 더 켜는 옵션도 없습니다. **터미널** 패널이나 빌드에서 `fsharp-analyzers` 도구를 실행할 수는 있습니다. 시험해 보지는 않았습니다.

## 형식 공급자 {#type-providers}

컴파일러와 언어 서버 모두 프로젝트가 참조하는 형식 공급자를 로드합니다. FSharp.Data 같은 실제 형식 공급자는 시험하지 않았으므로 완성이 얼마나 잘 작동하는지는 말할 수 없습니다. 형식 공급자는 편집하는 동안 패키지의 코드를 실행합니다. 그런 프로젝트는 [신뢰할 때만](workspace-trust.md) 여세요.

## 시험한 내용 {#what-was-tried}

Apple Silicon의 macOS와 .NET SDK 11에서 6.0.0 테스트 버전의 언어 서버와 디버거로, IDE 창 밖에서 시험했습니다. 세 파일의 콘솔 앱과 C# 라이브러리로 이 페이지의 편집, C# 프로젝트, 서식 지정, 디버깅, 식 부분 전부와 xUnit v3 테스트 프로젝트 실행을 확인했습니다. 프로젝트 자체 테스트는 파일 순서, 테스트 이름, F#에서 C# 및 Visual Basic 파일로 가는 방법, 완성 목록의 항목을 선택하는 키, .NET 10과 11로 F# Interactive에 코드를 보내는 것을 다룹니다.

Ubuntu의 IDE 창에서 키보드와 마우스로 시험한 것: 프로젝트와 스크립트의 완성, 호버, 힌트, 오류 표시, 전구의 `open` 줄, F#에서와 C# 파일로의 **정의로 이동**, 참조 찾기, 이름 바꾸기, 파일 이동, Fantomas에 관한 메시지, F# Interactive로 줄 보내기, 중단점, 지역 변수, **조사식**의 비교, C#으로 한 단계씩 실행, xUnit v3 테스트 실행(디버거 사용 포함). 전구의 다른 항목, **추가 > 새 항목**의 파일, 회색 이름, Enter 뒤의 추가 단계, `<-`는 macOS 실행 이후의 것이며 창에서는 시험하지 않았습니다. 마지막 두 가지는 테스트가 다룹니다.
