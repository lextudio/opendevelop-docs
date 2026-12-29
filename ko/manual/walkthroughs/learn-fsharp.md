<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# F# 배우기

바로 한 줄을 실행해 본 다음 공용 구조체, 파일 두 개, 중단점을 사용하는 작은 프로그램을 작성합니다.

IDE의 따라 하기 **F# 배우기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. F# Interactive 열기 {#interactive}

F# Interactive는 프로젝트 없이 입력하는 즉시 코드를 실행합니다. "터미널" 패널에서 열립니다.

IDE의 단추: **F# Interactive**

## 2. 몇 줄 실행해 보기 {#try}

F# Interactive에 다음 줄을 입력하고 한 줄마다 Enter 키를 누릅니다:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

답은 3과 55입니다. 세미콜론 두 개는 입력을 끝내고, \|>는 값을 다음 함수에 전달합니다. 그런 다음 이 단계를 완료로 표시하세요.

## 3. F# 프로그램 만들기 {#create}

"파일 > 새로 만들기 > 솔루션"을 선택합니다. 창에서 "콘솔 앱"(Console App)을 선택하고 언어를 F#으로 설정한 다음 이름을 입력하고 솔루션을 만듭니다.

## 4. 프로그램 작성 {#write}

"프로젝트" 패널에서 Program.fs를 열고 내용을 다음 줄로 바꿉니다:

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape는 공용 구조체로, 값은 원 또는 사각형입니다. match에는 각 경우에 대한 줄이 있습니다.

## 5. 프로그램 실행하기 {#run}

F5 키를 누릅니다. "터미널" 패널에 두 도형과 넓이인 3.1과 6.0이 표시됩니다.

## 6. 컴파일러로 빠진 것 찾기 {#case}

Circle of radius가 있는 줄 아래에 이 줄을 추가합니다:

```fsharp
    | Square of side: float
```

이제 OpenDevelop이 match에 경고를 표시합니다. Square의 경우가 없기 때문입니다. \| Circle radius가 있는 줄 아래에 이 줄을 추가하면 경고가 사라집니다:

```fsharp
    | Square side -> side * side
```

그런 다음 이 단계를 완료로 표시하세요.

## 7. 파일 두 개 사용하기 {#files}

프로젝트를 마우스 오른쪽 단추로 클릭하고 "추가 > 새 항목"을 선택한 다음 Shapes.fs라는 빈 파일을 만듭니다. for 줄 위의 모든 내용을 그 파일로 옮기고 맨 위에 다음을 넣습니다:

```fsharp
module Shapes
```

Program.fs의 첫 줄은 다음과 같이 됩니다:

```fsharp
open Shapes
```

F#은 "프로젝트" 패널의 순서대로 파일을 컴파일하므로 Shapes.fs가 Program.fs보다 위에 있어야 합니다. 파일의 상황에 맞는 메뉴에 있는 "위로 이동"과 "아래로 이동"으로 순서를 바꿉니다. 그런 다음 이 단계를 완료로 표시하세요.

## 8. 중단점에서 멈추기 {#breakpoint}

\| Circle radius가 있는 줄 왼쪽 여백을 클릭해 중단점을 설정하고 F5 키를 누릅니다. 프로그램이 멈추면 radius를 가리키거나 "지역 변수" 패널(보기 > 디버그 > 지역 변수)을 확인합니다. F10 키는 다음 줄로 이동하고 F5 키는 계속 실행합니다.

## 9. 계속 배우기 {#more}

설명서에는 F# 프로젝트에서 작동하는 기능과 코드를 테스트하고 서식을 지정하는 방법이 나와 있습니다.

[설명서 열기](../../../manual/fsharp.md)

## 더 읽을거리 {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
