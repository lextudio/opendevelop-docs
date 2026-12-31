<!-- Создано из OpenDevelop скриптом scripts/generate-walkthroughs.mjs. Не редактируйте: измените текст в IDE. -->

# Протестируйте свой код

Напишите тесты, запустите их, посмотрите, как один из них не пройдёт, и выясните почему.

Это пошаговое руководство **Протестируйте свой код** из IDE. Там **Справка > Пошаговые руководства** показывает те же шаги и отмечает то, что вы уже сделали. В веб-версии его нет.

## 1. Создайте тестовый проект {#create}

Выберите «Файл > Создать > Решение». В окне выберите «Тестовый проект xUnit» (xUnit Test Project) с языком C# или Visual Basic и нажмите «Далее». Введите имя Shop.Tests, задайте версию xUnit v3 и создайте решение. Более старая v2 в OpenDevelop не работает.

## 2. Напишите два теста {#write}

Откройте UnitTest1.cs (UnitTest1.vb) и замените его текст этими строками. AddTax — это код, который нужно проверить; в настоящем решении он находится в другом проекте.

C#:

```csharp
public class PriceTests
{
    static int AddTax(int price, int percent) => price + price * percent / 100;

    [Fact]
    public void AddsTheTax() => Assert.Equal(110, AddTax(100, 10));

    [Fact]
    public void WithoutTaxThePriceStays() => Assert.Equal(100, AddTax(100, 0));
}
```

Visual Basic:

```vb
Imports Xunit

Public Class PriceTests
    Shared Function AddTax(price As Integer, percent As Integer) As Integer
        Return price + price * percent \ 100
    End Function

    <Fact>
    Public Sub AddsTheTax()
        Assert.Equal(110, AddTax(100, 10))
    End Sub

    <Fact>
    Public Sub WithoutTaxThePriceStays()
        Assert.Equal(100, AddTax(100, 0))
    End Sub
End Class
```

## 3. Запустите тесты {#run}

Выберите «Анализ > Тест > Запустить все тесты» или нажмите эту кнопку. OpenDevelop соберёт проект и запустит тесты. На панели «Тесты» зелёным кружком отмечен каждый пройденный тест.

Кнопка в IDE: **Запустить все тесты**

## 4. Посмотрите, как тест не проходит {#fail}

В AddTax замените + на - и снова запустите тесты. AddsTheTax получит красный кружок, а на панели «Вывод» будет сказано, что ожидалось 110, а получено 90. Верните + на место. Затем отметьте этот шаг как выполненный.

## 5. Отладьте тест {#debug}

Поставьте точку останова на строке с price \* percent. На панели «Тесты» щёлкните AddsTheTax правой кнопкой мыши и выберите «Запуск с отладкой». Программа остановится там, и вы сможете посмотреть price и percent.

## 6. Проверьте сразу много значений {#values}

Добавьте эти строки в конец класса и запустите тесты. Каждая строка InlineData — это отдельный тест.

C#:

```csharp
    [Theory]
    [InlineData(50, 55)]
    [InlineData(200, 220)]
    public void WorksForManyPrices(int price, int expected) => Assert.Equal(expected, AddTax(price, 10));
```

Visual Basic:

```vb
    <Theory>
    <InlineData(50, 55)>
    <InlineData(200, 220)>
    Public Sub WorksForManyPrices(price As Integer, expected As Integer)
        Assert.Equal(expected, AddTax(price, 10))
    End Sub
```

Затем отметьте этот шаг как выполненный.

## 7. Учитесь дальше {#more}

В справочном руководстве рассказано, как работать с этой панелью при использовании MSTest и NUnit и как изменить более старый тестовый проект.

[Открыть справочник](../../../manual/unit-testing.md)
