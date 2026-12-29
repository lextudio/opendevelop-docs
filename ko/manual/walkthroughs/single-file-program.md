<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 단일 파일 C#

프로젝트 없는 프로그램을 작성, 실행, 디버깅합니다.

IDE의 따라 하기 **단일 파일 C#** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 파일 만들기 {#create}

"C# File-Based App"을 선택하고 빈 폴더에 hello.cs라는 이름으로 파일을 저장합니다.

IDE의 단추: **새 파일**

## 2. 프로그램 작성 {#write}

파일 내용을 다음 줄로 바꾸고 저장합니다:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. 실행하기 {#run}

편집기에서 마우스 오른쪽 단추를 클릭해 "파일 기반 앱 실행"을 선택하거나 이 단추를 사용합니다. 출력은 "터미널" 패널에 표시됩니다.

IDE의 단추: **파일 기반 앱 실행**

## 4. 중단점에서 멈추기 {#breakpoint}

Console.WriteLine이 있는 줄 왼쪽 여백을 클릭해 중단점을 설정한 다음 이 단추로 디버거를 시작합니다. 프로그램이 멈추면 "지역 변수" 패널(보기 > 디버그 > 지역 변수)에서 i와 name을 확인합니다. F10 키는 다음 줄로 이동하고 F5 키는 계속 실행합니다.

IDE의 단추: **파일 기반 앱 디버그**

## 5. 인수 전달하기 {#arguments}

"디버그 > 파일 기반 앱 시작 설정"을 선택합니다. 열린 파일에서 인수를 설정하고 저장한 다음 프로그램을 다시 실행합니다:

```json
"commandLineArgs": "Ada"
```

## 6. NuGet 패키지 사용 {#package}

다음 두 줄을 hello.cs 맨 위에 넣습니다:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

끝에 이 줄을 추가하고 프로그램을 다시 실행합니다:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. 프로젝트로 바꾸기 {#convert}

프로그램이 파일 하나로 감당하기 어려워지면 이 단추로 옆 폴더에 프로젝트를 만듭니다. 원래 파일은 그대로 남습니다.

IDE의 단추: **파일 기반 앱을 프로젝트로 변환**

## 더 읽을거리 {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [프로젝트와 솔루션](../projects.md#file-based-apps)
