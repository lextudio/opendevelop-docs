# Visual Basic и F# с WPF и Windows Forms

Программу WPF или Windows Forms можно писать и на Visual Basic или F#, а с [OpenAvalon](../ui-framework/openavalon.md) она работает в Windows, macOS и Linux. На этой странице сказано, что работает в каждом языке. Всё остальное о F# см. в [Проекты F#](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Чтобы выполнять шаги в самой IDE, используйте пошаговое руководство: [Ваша первая программа WPF](walkthroughs/first-wpf-program.md), [Ваша первая программа Windows Forms](walkthroughs/first-windows-forms-program.md), [Изучите Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Шаблоны {#templates}

| Шаблон | Короткое имя | Языки |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application и библиотеки WPF из .NET SDK, для WPF от Microsoft | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App и библиотеки из .NET SDK, для Windows Forms от Microsoft | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Выберите **Файл > Создать > Решение** и введите `openavalon` в поле поиска, чтобы найти первые два. Сам .NET SDK не имеет шаблона F# ни для одного из них.

Проекту Visual Basic из шаблона .NET SDK нужно одно изменение — первая строка файла проекта:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Подробнее об этом в статье [Перенос программы](../ui-framework/migrating.md).

## Конструктор {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Работает, включая события | Работает, включая события |
| F# | Работает, включая события | Недоступен. Пишите форму в коде |

В окне Visual Basic в XAML добавлена новая кнопка, и шаг создания события записал туда `Click="okButton_Click"`, а этот метод — в `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

В форме Visual Basic конструктор записал кнопку, её текст и событие в `Form1.Designer.vb`, а пустой метод — в `Form1.vb`. Шаги описаны в статье [Визуальные конструкторы](designers.md#edit-a-window-or-a-form).

## События в окне F# {#events-in-an-f-window}

В F# нет частичных классов. Сборка создаёт весь класс `MainWindow` из `MainWindow.xaml`, поэтому методы событий помещаются в класс, наследующий от него:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Запускайте программу с этим классом, а не с `MainWindow`. Каждый элемент с `x:Name` является полем окна, поэтому можно подключить событие и в коде: `window.okButton.Click.Add(fun _ -> ...)`.

Шаг создания события в конструкторе добавляет метод в класс, наследующий от окна, и записывает `Click="okButton_Click"` в XAML. Одно **Отменить** отменяет и то и другое. Новый метод пока ничего не делает:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

В шаблоне **OpenAvalon WPF Application** такой класс есть. Это `MainWindowCode` в `MainWindow.fs`, и `Program.fs` запускает программу с ним. В проекте, созданном раньше, такого класса нет. Тогда конструктор оставляет XAML как есть, а сообщение показывает строку, которую нужно добавить. Напишите класс, запускайте программу с ним и выберите событие снова.

Можно также [ввести имя метода](designers.md#event-names) в список событий. Конструктор тогда добавит метод с этим именем таким же образом.

Без метода программа всё равно собирается, но останавливается при запуске с «Method 'MainWindow.okButton_Click' not found». Начиная с OpenAvalon 12.0.0-preview.225 сборка предупреждает вас. Предупреждение `LWXSG1004` называет строку в XAML, метод и класс, которому он нужен. Мной оно замечено в проекте из нового шаблона и исчезло после добавления метода. В тестовой версии 6.0.0 в macOS конструктор также добавил метод в `MainWindowCode`, и программа собралась и запустилась.

## Сборка с OpenAvalon {#building-with-librewpf-and-librewinforms}

Эти проекты собираются в macOS на Apple silicon с .NET 11 и `OpenAvalon.Sdk` 12.0.0-preview.242. С 12.0.0-preview.220 они также были запущены мной и проработали двенадцать секунд:

| Проект | Язык |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` с изменённой первой строкой | Visual Basic |
| `winforms` с изменённой первой строкой | Visual Basic |

Мной конструктор и события окна F# проверены в тестовых версиях 6.0.0 средствами автоматизации IDE. Не проверялись Windows, Linux и проекты, использующие WPF или Windows Forms от Microsoft, которые работают только в Windows.
