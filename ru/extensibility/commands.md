# Команды

Команда — это то, что пользователь может запустить из меню, панели инструментов или с клавиатуры. Унаследуйте класс от `Command`, пометьте его атрибутом `[Contribution]` и опишите в `CommandConfiguration`.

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

Полный код — в примере [InsertGuid](../../extensibility/samples/InsertGuid).

## Где появляется команда {#where-a-command-appears}

`CommandPlacement.KnownPlacements` перечисляет меню, контекстные меню и панели инструментов IDE. У команды может быть несколько мест размещения.

| Чтобы | Используйте |
|---|---|
| Упорядочить свои команды в меню | `Order`, а для разделительной линии сверху — `SeparatorBefore` |
| Разместить команду рядом с одним из пунктов самой IDE | `InsertBefore` или `InsertAfter` с id этого пункта |
| Задать другой порядок только в одном месте размещения | `placement.WithPriority(...)` или `placement.WithInsertPosition(...)` |
| Создать подменю | `CommandPlacement.Submenu(...)` или `MenuConfiguration` с дочерними элементами |

## Как она выглядит {#how-it-looks}

- `Icon` принимает одно из значений `ImageMoniker.KnownValues` или имя ресурса изображения IDE.
- `IconSettings` выбирает между одним значком и значком с текстом.
- `TooltipText` — это всплывающая подсказка.

## Сочетания клавиш {#shortcuts}

`CommandShortcut` — это одна клавиша с модификаторами или две подряд для аккорда вроде `Ctrl+K, Ctrl+C`. Клавиши называются так же, как в перечислении `Key` из WPF: `G`, `F8`, `D1`, `OemPlus`. Сочетания клавиш — лишь значения по умолчанию. Пользователи меняют их в разделе **Инструменты > Параметры > Общие > Клавиатура**.

Задайте `ActivationConstraint` для сочетания клавиш, если клавиша должна запускать команду только в некоторых местах. Пока ограничение не выполняется, клавишу могут использовать другие команды. Сочетание, выбранное пользователем, работает всегда.

## Когда она доступна {#when-it-is-available}

Используйте `EnabledWhen` и `VisibleWhen` для условий, которые IDE может вычислить сама; о них рассказывает раздел [Как устроены расширения](concepts.md#5-constraints-are-data). Если ответ знает только ваш код, вызовите `SetEnabledState` или `SetVisibilityState`. Оба переопределяют ограничение, пока вы не передадите `null`.

Установите `DisableDuringExecution`, чтобы игнорировать команду, пока она ещё выполняется.

## Что было перед глазами пользователя {#what-the-user-was-looking-at}

`IClientContext` описывает момент, когда пользователь запустил команду:

| Вызов | Результат |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Активный документ |
| `context.GetSelectedPathAsync(...)` | Элемент, по которому щёлкнули, например файл в обозревателе решений |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Текст, выделение и позиция курсора в активном редакторе |

Все они возвращают `null`, если ничего такого нет, поэтому проверяйте это.

## Другие виды команд {#other-kinds-of-commands}

- **Флажок:** унаследуйте класс от `ToggleCommand` и задайте `IsChecked`.
- **При каждом запуске:** задайте `RunAtStartup`. Тогда IDE запускает ваш процесс каждый раз, поэтому пользуйтесь этим умеренно.
- **Список, известный только во время выполнения:** см. `DynamicCommandAnchor`.

Подробности — в [справочнике](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md).
