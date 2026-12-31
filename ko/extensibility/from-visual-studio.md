# Visual Studio에서 넘어오기

`OpenDevelop.Extensibility`는 Microsoft의 [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) SDK 설계를 따릅니다. 그 SDK를 안다면 대부분의 이름을 알아볼 것입니다. 그래도 별도의 구현이므로 바이너리 및 소스 호환성이 없으며, Visual Studio 확장은 이식하고 다시 빌드해야 합니다.

이전 VSSDK(`AsyncPackage`, `.vsct` 파일, MEF 편집기 구성 요소)를 기반으로 하는 확장은 여기에 직접 대응하는 것이 없습니다.

## 이름 {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | 동일 |
| `Command`, `CommandConfiguration`, `ToggleCommand` | 동일 |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | 동일. 도구 모음도 `MenuChild`를 사용합니다 |
| `GroupPlacement` | `SeparatorBefore`와 `Order`, 또는 `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | 동일. 키가 더 많습니다 |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | `int` 오프셋 |
| `Selection` | `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | 동일 |
| `LanguageServerProvider` | 동일 |
| `DebuggerVisualizerProvider` | 동일 |

## 차이점 {#differences}

- **편집:** 배치는 스냅숏을 직접 받습니다. `batch.Replace(view.Document, range, text)`. `AsEditable(batch)`는 없습니다.
- **XAML:** XAML을 문자열로 `RemoteUserControl`에 전달합니다. 클래스 이름을 가진 포함 리소스를 통해 찾지 않습니다.
- **매니페스트:** `.vsixmanifest`가 없습니다. 빌드가 여러분의 코드에서 `.addin` 파일을 만듭니다.
- **패키지:** `.vsix` 대신 `.odaddin` 파일이며, Marketplace 대신 GitHub Releases에 게시합니다.
- **플랫폼:** OpenDevelop은 macOS와 Linux에서도 실행됩니다. Windows 전용 API를 피하거나, `ExtensionMetadata`의 `InstallationTargetOperatingSystems`로 확장을 제한하세요.
- **언어 서비스:** Roslyn 작업 영역처럼 Visual Studio 자체에 속하는 모든 것을 사용할 수 있는 것은 아닙니다.
