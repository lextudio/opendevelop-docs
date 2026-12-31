<!-- 由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。 -->

# 测试你的代码

编写并运行测试，看一个测试如何失败，再找出原因。

这是 IDE 中的学习导览**测试你的代码**。在 IDE 中选择**帮助 > 学习导览**，可以看到同样的步骤，并标出已经完成的部分。网页版中没有这个导览。

## 1. 创建测试项目 {#create}

选择“文件 > 新建 > 解决方案”。在窗口中选择“xUnit 测试项目”（xUnit Test Project），语言设为 C# 或 Visual Basic，按“下一步”。输入名称 Shop.Tests，把 xUnit 版本设为 v3，然后创建解决方案。较旧的 v2 不能在 OpenDevelop 中运行。

## 2. 编写两个测试 {#write}

打开 UnitTest1.cs (UnitTest1.vb)，用下面这些行替换其内容。AddTax 是要测试的代码；在真实的解决方案中，它在另一个项目里。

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

## 3. 运行测试 {#run}

选择“分析 > 测试 > 运行所有测试”，或使用此按钮。OpenDevelop 会生成项目并运行测试。“单元测试”面板用绿色圆圈表示通过的测试。

IDE 中的按钮：**运行所有测试**

## 4. 看测试失败 {#fail}

在 AddTax 中把 + 改成 -，再运行一次测试。AddsTheTax 会显示红色圆圈，“输出”面板说明期望的是 110，得到的是 90。把 - 改回来，然后把这一步标记为已完成。

## 5. 调试测试 {#debug}

在 price \* percent 那一行设置断点。在“单元测试”面板中右键单击 AddsTheTax，选择“带调试器运行”。程序会停在那里，你可以查看 price 和 percent。

## 6. 一次测试多组数值 {#values}

在类的末尾加上这些行，再运行测试。每个 InlineData 行都是一个单独的测试。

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

然后把这一步标记为已完成。

## 7. 继续学习 {#more}

手册说明了如何配合 MSTest 和 NUnit 使用这个面板，以及如何修改较旧的测试项目。

[打开手册](../unit-testing.md)
