# 단위 테스트

**단위 테스트** 패널은 솔루션의 테스트를 찾아 실행하고 무엇이 통과했는지 보여 줍니다. 왼쪽, **프로젝트** 패널 옆에 있습니다. 보이지 않으면 **보기** 메뉴에서 여세요.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Test your code](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Microsoft.Testing.Platform 사용 {#microsoft-testing-platform}

패널은 테스트 프로젝트 자체에 내장된 테스트 러너인 [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro)을 통해 테스트를 실행합니다. 이전 VSTest 러너는 지원하지 않습니다. 이는 프로젝트 템플릿에 영향을 줍니다. .NET 10 SDK의 **xUnit Test Project**, **MSTest Test Project**, **NUnit Test Project** 템플릿은 VSTest 프로젝트를 만듭니다. 패널은 소스에서 테스트를 나열하지만 실행할 수 없으며, 이 절의 링크와 함께 그렇게 알려 줍니다.

### 새 프로젝트 {#a-new-project}

최신 .NET SDK의 템플릿은 xUnit v3 선택이나 MSTest와 NUnit의 테스트 러너 옵션처럼 새 프로젝트 창에서 올바른 러너를 옵션으로 제공할 수 있습니다. 거기에서 선택하세요. .NET 10 템플릿에는 xUnit과 NUnit에 그런 옵션이 없으므로 프로젝트를 만든 뒤 프로젝트 파일을 바꾸세요.

### 기존 VSTest 프로젝트 {#an-existing-vstest-project}

프로젝트 파일을 다음과 같이 바꾸고, 세 경우 모두 `OutputType`을 `Exe`로 설정합니다.

- **xUnit:** `xunit` 대신 `xunit.v3`를 참조하고 `UseMicrosoftTestingPlatformRunner`를 `true`로 설정합니다. `Microsoft.NET.Test.Sdk`와 `xunit.runner.visualstudio` 참조를 제거합니다.
- **MSTest:** `EnableMSTestRunner`를 `true`로 설정합니다.
- **NUnit:** `EnableNUnitRunner`를 `true`로 설정합니다.

그런 다음 솔루션을 빌드합니다. 패널은 빌드 후에 프로젝트를 인식합니다.

OpenDevelop 6.0.0 이하에서는 솔루션을 닫고 다시 열 때까지 패널이 변경을 보지 못합니다.

## 테스트 실행 {#run-tests}

![성공적으로 실행한 뒤의 단위 테스트 패널](../../manual/images/unit-tests.png)

패널은 마지막 빌드의 테스트를 나열하므로 먼저 솔루션을 빌드합니다. 그런 다음 **분석 > 테스트** 메뉴를 사용합니다.

| 하려는 일 | 명령 |
|---|---|
| 솔루션의 모든 테스트 실행 | **분석 > 테스트 > 모든 테스트 실행** |
| 한 프로젝트의 테스트 실행 | **분석 > 테스트 > 현재 프로젝트의 테스트 실행** |
| 실행 중지 | **분석 > 테스트 > 테스트 중지** |

같은 명령이 패널의 도구 모음에도 있습니다. 일부 테스트만 실행하려면 패널에서 프로젝트, 클래스 또는 테스트를 마우스 오른쪽 단추로 클릭하고 **테스트 실행**을 선택합니다.

녹색 원은 통과한 테스트, 빨간 원은 실패한 테스트입니다. 패널 아래쪽 줄에 개수가 표시됩니다. **출력** 패널의 **단위 테스트** 범주에는 테스트마다 한 줄씩 실행 텍스트가 있습니다.

## 테스트 디버그 {#debug-a-test}

패널에서 테스트를 마우스 오른쪽 단추로 클릭하고 **디버거와 함께 실행**을 선택합니다. 디버거는 프로그램에서처럼 설정한 중단점과, 어설션이 실패하는 테스트 줄에서 멈춥니다. [디버깅](debugging.md)을 참조하세요.

## 테스트로 이동 {#go-to-a-test}

패널에서 테스트를 마우스 오른쪽 단추로 클릭하고 **정의로 가기**를 선택해 소스를 엽니다.

## 옵션 {#options}

**도구 > 옵션 > 도구 > 단위 테스트**에 패널의 옵션이 있습니다.
