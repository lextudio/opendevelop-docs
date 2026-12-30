<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Kaynağı olmayan kodun içine bakın

Bir kitaplığın nasıl çalıştığını okuyun ve hata ayıklayıcıyla içine girin.

Bu, IDE’deki **Kaynağı olmayan kodun içine bakın** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir program oluşturun {#create}

Bir konsol programı oluşturun ve Program.cs (Program.vb) dosyasının metnini bu satırlarla değiştirin:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Bir kitaplığın kodunu açın {#open}

Ctrl tuşunu basılı tutun ve Join sözcüğüne tıklayın. OpenDevelop, derlenmiş .NET kitaplığını yeniden C#'a dönüştürür ve yöntemi açar. Sekmede bir kilit vardır: bu kodu okuyabilirsiniz, ancak değiştiremezsiniz. Kitaplık büyük olduğu için ilk seferinde bu biraz sürer.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 3. Kitaplığın içinde gezinin {#browse}

"Projeler" paneli kitaplığı, ad alanları ve türleriyle birlikte salt okunur bir proje olarak gösterir. "Tanıma Git" ve "Referansları bul" burada da kendi kodunuzdaki gibi çalışır. Bilgisayarın ne çalıştırdığını görmek için bir yönteme sağ tıklayın ve "IL’yi göster" seçeneğini belirleyin.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Kitaplıkların içine adımlamaya izin verin {#justmycode}

"Araçlar > Seçenekler > Hata ayıklama" sayfasını açın ve "Adımlama için 'Just My Code' özelliğini kullan" seçeneğini kapatın. Bu seçenek hata ayıklayıcıyı kendi kodunuzda tutar; bu yüzden daha sonra yeniden açın.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Kitaplığın içine girin {#step}

Kesme noktası koymak için Join bulunan satırın solundaki kenar boşluğuna tıklayın ve F5 tuşuna basın. Program durunca F11 kitaplığın içine girer, Shift+F11 geri çıkar. Bir kitaplığa ilk giriş bir dakika veya daha uzun sürebilir.

## 6. Herhangi bir .NET dosyasını açın {#assembly}

Bir .dll, .exe veya NuGet paketi seçin. Çözüm gerekmez. Bağlam menüsündeki "C# projesi olarak kaydet" bütün kodunu bir klasöre yazar.

IDE’deki düğme: **Bütünleştirilmiş kod aç**

## Daha fazla bilgi {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Hata ayıklama](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
