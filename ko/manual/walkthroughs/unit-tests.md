<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# 코드 테스트하기

테스트를 작성해 실행하고, 실패하는 모습을 확인한 다음 원인을 찾습니다.

IDE의 따라 하기 **코드 테스트하기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. 테스트 프로젝트 만들기 {#create}

"파일 > 새로 만들기 > 솔루션"을 선택합니다. 창에서 "xUnit 테스트 프로젝트"(xUnit Test Project)와 언어 C# 또는 Visual Basic을 선택하고 "다음"을 누릅니다. 이름으로 Shop.Tests를 입력하고 xUnit 버전을 v3으로 설정한 다음 솔루션을 만듭니다. 이전 버전인 v2는 OpenDevelop에서 실행할 수 없습니다.

## 2. 테스트 두 개 작성하기 {#write}

UnitTest1.cs(UnitTest1.vb)를 열고 내용을 다음 줄로 바꿉니다. AddTax가 테스트할 코드이며, 실제 솔루션에서는 다른 프로젝트에 있습니다.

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

## 3. 테스트 실행하기 {#run}

"분석 > 테스트 > 모든 테스트 실행"을 선택하거나 이 단추를 사용합니다. OpenDevelop이 프로젝트를 빌드하고 테스트를 실행합니다. "단위 테스트" 패널에는 통과한 테스트마다 녹색 원이 표시됩니다.

IDE의 단추: **모든 테스트 실행**

## 4. 테스트가 실패하는 모습 보기 {#fail}

AddTax에서 +를 -로 바꾸고 테스트를 다시 실행합니다. AddsTheTax에 빨간색 원이 표시되고, "출력" 패널에는 예상한 값은 110이고 실제 값은 90이라고 나타납니다. -를 원래대로 되돌립니다. 그런 다음 이 단계를 완료로 표시하세요.

## 5. 테스트 디버그하기 {#debug}

price \* percent가 있는 줄에 중단점을 설정합니다. "단위 테스트" 패널에서 AddsTheTax를 마우스 오른쪽 단추로 클릭하고 "디버거와 함께 실행"을 선택합니다. 프로그램이 그곳에서 멈추고 price와 percent를 확인할 수 있습니다.

## 6. 여러 값을 한 번에 테스트하기 {#values}

클래스 끝에 다음 줄을 추가하고 테스트를 실행합니다. InlineData 줄 하나하나가 별도의 테스트입니다.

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

그런 다음 이 단계를 완료로 표시하세요.

## 7. 계속 배우기 {#more}

설명서에는 MSTest 및 NUnit에서 이 패널을 사용하는 방법과 오래된 테스트 프로젝트를 바꾸는 방법이 나와 있습니다.

[설명서 열기](../../../manual/unit-testing.md)
