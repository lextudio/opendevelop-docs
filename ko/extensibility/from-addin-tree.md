# AddIn 트리 API에서 옮겨오기

버전 5.9.8까지 OpenDevelop 추가 기능은 SharpDevelop에서 물려받은 API를 사용했습니다. `AbstractMenuCommand` 같은 클래스를 AddIn 트리에 배치하는 손으로 작성한 `.addin` 파일입니다. OpenDevelop 6.0.0은 이를 `OpenDevelop.Extensibility`로 대체하고 사용 중단 처리합니다.

사용 중단이란 이 클래스들이 6.0.0에도 여전히 있지만, 사용하는 곳에서 컴파일러가 `OD0001` 경고를 보고한다는 뜻입니다. 새 추가 기능을 이 클래스들로 시작하지 말고, 기존 추가 기능은 옮길 계획을 세우세요.

일부 다른 오래된 형식은 없어졌습니다. 6.0.0은 `ICSharpCode.SharpDevelop` 어셈블리에서 OpenDevelop도 자체 추가 기능도 사용하지 않는 public 형식 49개를 제거했습니다. 사용되지 않는 NuGet 엔진과 옛 클래스 모델의 일부 등입니다. 이 중 하나를 사용하는 추가 기능은 6.0.0을 대상으로 더 이상 컴파일되지 않습니다. 직접 대체할 것은 없으므로 아래 표에서 해당 작업을 찾아보세요.

## 무엇이 무엇을 대체하는가 {#what-replaces-what}

| AddIn 트리 API | OpenDevelop.Extensibility |
|---|---|
| 손으로 작성한 `.addin` 파일 | `[Contribution]` 클래스. 빌드가 파일을 만듭니다 |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator`와 `<Condition>` | `ClientContextKey`를 사용하는 [`ActivationConstraint`](concepts.md#5-constraints-are-data) |
| `IDoozer` | 직접 대응하는 것이 없습니다. `HostContribution`이 IDE의 일부 확장 지점을 지원하며, 프로세스 내에서만 사용할 수 있습니다. |
| IDE와 함께 시작하는 명령 | `CommandConfiguration`의 `RunAtStartup` |
| 패널 | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| 옵션 패널 | [설정](settings.md), 또는 자체 페이지를 위한 `OptionsPage` |

정적 서비스 클래스도 사용 중단됩니다. `Extensibility`는 두 호스팅 모델 모두에서 작동합니다. IDE 프로세스에서 실행되고 `Extensibility`를 사용할 수 없는 코드는 사용 중단되지 않은 `SD`의 서비스 객체를 사용할 수 있습니다.

| 정적 클래스 | 확장 부분에서 | 프로세스 내, `Extensibility` 없이 |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | `Extensibility.Settings()`로 읽는 `Setting` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` 및 기타 빌드 명령 | `Workspaces().BuildAsync`, `RebuildAsync` 또는 `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` 또는 `RunAsync` | `SD.Debugger` |

## 두 단계로 옮기기 {#move-in-two-steps}

한 번에 모든 것을 다시 작성할 필요는 없습니다.

1. **먼저 기여를 바꿉니다.** `.addin` 파일과 명령 클래스를 대체하고, `ExtensionConfiguration`에서 `RequiresInProcessHosting = true`를 설정합니다. 그러면 확장은 계속 IDE 프로세스에서 실행되며, 기존 코드가 IDE의 서비스를 사용할 수 있습니다.
2. **그런 다음 IDE 프로세스를 벗어납니다.** IDE 서비스 호출을 `Extensibility`로 바꾸고 `RequiresInProcessHosting`을 제거합니다. 프로세스 내에서만 작동하는 것이 필요하다면 이 단계를 건너뛰세요.

## 주의할 점 {#what-to-watch-for}

- **스레드:** `ExecuteCommandAsync`는 백그라운드 스레드에서 실행됩니다. 기존 명령은 UI 스레드에서 실행되었습니다. IDE 자체 객체를 다루는 프로세스 내 명령은 `MainThreadCommand`에서 파생할 수 있습니다.
- **사용자 바로 가기 키:** 사용자가 바꾼 바로 가기 키는 명령의 전체 클래스 이름에 속합니다. 바로 가기 키를 유지하려면 그 이름을 유지하세요.
- **항목 id:** 다른 추가 기능이 여러분의 항목 옆에 자신의 항목을 배치한다면 `ItemId`로 이전 id를 유지하세요.
- **식별자:** 사용자가 두 번째 추가 기능이 아니라 업데이트를 받도록, `ExtensionMetadata`의 첫 번째 인수에 이전 매니페스트의 식별자를 유지하세요.
- **이전 버전의 IDE:** 이식한 추가 기능은 5.9.8 이하에서 실행되지 않습니다. 해당 사용자를 위해 마지막 이전 릴리스를 계속 제공하세요.
