<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# C# 배우기

작은 프로그램을 작성하고 실행한 뒤 한 단계씩 지켜봅니다.

IDE의 따라 하기 **C# 배우기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다.

## 1. 콘솔 프로그램 만들기 {#create}

"콘솔 앱"(Console App)을 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

IDE의 단추: **새 솔루션**

## 2. 첫 줄 작성하기 {#write}

"프로젝트" 패널에서 Program.cs를 열고 내용을 다음 줄로 바꿉니다:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. 프로그램 실행하기 {#run}

F5 키를 누릅니다. 프로그램이 "터미널" 패널에서 이름을 묻습니다. 그곳을 클릭하고 이름을 입력한 다음 Enter 키를 누릅니다.

IDE의 단추: **디버깅 시작**

## 4. 반복하기 {#loop}

끝에 반복문을 추가하고 F5 키를 다시 누릅니다:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

3을 다른 숫자로 바꾸고 어떻게 되는지 확인하세요. 그런 다음 이 단계를 완료로 표시하세요.

## 5. 프로그램이 동작하는 모습 보기 {#breakpoint}

반복문 안의 줄 왼쪽 여백을 클릭해 중단점을 설정하고 F5 키를 누릅니다. 프로그램이 그곳에서 멈춥니다. i 또는 name을 가리키면 값이 보이고, F5 키를 누르면 계속됩니다.

## 6. 계속 배우기 {#more}

Microsoft의 C# 둘러보기는 언어를 단계별로 설명합니다. 예제를 이 프로젝트에서 시험해 볼 수 있습니다.

[C# 둘러보기 열기](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## 더 읽을거리 {#read-more}

- [첫 번째 프로젝트](../first-project.md)
- [디버깅](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
