<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Kodu okuyun ve iyileştirin

Kodda yolunuzu bulun, bir yöntemi her yerde yeniden adlandırın ve kodu sizin yerinize düzenleyicinin değiştirmesini sağlayın.

Bu, IDE’deki **Kodu okuyun ve iyileştirin** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler.

## 1. Bir program oluşturun {#create}

Bir C# konsol programı oluşturun ve Program.cs dosyasının metnini bu satırlarla değiştirin:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Tanıma gidin {#definition}

Ctrl tuşunu basılı tutun ve Console ile başlayan satırda Sum sözcüğüne tıklayın. İmleç yönteme gider. Ctrl+Enter da aynısını yapar.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 3. Bir şeyin nerede kullanıldığını bulun {#references}

İmleci items üzerine getirin ve F12 tuşuna basın. "Arama Sonuçları" paneli çözümdeki her kullanımı listeler. Çift tıklama sizi oraya götürür.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Bir yöntemi yeniden adlandırın {#rename}

İmleci Sum üzerine getirin, Ctrl+R tuşlarına basın ve Total girin. Çağrı da çözümün her dosyasında değişir.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Ampulü kullanın {#bulb}

İmleci foreach üzerine getirin. Bir ampul belirir; düzenleyicinin sizin yerinize neleri değiştirebileceğini görmek için ona tıklayın, örneğin döngüyü bir for döngüsüne dönüştürmek. Ctrl+Z değişikliği geri alır.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 6. Kodu toparlayın {#format}

Satır başlarındaki birkaç boşluğu silin ve Ctrl+Shift+I tuşlarına basın. Düzenleyici onları geri koyar. "Araçlar > Seçenekler > Metin Düzenleyicisi > Davranış" sayfasında bunun her kaydettiğinizde yapılmasını seçebilirsiniz.

Ardından bu adımı tamamlandı olarak işaretleyin.

## Daha fazla bilgi {#read-more}

- [Editing code](../../../manual/editor.md)
