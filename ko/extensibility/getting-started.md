# 시작하기

이 가이드에서는 명령 하나를 가진 확장을 만들어 실행하고, 다음에 어디를 보면 되는지 안내합니다.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Write a simple add-in](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## 시작하기 전에 {#before-you-start}

필요한 것:

- API와 빌드 도구가 들어 있는 OpenDevelop 6.0.0 이상
- .NET 11 SDK

OpenDevelop 소스 코드는 필요하지 않습니다.

## 프로젝트 만들기 {#create-the-project}

OpenDevelop에서 **파일 > 새로 만들기 > 솔루션**을 선택하고 **OpenDevelop Extension** 템플릿을 고릅니다. 파일 세 개가 만들어집니다.

| 파일 | 용도 |
|---|---|
| 프로젝트 파일 | `OpenDevelopUseExtensibility`를 설정하고, 빌드 대상으로 설치된 OpenDevelop을 찾습니다 |
| `ExtensionEntryPoint.cs` | 확장의 이름, 버전, 게시자를 지정합니다 |
| `HelloCommand.cs` | **도구** 메뉴의 명령 |

[HelloCommand](../../extensibility/samples/HelloCommand) 샘플의 복사본에서 시작할 수도 있습니다. 샘플은 공유 프로젝트 설정을 [Directory.Build.props](../../extensibility/samples/Directory.Build.props)에 두므로 그 파일도 복사하세요.

## 명령 살펴보기 {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]`은 이 클래스가 IDE에 무언가를 추가한다고 빌드에 알려 줍니다.
- `CommandConfiguration`은 명령의 이름과 표시 위치를 지정합니다.
- `ExecuteCommandAsync`는 사용자가 명령을 선택하면 실행됩니다.
- `Extensibility`는 API의 모든 부분으로 가는 통로입니다. `Shell()`은 그 영역 중 하나입니다.

작성할 매니페스트는 없습니다. 빌드가 `[Contribution]` 클래스에서 `.addin` 파일을 만듭니다.

## 실행하고 디버그하기 {#run-and-debug-it}

OpenDevelop에서 **F5**를 누릅니다. 확장이 로드되고 자체 구성을 가진 두 번째 OpenDevelop이 시작되므로 평소 설정은 영향을 받지 않습니다. **도구 > Say Hello**를 선택합니다. 템플릿의 명령도 이름이 비슷합니다.

IDE 없이 하려면 프로젝트를 빌드하고 출력 폴더를 지정하여 OpenDevelop을 시작합니다.

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Windows와 Linux에서는 자신의 OpenDevelop 경로를 사용하세요.

## 문제가 있는 경우 {#if-something-does-not-work}

| 증상 | 원인 |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop이 기본 위치에 없습니다. `OPENDEVELOP_APP_PATH`를 실행 파일 경로로 설정하세요. |
| 빌드가 OpenDevelop은 찾지만 `OpenDevelop.Extensibility`는 찾지 못함 | OpenDevelop이 너무 오래되었습니다. 6.0.0 이상을 설치하세요. |
| 메뉴에 명령이 없음 | 클래스에 `[Contribution]` 특성이 없거나, 구성에 배치 위치가 없습니다. |

## 다음 단계 {#next}

[확장의 작동 방식](concepts.md)을 읽은 다음, 필요한 부분의 가이드를 읽으세요.
