<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 소스 없이 코드 들여다보기

라이브러리가 작동하는 방식을 읽고 디버거로 그 안에 들어가 봅니다.

IDE의 따라 하기 **소스 없이 코드 들여다보기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 프로그램 만들기 {#create}

콘솔 프로그램을 만들고 Program.cs(Program.vb)의 내용을 다음 줄로 바꿉니다:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. 라이브러리의 코드 열기 {#open}

Ctrl 키를 누른 채 Join을 클릭합니다. OpenDevelop이 컴파일된 .NET 라이브러리를 다시 C#으로 바꾸고 메서드를 엽니다. 탭에 자물쇠가 있습니다. 이 코드는 읽을 수 있지만 바꿀 수는 없습니다. 라이브러리가 크므로 처음에는 시간이 조금 걸립니다.

그런 다음 이 단계를 완료로 표시하세요.

## 3. 라이브러리 둘러보기 {#browse}

"프로젝트" 패널에는 라이브러리가 읽기 전용 프로젝트로 네임스페이스 및 형식과 함께 표시됩니다. "정의로 이동"과 "참조 찾기"는 내 코드에서처럼 작동합니다. 메서드를 마우스 오른쪽 단추로 클릭하고 "IL 표시"를 선택하면 컴퓨터가 실행하는 내용을 볼 수 있습니다.

그런 다음 이 단계를 완료로 표시하세요.

## 4. 라이브러리 안으로 들어가도록 허용하기 {#justmycode}

"도구 > 옵션 > 디버깅"을 열고 '단계별 실행에 "내 코드만" 사용'을 끕니다. 이 옵션은 디버거가 내 코드에만 머물게 하므로 나중에 다시 켜세요.

그런 다음 이 단계를 완료로 표시하세요.

## 5. 라이브러리 안으로 들어가기 {#step}

Join이 있는 줄 왼쪽 여백을 클릭해 중단점을 설정하고 F5 키를 누릅니다. 프로그램이 멈추면 F11 키로 라이브러리에 들어가고 Shift+F11 키로 다시 나옵니다. 라이브러리에 처음 들어갈 때는 1분 이상 걸릴 수 있습니다.

## 6. 모든 .NET 파일 열기 {#assembly}

.dll, .exe 또는 NuGet 패키지를 선택합니다. 솔루션은 필요하지 않습니다. 상황에 맞는 메뉴의 "C# 프로젝트로 저장"을 선택하면 전체 코드가 폴더에 저장됩니다.

IDE의 단추: **어셈블리 열기**

## 더 읽을거리 {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [디버깅](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
