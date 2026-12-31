<!-- Создано из OpenDevelop скриптом scripts/generate-walkthroughs.mjs. Не редактируйте: измените текст в IDE. -->

# Покажите данные в окне WPF

Привяжите элементы управления к данным, задайте им общий вид и покажите список.

Это пошаговое руководство **Покажите данные в окне WPF** из IDE. Там **Справка > Пошаговые руководства** показывает те же шаги и отмечает то, что вы уже сделали. В веб-версии его нет.

## 1. Создайте проект WPF {#create}

Выберите приложение WPF, введите имя и создайте решение. «OpenAvalon WPF Application» работает в Windows, macOS и Linux.

Кнопка в IDE: **Новое решение**

## 2. Привяжите один элемент управления к другому {#bind}

Откройте MainWindow.xaml и напишите эти строки между \<Grid> и \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Привязка связывает свойство с данными; здесь текст меняется вслед за тем, что вводят в поле выше.

## 3. Задайте всем текстам одинаковый вид {#style}

Добавьте эти строки над \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Стиль без имени действует на каждый TextBlock, который вы поместите в окно. У списка, который вы добавите позже, свой шаблон, и на него стиль не действует. Конструктор сразу показывает изменение.

Затем отметьте этот шаг как выполненный.

## 4. Дайте окну данные {#data}

Откройте код окна. В C# добавьте эти строки под InitializeComponent, в Visual Basic — внутри класса.

C#:

```csharp
DataContext = new[] {
    new { Name = "Basil", Height = 40 },
    new { Name = "Mint", Height = 60 }
};
```

Visual Basic:

```vb
Public Sub New()
    InitializeComponent()
    DataContext = {
        New With {.Name = "Basil", .Height = 40},
        New With {.Name = "Mint", .Height = 60}
    }
End Sub
```

Элементы управления окна ищут свои данные в его DataContext.

Затем отметьте этот шаг как выполненный.

## 5. Покажите их в списке {#list}

В MainWindow.xaml добавьте эти строки над \</StackPanel>:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Шаблон задаёт вид одного элемента. В конструкторе список пуст, потому что программа не запущена.

Затем отметьте этот шаг как выполненный.

## 6. Включите генератор исходного кода XAML {#generator}

Для следующих двух шагов нужны C# и генератор исходного кода XAML из OpenAvalon, который при сборке компилирует XAML в C#. В проекте Visual Basic или проекте для WPF от Microsoft пропустите их.

На панели «Проекты» щёлкните проект правой кнопкой мыши и выберите «Изменить файл проекта». Добавьте эту строку внутрь \<PropertyGroup> и сохраните файл:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

Генератор пока является предварительной версией.

## 7. Пишите C# в XAML {#expression}

В MainWindow.xaml добавьте эту строку над \</StackPanel>:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

То, что следует за \{=, — это выражение C#. Оно вычисляется один раз, при создании окна; для изменяющегося значения используйте привязку.

Затем отметьте этот шаг выполненным.

## 8. Привязка через x:Bind {#xbind}

Добавьте в класс окна в его коде следующие строки:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

В MainWindow.xaml добавьте эти строки над \</StackPanel>:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind читает из самого окна, а не из его DataContext, и может вызывать метод по событию. Сборка проверяет это: напишите UserName с ошибкой — и сборка остановится, указав строку. По умолчанию значение читается один раз; для изменяющегося значения добавьте Mode=OneWay.

Затем отметьте этот шаг выполненным.

## 9. Запустите программу {#run}

Нажмите F5. Вводите текст в поле, и текст ниже будет меняться. В списке видны Basil и Mint. После трёх последних шагов вы увидите также день недели и своё имя пользователя, а кнопка очистит поле.

Кнопка в IDE: **Начать отладку**

## Дополнительные сведения {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
