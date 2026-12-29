<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# Visual Basic 배우기

작은 프로그램을 작성해 작동하는 모습을 살펴보고, 다음 프로그램에는 창을 만듭니다.

IDE의 따라 하기 **Visual Basic 배우기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다.

## 1. 콘솔 프로그램 만들기 {#create}

"콘솔 앱"(Console App)을 선택하고 언어를 VB로 설정한 다음 이름을 입력하고 솔루션을 만듭니다.

IDE의 단추: **새 솔루션**

## 2. 첫 줄 작성하기 {#write}

"프로젝트" 패널에서 Program.vb를 열고 내용을 다음 줄로 바꿉니다:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. 프로그램 실행하기 {#run}

F5 키를 누릅니다. 프로그램이 "터미널" 패널에서 이름을 묻습니다. 그곳을 클릭하고 이름을 입력한 다음 Enter 키를 누릅니다.

IDE의 단추: **디버깅 시작**

## 4. 반복하기 {#loop}

End Sub 위에 반복문을 추가하고 F5 키를 다시 누릅니다:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

3을 다른 숫자로 바꾸고 어떻게 되는지 확인하세요. 그런 다음 이 단계를 완료로 표시하세요.

## 5. 프로그램이 동작하는 모습 보기 {#breakpoint}

반복문 안의 줄 왼쪽 여백을 클릭해 중단점을 설정하고 F5 키를 누릅니다. 프로그램이 그곳에서 멈춥니다. i 또는 name을 가리키면 값이 보이고, F5 키를 누르면 계속됩니다.

## 6. 창이 있는 프로그램 만들기 {#window}

Shift+F5 키로 프로그램을 중지합니다. 그런 다음 다른 솔루션을 만듭니다. "OpenAvalon Windows Forms App"과 언어 VB를 선택합니다. Windows, macOS, Linux에서 실행됩니다.

IDE의 단추: **새 솔루션**

## 7. 단추에 동작 넣기 {#button}

Form1.vb를 열고 "도구 상자" 패널에서 Button을 폼으로 끌어다 놓습니다. 단추를 두 번 클릭하면 편집기에 클릭할 때 실행되는 메서드가 열립니다. End Sub 위에 이 줄을 쓰고 F5 키를 누른 다음 단추를 클릭합니다:

```vb
        MessageBox.Show("Hello!")
```

## 8. 계속 배우기 {#more}

설명서에는 WPF 및 Windows Forms에서 Visual Basic을 사용하는 방법이 더 자세히 나와 있습니다.

[설명서 열기](../../../manual/vb-fsharp-desktop.md)

## 더 읽을거리 {#read-more}

- [첫 번째 프로젝트](../first-project.md)
