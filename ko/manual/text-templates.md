# 텍스트 템플릿(T4)

T4 템플릿은 다른 파일(클래스, 상수 목록, 텍스트 파일)을 쓰는 `.tt` 확장명의 파일입니다. **Text Templating** 추가 기능이 OpenDevelop에서 이런 템플릿을 실행합니다. **도구 > T4 템플릿 처리...**로 솔루션의 모든 템플릿을 실행합니다.

이 단계는 macOS(Apple Silicon)의 6.0.0 테스트 버전에서 Console App 프로젝트로 시험했습니다. 5.9.8은 시험하지 않았습니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
IDE에서 단계를 따라가려면 따라 하기를 사용하세요: [템플릿으로 코드 생성하기](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## 템플릿 설정 {#set-up-a-template}

이 명령은 프로젝트 항목에 생성기가 지정된 템플릿만 실행합니다. 그런 템플릿을 얻으려면 **프로젝트** 패널에서 프로젝트를 마우스 오른쪽 단추로 클릭하고 **추가 > 새 항목**을 선택한 다음 **Text Template (.tt)**을 선택합니다. 그러면 OpenDevelop이 생성기를 프로젝트 파일에 씁니다. 프로그램 코드에 따르면 **추가 > 새 파일**은 그렇게 하지 않습니다. 둘 다 시험해 보지 않았습니다.

다음 줄은 Visual Studio가 쓰는 방식대로 직접 작성했습니다.

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

`Generator` 요소가 없으면 명령은 해당 템플릿을 건너뛰고, **출력** 패널에 사용자 지정 도구가 없다고 표시합니다. 생성기는 템플릿을 실행하는 `TextTemplatingFileGenerator`와 클래스를 쓰는 `TextTemplatingFilePreprocessor`(아래 참조)입니다.

시험에서 `.tt`와 `.ttinclude` 파일은 프로젝트 패널에 나열되지 않았으므로 **파일 > 열기**로 여세요.

6.0.1부터 템플릿의 `$(TargetDir)`와 `$(TargetPath)`는 프로젝트의 빌드 출력을 가리킵니다.

## 템플릿 실행 {#run-a-template}

템플릿 `Hello.tt`는 다음과 같았습니다.

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

프로젝트를 한 번 빌드한 다음 **도구 > T4 템플릿 처리...**를 선택했습니다. `Line 1`, `Line 2`, `Line 3` 줄이 있는 `Hello.txt` 파일이 템플릿 옆에 나타났습니다. OpenDevelop이 콘솔에 쓰는 로그 텍스트에는 오류가 없었습니다. 출력 파일은 바이트 순서 표시(BOM)로 시작합니다.

시험에서 확인한 참고 사항:

- 출력 파일의 확장명은 `output` 지시문에서 가져옵니다. 지시문이 없는 템플릿은 C# 프로젝트의 코드 파일 확장명인 `.cs` 파일을 썼습니다.
- 템플릿이 `.cs` 파일을 쓰면 OpenDevelop은 템플릿에 `DependentUpon`이 설정되고 `AutoGen`이 `True`인 `Compile` 항목으로 프로젝트 파일에 추가했으며, 파일은 프로젝트 패널에 표시되었습니다.
- `<#@ include file="Common.ttinclude" #>`로 `.ttinclude` 파일을 읽었고, 그 안의 클래스 기능 블록(`<#+ ... #>`)이 작동했습니다. 포함 파일의 값이 출력에 나타났습니다.
- 템플릿 본문 안의 `$(ProjectName)` 텍스트는 그대로 쓰였습니다. 프로그램 코드에 따르면 `$(ProjectDir)` 같은 프로젝트 및 솔루션 자리 표시자는 지시문의 경로에서 바뀝니다. 텍스트의 경우만 시험했습니다.

## 템플릿 저장 {#saving-a-template}

`Hello.tt`를 열고 `v1`을 `v2`로 바꾼 뒤 파일을 저장했습니다. 그러자 명령을 다시 실행하지 않았는데도 `Hello.txt`에 `v2`가 있었습니다.

## 실행 시간에 실행되는 클래스 생성 {#generate-a-class-that-runs-at-run-time}

생성기 `TextTemplatingFilePreprocessor`를 사용하면 출력은 텍스트가 아니라 C# 클래스입니다. 템플릿 `Pre.tt`에 대해 네임스페이스 `T4Demo`와 `TransformText()` 메서드 및 기본 클래스 `PreBase`를 가진 `Pre` 클래스가 있는 `Pre.cs`를 썼습니다. 이를 호출하는 프로그램은 컴파일해 보지 않았습니다.

## 템플릿의 오류 {#errors-in-a-template}

구문 오류가 있는 템플릿(2번째 줄의 `<# int x = ; #>`)은 출력 파일을 쓰지 않습니다. 템플릿을 저장하면 **오류 목록**에 "Invalid expression term ';'" 항목이 파일 `Broken.tt`, 2번째 줄, 10번째 열과 함께 추가되었습니다. **출력** 패널의 **사용자 지정 도구** 범주에는 "Custom tool 'TextTemplatingFileGenerator' failed for"와 템플릿 경로 줄 다음에 같은 메시지가 있었습니다.

오류가 포함 파일에 있으면(`<#@ include file="Common.ttinclude" #>`) 항목에는 `Common.ttinclude`와 그 파일의 줄이 표시되었습니다. 오류를 고치고 템플릿을 다시 저장하자 항목이 사라지고 출력 파일이 작성되었습니다.

## 시험하지 않음 {#not-tried}

- Windows와 Linux.
- 새 항목 창의 **Text Template (.tt)** 템플릿과 템플릿에 대한 프로젝트 패널의 마우스 오른쪽 단추 명령.
- Visual Basic의 템플릿, `assembly`와 `parameter` 지시문.
- Console App이 아닌 프로젝트의 템플릿.
