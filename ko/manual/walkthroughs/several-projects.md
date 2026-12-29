<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 여러 프로젝트로 작업하기

코드를 별도의 라이브러리에 넣고 프로그램에서 사용합니다.

IDE의 따라 하기 **여러 프로젝트로 작업하기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 프로그램 만들기 {#create}

"콘솔 앱"(Console App)을 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

IDE의 단추: **새 솔루션**

## 2. 클래스 라이브러리 추가하기 {#library}

"프로젝트" 패널에서 솔루션을 마우스 오른쪽 단추로 클릭하고 "추가 > 새 프로젝트"를 선택합니다. "클래스 라이브러리"(Class Library)를 선택하고 이름을 Greetings로 지정합니다. .NET 버전은 프로그램의 버전보다 새로우면 안 됩니다.

그런 다음 이 단계를 완료로 표시하세요.

## 3. 라이브러리에 클래스 작성하기 {#class}

Greetings의 Class1.cs(Class1.vb) 파일을 열고 내용을 다음 줄로 바꿉니다:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public을 사용하면 다른 프로젝트에서 볼 수 있습니다.

그런 다음 이 단계를 완료로 표시하세요.

## 4. 참조 추가하기 {#reference}

프로그램의 프로젝트를 마우스 오른쪽 단추로 클릭하고 "참조 추가"를 선택합니다. "프로젝트" 탭에서 Greetings의 확인란을 선택하고 "추가"를 선택합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 5. 라이브러리 사용하기 {#use}

Program.cs(Program.vb)의 내용을 다음 줄로 바꿉니다:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

그런 다음 이 단계를 완료로 표시하세요.

## 6. 프로그램 실행하기 {#run}

F5 키를 누릅니다. 프로그램이 Greetings를 참조하므로 OpenDevelop은 Greetings를 먼저 빌드한 다음 프로그램을 시작합니다. 다른 프로젝트를 시작하려면 해당 프로젝트를 마우스 오른쪽 단추로 클릭하고 "시작 프로젝트로 지정"을 선택합니다.

IDE의 단추: **디버깅 시작**

## 더 읽을거리 {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [프로젝트와 솔루션](../projects.md)
