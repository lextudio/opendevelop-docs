# Переход с Visual Studio

`OpenDevelop.Extensibility` следует устройству SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) от Microsoft. Если вы знакомы с этим SDK, вы узнаете большинство имён. Тем не менее это отдельная реализация: двоичной совместимости и совместимости исходного кода нет, и расширение Visual Studio нужно перенести и пересобрать.

У расширений на основе старого VSSDK (`AsyncPackage`, файлы `.vsct`, компоненты редактора MEF) прямого аналога здесь нет.

## Имена {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Так же |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Так же |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Так же; панели инструментов тоже используют `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` и `Order` либо `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Так же, но ключей больше |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Смещение типа `int` |
| `Selection` | `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Так же |
| `LanguageServerProvider` | Так же |
| `DebuggerVisualizerProvider` | Так же |

## Различия {#differences}

- **Редактирование:** пакет изменений принимает снимок напрямую: `batch.Replace(view.Document, range, text)`. Метода `AsEditable(batch)` нет.
- **XAML:** вы передаёте XAML в `RemoteUserControl` строкой. Он не ищется во встроенном ресурсе с именем класса.
- **Манифест:** файла `.vsixmanifest` нет. Сборка создаёт файл `.addin` из вашего кода.
- **Пакет:** файл `.odaddin` вместо `.vsix`, публикуется в GitHub Releases, а не в Marketplace.
- **Платформы:** OpenDevelop работает также в macOS и Linux. Избегайте API, доступных только в Windows, или ограничьте расширение с помощью `InstallationTargetOperatingSystems` в его `ExtensionMetadata`.
- **Языковые службы:** доступно не всё, что относится к самой Visual Studio, например рабочие области Roslyn.
