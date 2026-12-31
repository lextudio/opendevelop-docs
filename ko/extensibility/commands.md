# 명령

명령은 사용자가 메뉴, 도구 모음, 키보드에서 실행할 수 있는 것입니다. `Command`에서 파생하고, 클래스에 `[Contribution]`을 표시하고, `CommandConfiguration`에서 설명합니다.

```csharp
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	// ...
}
```

전체 코드는 [InsertGuid](../../extensibility/samples/InsertGuid) 샘플에 있습니다.

## 명령이 표시되는 위치 {#where-a-command-appears}

`CommandPlacement.KnownPlacements`에는 IDE의 메뉴, 상황에 맞는 메뉴, 도구 모음이 나열됩니다. 명령은 여러 위치에 배치할 수 있습니다.

| 원하는 것 | 사용 |
|---|---|
| 메뉴 안에서 명령의 순서 정하기 | `Order`, 그리고 위에 구분선을 넣으려면 `SeparatorBefore` |
| IDE의 항목 옆에 명령 두기 | 해당 항목의 id와 함께 `InsertBefore` 또는 `InsertAfter` |
| 한 위치에서만 다른 순서 사용하기 | `placement.WithPriority(...)` 또는 `placement.WithInsertPosition(...)` |
| 하위 메뉴 만들기 | `CommandPlacement.Submenu(...)`, 또는 하위 항목이 있는 `MenuConfiguration` |

## 모양 {#how-it-looks}

- `Icon`은 `ImageMoniker.KnownValues` 중 하나 또는 IDE의 이미지 리소스 이름을 받습니다.
- `IconSettings`는 아이콘만 표시할지, 아이콘과 텍스트를 함께 표시할지 선택합니다.
- `TooltipText`는 도구 설명입니다.

## 바로 가기 키 {#shortcuts}

`CommandShortcut`은 보조 키를 포함한 키 하나이거나, `Ctrl+K, Ctrl+C` 같은 코드(chord)를 이루는 연속된 두 키입니다. 키 이름은 WPF의 `Key` 열거형 이름입니다(`G`, `F8`, `D1`, `OemPlus`). 바로 가기 키는 기본값일 뿐입니다. 사용자는 **도구 > 옵션 > 일반 > 키보드**에서 바꿀 수 있습니다.

특정 위치에서만 키로 명령을 실행해야 한다면 바로 가기 키의 `ActivationConstraint`를 설정합니다. 제약 조건이 충족되지 않는 동안에는 다른 명령이 그 키를 사용할 수 있습니다. 사용자가 직접 선택한 바로 가기 키는 항상 작동합니다.

## 사용할 수 있는 시점 {#when-it-is-available}

IDE가 스스로 평가할 수 있는 조건에는 `EnabledWhen`과 `VisibleWhen`을 사용합니다. [확장의 작동 방식](concepts.md#5-constraints-are-data)에 설명되어 있습니다. 여러분의 코드만 답을 안다면 `SetEnabledState` 또는 `SetVisibilityState`를 호출합니다. 두 메서드 모두 `null`을 전달할 때까지 제약 조건보다 우선합니다.

`DisableDuringExecution`을 설정하면 명령이 아직 실행 중인 동안에는 명령이 무시됩니다.

## 사용자가 보고 있던 것 {#what-the-user-was-looking-at}

`IClientContext`는 사용자가 명령을 실행한 순간의 상황을 설명합니다.

| 호출 | 결과 |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | 활성 문서 |
| `context.GetSelectedPathAsync(...)` | 클릭한 항목(예: 솔루션 탐색기의 파일) |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | 활성 편집기의 텍스트, 선택 영역, 캐럿 |

해당하는 것이 없으면 모두 `null`을 반환하므로 확인해야 합니다.

## 다른 종류의 명령 {#other-kinds-of-commands}

- **확인란:** `ToggleCommand`에서 파생하고 `IsChecked`를 설정합니다.
- **시작할 때마다:** `RunAtStartup`을 설정합니다. 그러면 IDE가 매번 여러분의 프로세스를 시작하므로 꼭 필요할 때만 사용하세요.
- **실행할 때만 알 수 있는 목록:** `DynamicCommandAnchor`를 참조하세요.

자세한 내용은 [참조](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md)에 있습니다.
