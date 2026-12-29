<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 첫 번째 WPF 프로그램

창을 디자인하고 단추에 동작을 넣은 다음 디버그합니다.

IDE의 따라 하기 **첫 번째 WPF 프로그램** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다.

## 1. WPF 프로젝트 만들기 {#create}

WPF 애플리케이션을 선택하고 이름을 입력한 다음 솔루션을 만듭니다. "OpenAvalon WPF Application"은 Windows, macOS, Linux에서 실행됩니다.

IDE의 단추: **새 솔루션**

## 2. 창 디자인하기 {#design}

MainWindow.xaml을 엽니다. "도구 상자" 패널에서 Button을 창으로 끌어다 놓고 "속성" 패널에서 Content를 바꿉니다.

## 3. 단추에 동작 넣기 {#code}

디자이너에서 단추를 두 번 클릭합니다. 편집기에 Click 처리기가 열립니다. 그 안에 다음 줄을 씁니다:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. 프로그램 실행하기 {#run}

F5 키를 누르고 열리는 창에서 단추를 클릭합니다.

IDE의 단추: **디버깅 시작**

## 5. 중단점에서 멈추기 {#breakpoint}

MessageBox.Show가 있는 줄의 왼쪽 여백을 클릭해 중단점을 설정합니다. F5 키를 누르고 단추를 다시 클릭하면 이 줄에서 멈춥니다. F5 키는 계속 실행하고, F10 키는 다음 줄로 이동합니다.

## 더 읽을거리 {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
