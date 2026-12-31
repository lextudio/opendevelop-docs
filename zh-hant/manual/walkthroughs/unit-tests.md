<!-- 由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。 -->

# 測試您的程式碼

撰寫並執行測試，看一個測試如何失敗，再找出原因。

這是 IDE 中的學習導覽**測試您的程式碼**。在 IDE 中選擇**說明 > 學習導覽**，可以看到同樣的步驟，並標出已經完成的部分。網頁版中沒有這個導覽。

## 1. 建立測試專案 {#create}

選擇「檔案 > 新增 > 方案」。在視窗中選擇「xUnit 測試專案」（xUnit Test Project），語言設為 C# 或 Visual Basic，按「下一步」。輸入名稱 Shop.Tests，把 xUnit 版本設為 v3，然後建立方案。較舊的 v2 無法在 OpenDevelop 中執行。

## 2. 撰寫兩個測試 {#write}

開啟 UnitTest1.cs (UnitTest1.vb)，用下面這些行取代其內容。AddTax 是要測試的程式碼；在真實的方案中，它在另一個專案裡。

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

## 3. 執行測試 {#run}

選擇「分析 > 測試 > 執行所有測試」，或使用這個按鈕。OpenDevelop 會建置專案並執行測試。「單元測試」面板用綠色圓圈表示通過的測試。

IDE 中的按鈕：**執行所有測試**

## 4. 看測試失敗 {#fail}

在 AddTax 中把 + 改成 -，再執行一次測試。AddsTheTax 會顯示紅色圓圈，「輸出」面板說明預期的是 110，得到的是 90。把 - 改回來，然後將此步驟標示為已完成。

## 5. 偵錯測試 {#debug}

在 price \* percent 那一行設定中斷點。在「單元測試」面板中對 AddsTheTax 按右鍵，選擇「帶偵錯器執行」。程式會停在那裡，您可以查看 price 和 percent。

## 6. 一次測試多組數值 {#values}

在類別的結尾加上這些行，再執行測試。每個 InlineData 行都是一個單獨的測試。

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

然後將此步驟標示為已完成。

## 7. 繼續學習 {#more}

手冊說明了如何搭配 MSTest 和 NUnit 使用這個面板，以及如何修改較舊的測試專案。

[開啟手冊](../unit-testing.md)
