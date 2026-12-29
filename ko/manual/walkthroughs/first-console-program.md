<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 첫 번째 콘솔 프로그램

숫자를 맞히는 게임을 작성하고, 해 보고, 안을 들여다봅니다.

IDE의 따라 하기 **첫 번째 콘솔 프로그램** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다.

## 1. 콘솔 프로그램 만들기 {#create}

"콘솔 앱"(Console App)을 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

IDE의 단추: **새 솔루션**

## 2. 게임 작성하기 {#write}

"프로젝트" 패널에서 Program.cs를 열고 내용을 다음 줄로 바꿉니다:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("1부터 10까지의 숫자: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "너무 작습니다" : guess > secret ? "너무 큽니다" : "정답!");
}
```

## 3. 프로그램 실행하기 {#run}

F5 키를 누릅니다. 프로그램이 "터미널" 패널에서 숫자를 묻습니다. 그곳을 클릭하고 숫자를 입력한 다음 Enter 키를 누릅니다. 맞힐 때까지 계속하세요.

IDE의 단추: **디버깅 시작**

## 4. 중단점에서 멈추기 {#breakpoint}

int.TryParse가 있는 줄의 왼쪽 여백을 클릭해 중단점을 설정하고 F5 키를 누릅니다. 프로그램이 이 줄에서 멈춥니다. secret을 가리키면 맞히기 전에 숫자를 알 수 있습니다. F5 키는 계속 실행하고, F10 키는 다음 줄로 이동합니다.

## 더 읽을거리 {#read-more}

- [첫 번째 프로젝트](../first-project.md)
- [디버깅](../debugging.md)
