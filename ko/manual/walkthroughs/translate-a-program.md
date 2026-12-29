<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 프로그램 번역하기

프로그램의 텍스트를 별도의 파일에 보관하고 번역 편집기에서 번역합니다.

IDE의 따라 하기 **프로그램 번역하기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 프로그램 만들기 {#create}

"파일 > 새로 만들기 > 솔루션"을 선택합니다. 창에서 "콘솔 앱"(Console App)을 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

## 2. 텍스트를 파일에 넣기 {#texts}

프로젝트를 마우스 오른쪽 단추로 클릭하고 "추가 > 새 항목"을 선택한 다음 Text.resx라는 빈 리소스 파일을 만듭니다. 텍스트로 열고 \</root> 위에 다음 줄을 추가합니다:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

그런 다음 이 단계를 완료로 표시하세요.

## 3. 언어 추가하기 {#language}

Text.fr.resx라는 빈 리소스 파일을 하나 더 만듭니다. .resx 앞의 글자는 언어를 나타내며 fr은 프랑스어입니다.

그런 다음 이 단계를 완료로 표시하세요.

## 4. 번역 {#translate}

Text.fr.resx를 열고 "번역 편집기" 탭을 선택합니다. Greeting이 "번역 안 됨"으로 표시됩니다. 이 항목을 선택하고 번역을 쓴 다음 파일을 저장합니다:

```text
Bonjour, {0} !
```

중괄호 안의 부분을 빠뜨리면 번역 편집기가 문제를 보고합니다.

그런 다음 이 단계를 완료로 표시하세요.

## 5. 번역 사용하기 {#run}

Program.cs(Program.vb)의 내용을 다음 줄로 바꾸고 F5 키를 누릅니다. 프로그램이 프랑스어로 인사합니다:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

CurrentUICulture가 있는 줄이 없으면 프로그램은 시스템의 언어를 따릅니다.

## 6. 계속 배우기 {#more}

번역 프로젝트는 여러 파일의 텍스트를 한 목록에 표시하고, 용어를 통일하며, 누가 텍스트를 확인했는지 기록합니다.

[설명서 열기](../../../manual/translation-projects.md)

## 더 읽을거리 {#read-more}

- [Translate .resx files](../../../manual/translator.md)
