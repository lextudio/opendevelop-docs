<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Tek dosyada C#

Projesi olmayan bir program yazın, çalıştırın ve hatalarını ayıklayın.

Bu, IDE’deki **Tek dosyada C#** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Dosyayı oluşturun {#create}

"C# File-Based App" seçeneğini belirleyin ve dosyayı boş bir klasöre hello.cs adıyla kaydedin.

IDE’deki düğme: **Yeni Dosya**

## 2. Programı yazın {#write}

Dosyanın metnini şu satırlarla değiştirip kaydedin:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Çalıştırın {#run}

Düzenleyicide sağ tıklayıp "Dosya Tabanlı Uygulamayı Çalıştır" seçeneğini belirleyin veya bu düğmeyi kullanın. Çıktı "Terminal" panelindedir.

IDE’deki düğme: **Dosya Tabanlı Uygulamayı Çalıştır**

## 4. Kesme noktasında durun {#breakpoint}

Kesme noktası koymak için Console.WriteLine bulunan satırın solundaki kenar boşluğuna tıklayın, ardından bu düğmeyle hata ayıklayıcıyı başlatın. Program durunca "Yerel Değişkenler" panelinde (Görünüm > Hata Ayıklama > Yerel Değişkenler) i ve name değerlerine bakın. F10 sonraki satıra geçer, F5 devam eder.

IDE’deki düğme: **Dosya Tabanlı Uygulamada Hata Ayıkla**

## 5. Bir bağımsız değişken verin {#arguments}

"Hata Ayıkla > Dosya Tabanlı Uygulama Başlatma Ayarları" komutunu seçin. Açılan dosyada bağımsız değişkenleri ayarlayın, dosyayı kaydedin ve programı yeniden çalıştırın:

```json
"commandLineArgs": "Ada"
```

## 6. Bir NuGet paketi kullanın {#package}

Şu iki satırı hello.cs dosyasının başına ekleyin:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Sonuna bu satırı ekleyin ve programı yeniden çalıştırın:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Projeye dönüştürün {#convert}

Program tek dosyaya sığmaz olunca bu düğme dosyanın yanındaki bir klasöre proje yazar. Dosyanız olduğu gibi kalır.

IDE’deki düğme: **Dosya Tabanlı Uygulamayı Projeye Dönüştür**

## Daha fazla bilgi {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projeler ve çözümler](../projects.md#file-based-apps)
