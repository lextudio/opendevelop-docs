# 한 솔루션의 여러 프로젝트

실제 프로그램은 앱과 앱이 사용하는 클래스 라이브러리처럼 두 개 이상의 프로젝트인 경우가 많습니다. 이 페이지에서는 바로 그것을 만들고 실행합니다. **프로젝트** 패널의 다른 명령은 [프로젝트와 솔루션](projects.md)을 참조하세요.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Work with several projects](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## 앱으로 시작하기 {#start-with-the-app}

[첫 번째 프로젝트](first-project.md)에서처럼 `App`이라는 **Console App**을 만듭니다. 솔루션은 `App.slnx`입니다.

## 클래스 라이브러리 추가 {#add-a-class-library}

**프로젝트** 패널에서 솔루션을 마우스 오른쪽 단추로 클릭하고 **추가 > 새 프로젝트...**를 선택하여 두 번째 프로젝트를 추가합니다. 예를 들어 `Lib`라는 **Class Library**입니다. **추가 > 기존 프로젝트...**는 디스크에 이미 있는 프로젝트를 추가합니다. 이 페이지에서는 라이브러리를 IDE 밖에서 만들어 `App.slnx`에 추가했으며, **새 프로젝트** 단계는 실행하지 않았습니다.

라이브러리에 클래스를 넣습니다.

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

라이브러리는 앱과 같거나 더 낮은 .NET 버전을 대상으로 해야 합니다. 더 새로운 버전을 대상으로 하면 빌드가 `NU1201: Project Lib is not compatible with net10.0`으로 중단됩니다. 라이브러리 프로젝트 파일의 `TargetFramework`를 앱의 버전으로 바꾸세요. 콘솔 앱 템플릿은 런타임이 설치되어 있으면 .NET 10을 제안하고 Class Library 템플릿은 .NET 11을 제안할 수 있으므로 확인하세요.

## 참조 추가 {#add-the-reference}

1. 프로젝트 `App`을 마우스 오른쪽 단추로 클릭하고 **참조 추가**를 선택하거나, 선택한 다음 **프로젝트 > 참조 추가**를 선택합니다.
2. **Add Reference - App** 창에서 **프로젝트** 탭에 솔루션의 다른 프로젝트가 나열됩니다. `Lib`의 확인란을 선택합니다.
3. **추가**를 선택합니다.

이제 `App.csproj`에 `<ProjectReference Include="../Lib/Lib.csproj" />` 줄이 있습니다. **찾아보기** 탭은 대신 디스크의 어셈블리를 추가합니다. 솔루션에 다른 프로젝트가 없으면 **프로젝트** 탭에 그렇게 표시됩니다.

## 사용하고 실행하기 {#use-it-and-run}

`Program.cs`의 코드를 바꿉니다.

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

**빌드 > 솔루션 빌드**를 선택합니다. `App`이 라이브러리를 참조하므로 빌드는 `Lib`를 먼저, 그다음 `App`을 만듭니다. **디버그 > 디버거 없이 실행**으로 `App`을 실행합니다. 프로그램이 `Hello, OpenDevelop!`을 출력합니다.

## 어느 프로젝트가 시작되는가 {#which-project-starts}

실행과 디버그는 시작 프로젝트(여기서는 `App`)를 시작합니다. 라이브러리는 시작할 수 없습니다. 시작 프로젝트를 바꾸거나 여러 프로그램을 함께 시작하려면 [시작 프로젝트](projects.md#the-startup-project)를 참조하세요.
