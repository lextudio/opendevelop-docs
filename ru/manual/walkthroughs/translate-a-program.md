<!-- Создано из OpenDevelop скриптом scripts/generate-walkthroughs.mjs. Не редактируйте: измените текст в IDE. -->

# Переведите программу

Храните тексты программы в отдельном файле и переводите их в Переводчике.

Это пошаговое руководство **Переведите программу** из IDE. Там **Справка > Пошаговые руководства** показывает те же шаги и отмечает то, что вы уже сделали. В веб-версии его нет.

## 1. Создайте программу {#create}

Выберите «Файл > Создать > Решение». В окне выберите «Консольное приложение» (Console App), введите имя и создайте решение.

## 2. Поместите тексты в файл {#texts}

Щёлкните проект правой кнопкой мыши, выберите «Добавить > Создать элемент» и создайте пустой файл ресурсов с именем Text.resx. Откройте его как текст и добавьте эти строки над \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Затем отметьте этот шаг как выполненный.

## 3. Добавьте язык {#language}

Создайте второй пустой файл ресурсов с именем Text.fr.resx. Буквы перед .resx обозначают язык; fr — это французский.

Затем отметьте этот шаг как выполненный.

## 4. Переведите текст {#translate}

Откройте Text.fr.resx и выберите его вкладку «Переводчик». Greeting указан в списке как «Не переведено». Выберите его, напишите перевод и сохраните файл:

```text
Bonjour, {0} !
```

Если пропустить часть в фигурных скобках, Переводчик сообщит о проблеме.

Затем отметьте этот шаг как выполненный.

## 5. Используйте перевод {#run}

Замените текст Program.cs (Program.vb) этими строками и нажмите F5. Программа поздоровается по-французски:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Без строки с CurrentUICulture программа использует язык системы.

## 6. Учитесь дальше {#more}

Проект перевода показывает тексты многих файлов в одном списке, следит за единством терминов и записывает, кто проверил текст.

[Открыть справочник](../../../manual/translation-projects.md)

## Дополнительные сведения {#read-more}

- [Translate .resx files](../../../manual/translator.md)
