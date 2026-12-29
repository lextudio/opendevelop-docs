<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# C# 바로 사용해 보기

프로젝트 없이 C#을 한 줄씩 실행하고 파일에서 코드를 보냅니다.

IDE의 따라 하기 **C# 바로 사용해 보기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. C# Interactive 열기 {#open}

C# Interactive는 "터미널" 패널에서 열리며 입력하는 즉시 각 줄을 실행합니다.

IDE의 단추: **C# Interactive**

## 2. 값 확인하기 {#values}

다음 줄을 입력하고 한 줄마다 Enter 키를 누릅니다:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

둘째 줄은 55를 표시합니다. 끝에 세미콜론이 없으면 C# Interactive가 그 줄의 값을 표시합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 3. 함수 작성하기 {#function}

다음 줄을 입력합니다. 완성되지 않은 입력은 다음 줄로 이어집니다:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

마지막 줄은 "cba"를 표시합니다. 정의한 내용은 다음 줄에서도 계속 사용할 수 있습니다.

그런 다음 이 단계를 완료로 표시하세요.

## 4. 파일에서 코드 보내기 {#send}

C# 파일을 열고 몇 줄을 선택한 다음 Alt+Enter 키를 누릅니다. C# Interactive가 그 줄을 실행합니다. 프로젝트의 다른 파일이나 패키지는 인식하지 못합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 5. 명령 알아보기 {#commands}

\#help는 명령을 나열하고, #reset은 모든 내용을 지웁니다. Tab 키는 이름을 완성하고, Alt+위쪽 화살표 키는 이전 입력을 다시 불러오며, Ctrl+C 키는 너무 오래 실행되는 코드를 중지합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 더 읽을거리 {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
