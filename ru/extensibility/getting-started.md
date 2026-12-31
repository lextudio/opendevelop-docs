# Начало работы

Это руководство создаёт расширение с одной командой, запускает его и показывает, куда двигаться дальше.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Чтобы выполнять шаги в самой IDE, используйте пошаговое руководство: [Напишите простое расширение](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Прежде чем начать {#before-you-start}

Вам понадобятся:

- OpenDevelop 6.0.0 или новее, которая содержит API и средства сборки для него;
- .NET 11 SDK.

Исходный код OpenDevelop не нужен.

## Создайте проект {#create-the-project}

В OpenDevelop выберите **Файл > Создать > Решение** и шаблон **OpenDevelop Extension**. Он создаёт три файла:

| Файл | Назначение |
|---|---|
| Файл проекта | Задаёт `OpenDevelopUseExtensibility` и находит установленную OpenDevelop, с которой выполнять сборку |
| `ExtensionEntryPoint.cs` | Называет расширение, его версию и издателя |
| `HelloCommand.cs` | Команда в меню **Инструменты** |

Можно начать и с копии примера [HelloCommand](../../extensibility/samples/HelloCommand). Общие настройки проектов примеры хранят в [Directory.Build.props](../../extensibility/samples/Directory.Build.props), поэтому скопируйте и этот файл.

## Посмотрите на команду {#look-at-the-command}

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

- `[Contribution]` сообщает сборке, что этот класс добавляет что-то в IDE.
- `CommandConfiguration` говорит, как называется команда и где она появляется.
- `ExecuteCommandAsync` выполняется, когда пользователь выбирает команду.
- `Extensibility` — это путь ко всем частям API. `Shell()` — одна из его областей.

Манифест писать не нужно. Сборка создаёт файл `.addin` из ваших классов `[Contribution]`.

## Запустите и отладьте {#run-and-debug-it}

Нажмите **F5** в OpenDevelop. Запустится вторая OpenDevelop с загруженным вашим расширением и собственной конфигурацией, так что ваши обычные настройки не затрагиваются. Выберите **Инструменты > Say Hello**; у команды из шаблона похожее имя.

Без IDE соберите проект и запустите OpenDevelop с выходной папкой:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

В Windows и Linux используйте путь к вашей OpenDevelop.

## Если что-то не работает {#if-something-does-not-work}

| Симптом | Причина |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop находится не в расположении по умолчанию. Задайте в `OPENDEVELOP_APP_PATH` путь к её исполняемому файлу. |
| Сборка находит OpenDevelop, но не `OpenDevelop.Extensibility` | Эта OpenDevelop слишком старая. Установите 6.0.0 или новее. |
| Команды нет в меню | У класса нет атрибута `[Contribution]`, или в его конфигурации нет размещения. |

## Дальше {#next}

Прочитайте [Как устроены расширения](concepts.md), а затем руководство по нужной части.
