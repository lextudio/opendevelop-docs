<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# C#'ı hemen deneyin

Tek tek C# satırlarını proje olmadan çalıştırın ve bir dosyadan kod gönderin.

Bu, IDE’deki **C#'ı hemen deneyin** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. C# Interactive'i açın {#open}

C# Interactive "Terminal" panelinde açılır ve her satırı siz girdikçe çalıştırır.

IDE’deki düğme: **C# Interactive**

## 2. Değerlere bakın {#values}

Bu satırları girin ve her birinden sonra Enter tuşuna basın:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

İkinci satır 55 gösterir. Sonunda noktalı virgül yoksa C# Interactive satırın değerini gösterir.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 3. Bir işlev yazın {#function}

Bu satırları girin. Tamamlanmamış bir girdi sonraki satırda devam eder:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

Son satır "cba" gösterir. Tanımladıklarınız sonraki satırlar için orada kalır.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Bir dosyadan kod gönderin {#send}

Bir C# dosyası açın, birkaç satır seçin ve Alt+Enter tuşlarına basın. C# Interactive onları çalıştırır. Projenin diğer dosyalarını ve paketlerini bilmez.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Komutları tanıyın {#commands}

\#help komutları listeler, #reset her şeyi unutur, Tab bir adı tamamlar, Alt+Up önceki bir girdiyi geri getirir, Ctrl+C ise çok uzun süren kodu durdurur.

Ardından bu adımı tamamlandı olarak işaretleyin.

## Daha fazla bilgi {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
