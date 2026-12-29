<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 템플릿으로 코드 생성하기

손으로 쓰기 번거로운 코드를 T4 템플릿이 작성하게 합니다.

IDE의 따라 하기 **템플릿으로 코드 생성하기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 프로그램 만들기 {#create}

"파일 > 새로 만들기 > 솔루션"을 선택합니다. 창에서 "콘솔 앱"(Console App)을 선택하고 이름을 입력한 다음 솔루션을 만듭니다.

## 2. 템플릿 작성하기 {#template}

"프로젝트" 패널에서 프로젝트를 마우스 오른쪽 단추로 클릭하고 "추가 > 새 항목"을 선택합니다. "Text Template (.tt)"를 선택하고 이름을 Planets.tt로 지정한 다음, 파일의 내용을 다음 줄로 바꿉니다:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

\<#과 #> 사이의 텍스트는 실행되는 C# 코드입니다. 나머지는 모두 결과에 들어갑니다.

파일을 저장한 다음 이 단계를 완료로 표시하세요.

## 3. 템플릿 실행하기 {#process}

이 명령은 솔루션의 모든 템플릿을 실행하고 Planets.tt 옆에 Planets.cs를 만듭니다. 템플릿을 저장해도 똑같이 작동합니다.

IDE의 단추: **T4 템플릿 처리**

## 4. 생성된 코드 사용하기 {#use}

Program.cs의 내용을 이 줄로 바꾸고 F5 키를 누릅니다. 프로그램이 Earth를 출력합니다:

```csharp
Console.WriteLine(Planets.Earth);
```

템플릿에 행성을 추가하고 저장하면 클래스에도 추가됩니다. Planets.cs는 절대 직접 바꾸지 마세요.

## 더 읽을거리 {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
