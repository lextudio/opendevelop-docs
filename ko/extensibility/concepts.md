# 확장의 작동 방식

다섯 가지 개념이 API의 대부분을 설명합니다.

## 1. 기여는 등록하지 않고 선언합니다 {#1-contributions-are-declared-not-registered}

확장은 `[Contribution]`으로 표시한 클래스와 정적 속성으로 이루어집니다. 명령, 도구 창, 설정 등입니다. 정확히 하나의 클래스가 `Extension`에서 파생되어 확장 전체를 설명합니다.

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

첫 번째 인수는 확장의 식별자입니다. OpenDevelop이 업데이트를 인식하는 데 사용하므로 모든 버전에서 같게 유지하세요.

빌드가 구성을 읽어 `.addin` 매니페스트에 기록합니다. 따라서 OpenDevelop은 코드를 로드하지 않고도 메뉴 항목을 표시할 수 있습니다. 그 결과 한 가지 제약이 있습니다. 구성은 빌드 시점에 평가되므로 실행할 때만 알 수 있는 것에 의존해서는 안 됩니다.

## 2. 확장은 자체 프로세스에서 실행됩니다 {#2-an-extension-runs-in-its-own-process}

기본적으로 OpenDevelop은 확장의 기여가 처음 사용될 때 별도의 프로세스에서 확장을 시작합니다. 확장이 비정상 종료해도 IDE는 계속 실행됩니다.

프로젝트 형식이나 디자이너 보기처럼 IDE 프로세스에서만 작동하는 것이 필요할 때만 `ExtensionConfiguration`에서 `RequiresInProcessHosting = true`를 설정하세요. 그러면 이 보호를 포기하게 됩니다.

API는 두 경우 모두 같습니다.

## 3. 모든 것은 비동기입니다 {#3-everything-is-asynchronous}

IDE에 대한 모든 호출은 `Task`를 반환하고 마지막 매개 변수로 `CancellationToken`을 받습니다. 여러분의 코드는 백그라운드 스레드에서 실행되며 IDE의 UI 스레드에서는 절대 실행되지 않습니다.

- 전달받은 토큰을 그대로 넘기세요.
- `.Result`나 `.Wait()`로 차단하지 마세요.

## 4. 스냅숏을 받고, 변경은 배치로 합니다 {#4-you-get-snapshots-and-you-change-things-in-batches}

API는 IDE의 살아 있는 객체를 절대 주지 않습니다. 여러분은 *스냅숏*, 즉 특정 시점의 문서나 프로젝트를 담은 변하지 않는 복사본을 읽습니다. 무언가를 변경하려면 스냅숏을 가리키는 *배치*를 보냅니다.

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

스냅숏을 만든 뒤에 사용자가 무언가를 입력했다면 배치 전체가 실패하고 아무것도 바뀌지 않습니다. `response.Succeeded`를 확인하고, 적절하다면 새 스냅숏을 만들어 다시 시도하세요.

## 5. 제약 조건은 데이터입니다 {#5-constraints-are-data}

`EnabledWhen`과 `VisibleWhen`은 명령을 사용할 수 있는 시점을 정합니다. 여러분의 코드가 아니라 IDE가 직접 평가하는 설명이므로, 확장이 로드되어 있지 않아도 됩니다.

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

제약 조건은 `&`, `|`, `!`로 결합합니다. 검사할 수 있는 값은 `ClientContextKey`에 나열되어 있습니다.

## API의 영역 {#the-areas-of-the-api}

기여 안에서 `Extensibility`를 통해 다음 영역에 접근합니다.

| 영역 | 용도 |
|---|---|
| `Shell()` | 프롬프트, 대화 상자, 파일 선택기, 진행률, 클립보드, 도구 창 |
| `Documents()` | 파일 열기, 저장, 닫기와 문서 이벤트 |
| `Editor()` | 열려 있는 편집기의 텍스트, 선택 영역, 옵션, 그리고 편집 |
| `Workspaces()` | [솔루션과 프로젝트](projects.md) |
| `Views()` | 출력 패널의 채널 |
| `Languages()` | 진단과 언어 서버 |
| `Settings()` | 설정 읽기와 쓰기 |
| `Configuration()` | 확장이 자체적으로 저장하는 데이터 |

## 자체 서비스 {#your-own-services}

서비스를 등록하려면 `Extension` 클래스에서 `InitializeServices`를 재정의합니다. 기여는 생성자를 통해 서비스를 받습니다.

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## 버전 {#versions}

API에는 OpenDevelop 버전과 별개인 자체 버전, 즉 *계약 버전*이 있습니다. 새 부 버전은 API에 추가만 합니다. 새 주 버전은 일부를 제거하거나 변경할 수 있습니다. 확장은 주 버전이 같고 부 버전이 빌드할 때 사용한 버전 이상인 모든 OpenDevelop에서 실행됩니다. 그렇지 않으면 OpenDevelop은 확장을 사용하지 않도록 설정하고 사용자에게 이유를 알려 줍니다. 따라서 지원하려는 가장 오래된 OpenDevelop을 대상으로 빌드하세요.

이 약속은 다음에는 적용되지 않습니다.

- 아래의 [실험적 API](#experimental-api)
- `HostContribution`이 지정하는 클래스 같은 IDE 자체의 클래스. 이는 `RequiresInProcessHosting`을 사용하는 확장을 위한 것이며 OpenDevelop 버전마다 바뀔 수 있습니다.
- 텍스트로 적는 이름: `CommandPlacement.AtPath`의 경로와 `Icons.16x16.FindIcon` 같은 이미지 리소스. 가능하면 `CommandPlacement.KnownPlacements`와 `ImageMoniker.KnownValues`를 사용하세요.

### 실험적 API {#experimental-api}

일부 형식과 멤버에는 호환성 약속이 없습니다. 이를 사용하면 컴파일러가 오류를 보고하며, [API 참조](../../extensibility/reference/README.md)에서는 **Experimental** 표시와 함께 나열됩니다.

| 오류 | 표시 대상 |
|---|---|
| `ODEXT001` | 시각적 디자이너를 추가하는 `OpenDevelop.Extensibility.Designers`. 형태가 아직 바뀌고 있어 OpenDevelop 자체 디자이너만 사용합니다. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting`과 몇몇 다른 멤버. IDE 자체가 구현하고 호출합니다. 확장에는 필요하지 않습니다. |
| `ODEXT003` | OpenDevelop 고유의 API로, VisualStudio.Extensibility에는 이에 해당하는 것이 없습니다. 형태가 아직 확정되지 않았습니다. |

이들은 부 버전을 포함한 어떤 버전에서든 바뀌거나 사라질 수 있습니다. 디자이너를 출시하고 싶다면 [이슈를 열어](https://github.com/lextudio/OpenDevelop/issues) 무엇이 필요한지 알려 주세요.
