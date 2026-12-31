<!-- scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。 -->

# コードをテストする

テストを書いて実行し、失敗する様子を見て、その原因を調べます。

これは IDE のチュートリアル**コードをテストする**です。IDE で**ヘルプ > チュートリアル**を選択すると、同じ手順が表示され、終えたものに印が付きます。Web 版にはこのチュートリアルはありません。

## 1. テスト プロジェクトを作成する {#create}

「ファイル > 新規作成 > ソリューション」を選びます。ウィンドウで「xUnit テスト プロジェクト」(xUnit Test Project)と言語 C# または Visual Basic を選び、「次へ」を押します。名前に Shop.Tests と入力し、xUnit のバージョンを v3 に設定してソリューションを作成します。古い v2 は OpenDevelop では実行できません。

## 2. テストを 2 つ書く {#write}

UnitTest1.cs (UnitTest1.vb) を開き、内容を次の行に置き換えます。AddTax がテスト対象のコードです。実際のソリューションでは別のプロジェクトにあります。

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

## 3. テストを実行する {#run}

「分析 > テスト > すべてのテストを実行」を選ぶか、このボタンを使います。OpenDevelop がプロジェクトをビルドしてテストを実行します。「単体テスト」パッドでは、成功したテストに緑の丸が付きます。

IDE のボタン: **すべてのテストを実行**

## 4. テストが失敗する様子を見る {#fail}

AddTax の + を - に変えて、もう一度テストを実行します。AddsTheTax に赤い丸が付き、「出力」パッドに、期待値が 110 で実際の値が 90 だったことが表示されます。- を元に戻します。その後、このステップを完了にしてください。

## 5. テストをデバッグする {#debug}

price \* percent のある行にブレークポイントを設定します。「単体テスト」パッドで AddsTheTax を右クリックし、「デバッガーで実行」を選びます。プログラムがそこで停止し、price と percent を確認できます。

## 6. 多くの値をまとめてテストする {#values}

クラスの末尾に次の行を追加し、テストを実行します。InlineData の各行がそれぞれ 1 つのテストになります。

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

その後、このステップを完了にしてください。

## 7. さらに学ぶ {#more}

マニュアルでは、MSTest と NUnit でこのパッドを使う方法と、古いテスト プロジェクトを変更する方法を説明しています。

[マニュアルを開く](../../../manual/unit-testing.md)
