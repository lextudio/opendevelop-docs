<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Test your code

Write tests, run them, see one fail and find out why.

This is the walkthrough **Test your code** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a test project {#create}

Choose File > New > Solution. In the window, choose xUnit Test Project with the language C# or Visual Basic and press Next. Enter the name Shop.Tests, set the xUnit version to v3 and create the solution. The older v2 cannot run in OpenDevelop.

## 2. Write two tests {#write}

Open UnitTest1.cs (UnitTest1.vb) and replace its text with these lines. AddTax is the code to test; in a real solution it is in another project.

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

## 3. Run the tests {#run}

Choose Analysis > Test > Run all tests, or use this button. OpenDevelop builds the project and runs the tests. The Unit Tests pad shows a green circle for each test that passed.

Button in the IDE: **Run all tests**

## 4. See a test fail {#fail}

In AddTax, change the + to a - and run the tests again. AddsTheTax gets a red circle, and the Output pad says that it expected 110 and got 90. Change the - back. Then mark this step as done.

## 5. Debug a test {#debug}

Set a breakpoint in the line with price \* percent. In the Unit Tests pad, right-click AddsTheTax and choose Run with debugger. The program stops there, and you can look at price and percent.

## 6. Test many values at once {#values}

Add these lines at the end of the class and run the tests. Each InlineData line is a test of its own.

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

Then mark this step as done.

## 7. Go on learning {#more}

The manual says how to use the pad with MSTest and NUnit, and how to change an older test project.

[Open the manual](../unit-testing.md)
