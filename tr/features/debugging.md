---
title: 'IDE içinde ücretsiz, açık kaynaklı C# ve .NET hata ayıklayıcısı'
description: Windows, macOS ve Linux'ta .NET programlarında koşullu kesme noktaları, günlük iletileri, işleme ekleme, kaynak koda dönüştürülmüş kod ve aynı anda birkaç programla hata ayıklayın.
---

# .NET programlarında hata ayıklama

OpenDevelop, Windows, macOS ve Linux'ta .NET programlarında hata ayıklar. Hata ayıklayıcısı, Matt Parker'ın C# ile yazdığı açık kaynaklı bir proje olan [SharpDbg](https://github.com/MattParkerDev/sharpdbg)'dir. OpenDevelop, kendi değişikliklerini içeren [bir çatal](https://github.com/lextudio/sharpdbg) kullanır.

![Bir kesme noktasında durmuş bir program ve değişkenleri](../../manual/images/debugging.png)

## Neler yapabilirsiniz {#what-you-can-do}

- Bir satırda, yalnızca bir koşul altında veya belirli bir vurulma sayısından sonra durun. Bir kesme noktası durmadan bir ileti de yazabilir.
- Adımlayın, imlece kadar çalıştırın ve çalışacak sonraki satırı belirleyin.
- Değişkenlere, izlemelere, çağrı yığınına ve iş parçacıklarına bakın ve bir ifadeyi değerlendirin.
- Zaten çalışan bir .NET programına ekleyin.
- Bir kitaplığın sembolleri yoksa kaynak koda dönüştürülmüş kaynağı açın.
- `launchSettings.json` profilleriyle başlatın.

## Doğru aracı bulma {#jobs}

| İstediğiniz | Kullanın |
|---|---|
| Kodu okurken değerleri görmek | Program duraklatılmışken değerler, onları kullanan satırların ardında görünür; değişen bir değer başka renktedir |
| Yalnızca önemli olduğunda durmak | Koşullu, vurulma sayılı veya başka bir kesme noktasını bekleyen bir kesme noktası |
| Kaynağı olmayan bir kitaplığın içine bakmak | Kesme noktalarıyla [kaynak koda dönüştürülmüş kod](decompiler.md) |
| Zaten çalışan bir programı izlemek | **Hata Ayıkla > İşleme Ekle** |
| Bir istemci ve sunucusunda hata ayıklamak | [Birkaç başlangıç projesi](../manual/several-projects.md) |
| Bir programın neden çöktüğünü bulmak | **Hata Ayıkla > Bellek Dökümünde Hata Ayıkla** |
| Tek bir dosyada hata ayıklamak | [Projesiz C# dosyaları](csharp-scripts.md) |
| Telefonda hata ayıklamak | [Android ve iOS uygulamaları](mobile.md) |

İlk ikisi, bellek dökümü ve kaynak koda dönüştürülmüş kod 6.0.0 veya sonrasını gerektirir.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## 6.0.0'daki yenilikler {#new-in-6-0-0}

Bunların çoğunu 6.0.0'ın test sürümlerinde macOS'ta denedim. Neyin çalışıp neyin çalışmadığını [Hata ayıklama](../manual/debugging.md#more-debugger-windows) sayfası belirtir. Linux'ta yalnızca temel hata ayıklama denetlendi.

- [Birkaç başlangıç projesi](../manual/several-projects.md) gibi birkaç programda aynı anda hata ayıklayın.
- Chromium tabanlı bir tarayıcıda bir Blazor WebAssembly sayfasının kodunda durun.
- Aspire eklentisiyle bir [Aspire](../manual/aspire.md) uygulamasının hizmetlerinde hata ayıklayın.

- Daha fazla hata ayıklayıcı penceresi: Otomatikler, Görevler, Paralel Yığınlar, Paralel İzleme, Bellek, Yazmaçlar, Ayrıştırılmış Kod, Hızlı İzleme ve Yığın İzlemesi Gezgini.
- Çalışan bir WPF programının Canlı Görsel Ağacı.
- Hata ayıklarken bir değeri değişken pencerelerinde ve araç ipucunda değiştirin.
- İşlev, geçici ve bağımlı kesme noktaları, kesme noktası grupları, anlık görüntü noktaları, Belirli Öğeye Adımla, Tıklayarak Çalıştır ve İmlece Zorla Çalıştır.
- İşleme Yeniden Ekle ile son programa yeniden ekleyin.
- Satırın altında bir özel durum kartı, PerfTips, sabitlenmiş veri ipuçları ve JSON ile resim görselleştiricileri.
- Kaynak koda dönüştürücüden önce bir kitaplığın özgün sembolleri ve kaynağı.
- **Hata Ayıkla > Bellek Dökümünde Hata Ayıkla** ile bir bellek dökümü açın.
- [Kaynağı olmayan kodda hata ayıklayın](../manual/debugging.md#decompiled-code): kaynak koda dönüştürülmüş bir kitaplıkta kesme noktaları koyun ve adımlayın.

Komutlar ve kısayollar el kitabındaki [Hata ayıklama](../manual/debugging.md) sayfasındadır.

## Desteklenmeyenler {#not-supported}

.NET Framework programları.
