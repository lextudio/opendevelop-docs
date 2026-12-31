# Добавление DevFlow в ваше приложение

На этой странице агент добавляется в программу [OpenAvalon](../ui-framework/openavalon.md) и вызывается. Программа — это пример TipCalculator из статьи [Перенос программы](../ui-framework/migrating.md). Для других UI-фреймворков отличаются пакет и одна строка кода; см. конец этой страницы.

## Добавьте пакет {#add-the-package}

В папке проекта:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

При подготовке этой страницы команда добавила версию 0.4.1.

## Запустите агент {#start-the-agent}

Зарегистрируйте агент при запуске приложения. В `App.xaml.cs`:

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Wpf;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

public partial class App : Application
{
    protected override void OnStartup(StartupEventArgs e)
    {
        base.OnStartup(e);
        this.AddWpfDevFlowAgent(new AgentOptions { Port = 9500 });
    }
}
```

`AgentOptions` находится в пространстве имён `Microsoft.Maui.DevFlow.Agent.Core`, которое пакет агента берёт из вышестоящего проекта DevFlow. Без параметров агент слушает порт 9223 — значение по умолчанию в исходном коде агента. Оставьте регистрацию в коде, который есть только в отладочной сборке, если не хотите, чтобы сервер был в релизной.

## Запустите и спросите {#run-it-and-ask}

Соберите и запустите программу, затем в другой оболочке:

```bash
curl http://localhost:9500/api/v1/agent/status
```

В ответ приходит документ JSON, в котором названы фреймворк, версия, порт и возможности. Для этой программы там было `"framework": "wpf"`, `"port": 9500` и `"running": true`.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

Дерево перечисляет окна и под ними элементы управления с `id`, `type`, текстом и границами. Для примера оно показало `MainWindow` с его элементами управления `TextBlock`, `TextBox` и `Button`. Используйте `id` элемента управления в следующих запросах.

## Предоставьте собственные действия {#offer-your-own-actions}

**Действие** — это статический метод, помеченный атрибутом `[DevFlowAction]`. Агент находит его и включает в список. Поместите его в класс с `[DevFlowUIThread]`, чтобы вызов выполнялся в потоке пользовательского интерфейса:

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Core;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

[DevFlowUIThread]
public static class TipActions
{
    [DevFlowAction("tip.title", Description = "Returns the title of the main window")]
    public static string Title() => Application.Current.MainWindow.Title;

    [DevFlowAction("tip.rename", Description = "Sets the title of the main window")]
    public static string Rename(string title)
    {
        Application.Current.MainWindow.Title = title;
        return Application.Current.MainWindow.Title;
    }
}
```

`GET /api/v1/invoke/actions` перечисляет действия с типом и признаком, обязателен ли каждый параметр. `POST /api/v1/invoke/actions/tip.rename` с телом `{"args":["New title"]}` вызывает одно из них. Для каждого вызова действия сначала нужна аренда; см. [HTTP API](http-api.md#lease).

## Сделайте снимок {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

В ответ приходит PNG главного окна вместе с его заголовком.

## Другие UI-фреймворки {#other-ui-frameworks}

Программа Windows Forms на OpenAvalon использует пакет `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon`. Агент запускается вместе с контекстом приложения в методе `Main` файла `Program.cs`:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

В README каждого пакета приведён вызов для его фреймворка; в пакетах для Uno, MewUI и Jalium есть похожий.

Мной эта страница проверена с версией 0.4.1 в macOS на Apple silicon и .NET 11: каждый шаг — с программой WPF, а статус, дерево и снимок — с примером Notes для Windows Forms. Windows, Linux и другие фреймворки не проверялись.
