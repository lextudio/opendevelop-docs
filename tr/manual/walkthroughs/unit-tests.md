<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Kodunuzu test edin

Testler yazın, çalıştırın, birinin başarısız olduğunu görün ve nedenini bulun.

Bu, IDE’deki **Kodunuzu test edin** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir test projesi oluşturun {#create}

"Dosya > Yeni > Çözüm" komutunu seçin. Pencerede C# veya Visual Basic diliyle "xUnit Test Projesi" (xUnit Test Project) seçeneğini belirleyin ve "İleri" düğmesine basın. Ad olarak Shop.Tests girin, xUnit sürümünü v3 olarak ayarlayın ve çözümü oluşturun. Daha eski olan v2, OpenDevelop'ta çalışmaz.

## 2. İki test yazın {#write}

UnitTest1.cs (UnitTest1.vb) dosyasını açın ve metnini bu satırlarla değiştirin. AddTax test edilecek koddur; gerçek bir çözümde başka bir projede bulunur.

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

## 3. Testleri çalıştırın {#run}

"Analiz > Test > Tüm Testleri Çalıştır" komutunu seçin veya bu düğmeyi kullanın. OpenDevelop projeyi derler ve testleri çalıştırır. "Birim Testleri" paneli, geçen her test için yeşil bir daire gösterir.

IDE’deki düğme: **Tüm testleri çalıştır**

## 4. Bir testin başarısız olduğunu görün {#fail}

AddTax içinde + işaretini - yapın ve testleri yeniden çalıştırın. AddsTheTax kırmızı bir daire alır ve "Çıktı" paneli 110 beklendiğini, ancak 90 geldiğini bildirir. - işaretini yeniden + yapın. Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Bir testte hata ayıklayın {#debug}

price \* percent bulunan satıra bir kesme noktası koyun. "Birim Testleri" panelinde AddsTheTax testine sağ tıklayın ve "Hata Ayıklayıcı ile Çalıştır" seçeneğini belirleyin. Program orada durur; price ve percent değerlerine bakabilirsiniz.

## 6. Birçok değeri tek seferde test edin {#values}

Bu satırları sınıfın sonuna ekleyin ve testleri çalıştırın. Her InlineData satırı ayrı bir testtir.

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

Ardından bu adımı tamamlandı olarak işaretleyin.

## 7. Öğrenmeye devam edin {#more}

El kitabı, panelin MSTest ve NUnit ile nasıl kullanılacağını ve daha eski bir test projesinin nasıl değiştirileceğini anlatır.

[El kitabını aç](../../../manual/unit-testing.md)
