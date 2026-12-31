# Ваша первая программа OpenAvalon {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

На этой странице создаётся и запускается небольшое окно. Шаги одинаковы в Windows, macOS и Linux.

Вам нужны OpenDevelop 6.0.0 или новее и .NET 10 SDK или более поздний; см. [Установка OpenDevelop](../manual/installation.md). Пакеты берутся с nuget.org, поэтому больше ничего настраивать не нужно. [OpenAvalon](openavalon.md) говорит, что это за платформа.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Чтобы выполнять шаги в самой IDE, используйте пошаговое руководство: [Ваша первая программа WPF](../manual/walkthroughs/first-wpf-program.md), [Покажите данные в окне WPF](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Создание проекта {#create-the-project}

1. Выберите **Файл > Создать > Решение**.
2. Введите `openavalon` в поле поиска и выберите C# **WPF Application** от OpenAvalon.
3. Введите имя проекта `HelloWpf` и выберите расположение.
4. Задайте в параметре **Framework** имеющуюся у вас версию .NET.
5. Нажмите **Создать**.

## Если использовать проект Microsoft WPF {#switch-to-librewpf}

Другой шаблон **WPF Application** создаёт проект для WPF от Microsoft, который работает только в Windows. Это меняет одна строка: щёлкните проект на панели **Проекты** правой кнопкой, выберите **Изменить файл проекта** и замените первую строку `<Project Sdk="Microsoft.NET.Sdk">` на:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Число после косой черты — это версия. Более новые перечислены на [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk). Подробнее в статье [Перенос программы](migrating.md).

## Добавление текста {#add-some-text}

Откройте `MainWindow.xaml` и замените последние строки, начиная с `Title`, на эти:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Сборка и запуск {#build-and-run}

1. Выберите **Сборка > Собрать решение**. Первая сборка скачивает пакеты, что может занять несколько минут.
2. Выберите вкладку **Дизайнер** файла `MainWindow.xaml`. Она показывает окно с вашим текстом:

   ![Представление конструктора показывает окно с его текстом](../../ui-framework/images/first-program.png)

3. Выберите **Отладка > Запустить без отладчика**. Окно открывается.

До первой сборки редактор может отмечать типы WPF и другие имена как ошибки. Сборка скачивает пакеты и создаёт недостающий код, после чего отметки исчезают.

## Что дальше {#next-steps}

- [Перенесите уже имеющуюся программу](migrating.md).
- [Редактирование кода](../manual/editor.md) и [Отладка](../manual/debugging.md) работают так же, как для любого другого проекта.

Мной проект из этого шаблона проверен в тестовой версии 6.0.0 в macOS на Apple silicon с .NET 11 средствами автоматизации IDE: он открылся в конструкторе и запустился. Проект был создан из командной строки, а не в диалоге. С OpenAvalon 12.0.0-preview.242 он только собирался в macOS. В Windows новый проект был собран и запущен с 12.0.0-preview.225. Linux не проверялся.
