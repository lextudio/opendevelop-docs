<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# NuGet 패키지 사용

다른 사람이 만든 라이브러리를 찾아 프로그램에 추가하고 사용합니다.

IDE의 따라 하기 **NuGet 패키지 사용** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다.

## 1. 프로그램 만들기 {#create}

"파일 > 새로 만들기 > 솔루션"을 선택합니다. 창에서 "콘솔 앱"(Console App)을 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

## 2. 패키지 추가하기 {#add}

"사용 가능" 탭에서 Humanizer.Core를 검색하고 "Humanizer Locale (en)" 줄을 선택합니다. 오른쪽에 ID인 Humanizer.Core, 패키지를 만든 사람, 라이선스가 표시됩니다. 해당 줄에서 "추가"를 선택합니다.

IDE의 단추: **패키지 관리**

## 3. 바뀐 내용 확인하기 {#look}

프로젝트를 마우스 오른쪽 단추로 클릭하고 "프로젝트 파일 편집"을 선택합니다. PackageReference가 있는 줄에 패키지와 버전이 지정되어 있습니다. 프로젝트를 빌드하는 사람은 모두 같은 패키지를 받습니다.

그런 다음 이 단계를 완료로 표시하세요.

## 4. 패키지 사용하기 {#use}

Program.cs(Program.vb)의 내용을 다음 줄로 바꿉니다:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

그런 다음 이 단계를 완료로 표시하세요.

## 5. 프로그램 실행하기 {#run}

F5 키를 누릅니다. 프로그램이 "3 hours ago"와 "5 cases"를 출력합니다.

## 6. 최신 상태로 유지하기 {#update}

"패키지 관리"의 "설치됨" 탭에는 프로젝트의 패키지가 나열되며 여기에서 패키지를 제거할 수 있습니다. "업데이트" 탭에는 새 버전이 표시됩니다.

그런 다음 이 단계를 완료로 표시하세요.

## 더 읽을거리 {#read-more}

- [NuGet packages](../../../manual/packages.md)
