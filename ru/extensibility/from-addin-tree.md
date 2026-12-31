# Переход с API на основе дерева плагинов

До версии 5.9.8 плагины OpenDevelop использовали API, унаследованный от SharpDevelop: написанный вручную файл `.addin`, который размещает в дереве плагинов классы вроде `AbstractMenuCommand`. OpenDevelop 6.0.0 заменяет его на `OpenDevelop.Extensibility` и объявляет устаревшим.

«Устаревший» означает, что эти классы в 6.0.0 всё ещё существуют и что компилятор выдаёт предупреждение `OD0001` там, где вы их используете. Не начинайте с ними новый плагин и запланируйте перенос существующих.

Некоторых других старых типов больше нет. В 6.0.0 удалены 49 открытых типов сборки `ICSharpCode.SharpDevelop`, которые не использовали ни OpenDevelop, ни её собственные плагины, например неиспользуемый движок NuGet и части старой модели классов. Плагин, использующий один из них, больше не компилируется с 6.0.0. Прямой замены у них нет; ищите нужную задачу в таблице ниже.

## Что чем заменяется {#what-replaces-what}

| API на основе дерева плагинов | OpenDevelop.Extensibility |
|---|---|
| Написанный вручную файл `.addin` | Классы `[Contribution]`; файл создаёт сборка |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` и `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) с `ClientContextKey` |
| `IDoozer` | Прямого аналога нет. `HostContribution` покрывает некоторые точки расширения IDE, только внутри процесса. |
| Команда, запускаемая вместе с IDE | `RunAtStartup` в `CommandConfiguration` |
| Панель | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Панель параметров | [Параметры](settings.md) или `OptionsPage` для собственной страницы |

Статические классы служб тоже устарели. `Extensibility` работает в обеих моделях размещения. Код, который выполняется в процессе IDE и не имеет под рукой `Extensibility`, может использовать объекты служб `SD`, которые не устарели.

| Статический класс | В части расширения | Внутри процесса, без `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | `Setting`, читается через `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` и другие команды сборки | `Workspaces().BuildAsync`, `RebuildAsync` или `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` или `RunAsync` | `SD.Debugger` |

## Переход в два шага {#move-in-two-steps}

Переписывать всё сразу не обязательно.

1. **Сначала измените вклады.** Замените файл `.addin` и классы команд и установите `RequiresInProcessHosting = true` в вашем `ExtensionConfiguration`. Тогда расширение по-прежнему выполняется в процессе IDE, где ваш существующий код может пользоваться службами IDE.
2. **Затем выйдите из процесса IDE.** Замените обращения к службам IDE на `Extensibility` и уберите `RequiresInProcessHosting`. Пропустите этот шаг, если вам нужно то, что работает только внутри процесса.

## На что обратить внимание {#what-to-watch-for}

- **Потоки:** `ExecuteCommandAsync` выполняется в фоновом потоке. Старые команды выполнялись в потоке пользовательского интерфейса. Команды внутри процесса, работающие с собственными объектами IDE, можно наследовать от `MainThreadCommand`.
- **Пользовательские сочетания клавиш:** сочетание, изменённое пользователем, привязано к полному имени класса команды. Сохраните это имя, чтобы сочетание не потерялось.
- **Идентификаторы пунктов:** если другие плагины размещают свои пункты рядом с вашими, сохраните старый id с помощью `ItemId`.
- **Идентичность:** сохраните идентификатор старого манифеста первым аргументом `ExtensionMetadata`, чтобы пользователи получили обновление, а не второй плагин.
- **Старые версии IDE:** перенесённый плагин не работает в 5.9.8 и более ранних. Оставьте для этих пользователей доступным ваш последний старый выпуск.
