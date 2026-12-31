---
title: 'Windows, macOS ve Linux için ücretsiz .NET kaynak koda dönüştürücüsü ve hata ayıklayıcısı'
description: Bir DLL'yi veya NuGet paketini salt okunur bir C# projesi olarak açın, türleri arasında yolunuzu bulun ve kaynak koda dönüştürülmüş kodda kesme noktalarıyla hata ayıklayın. Ücretsiz ve açık kaynaklı.
---

# Bir .NET kitaplığını kaynak koda dönüştürme ve hatalarını ayıklama

OpenDevelop'ta derlenmiş bir kitaplık açın; kendi projenizin yanında salt okunur bir C# projesi olur. Onu aynı düzenleyiciyle okur, aynı komutlarla arar ve aynı hata ayıklayıcıyla içinde durursunuz. Kaynak koda dönüştürücü, [ILSpy](https://github.com/icsharpcode/ILSpy) motorudur.

![Program, Newtonsoft.Json'ın kaynak koda dönüştürülmüş kodundaki bir kesme noktasında durmuş; türleri solda, değişkenler altta](../../features/images/decompiled-debugging.jpg)

Bu sayfa 6.0.0 ve sonrası içindir.

## Bir DLL'yi proje olarak açma {#open}

**Dosya > Aç > Bütünleştirilmiş Kod...** komutunu seçin ve bir `.dll`, `.exe` veya NuGet paketi belirleyin. Çözüm gerekmez; dışa aktarılacak veya kurulacak bir şey de yoktur. Bütünleştirilmiş kod **Projeler** panelinde görünür.

Orada ad alanlarını, türlerini ve üyelerini, her türün temel ve türetilmiş türleriyle birlikte görürsünüz. Kodunu açmak için birine çift tıklayın.

Adımlar [Kaynağı olmadan bir bütünleştirilmiş kodu okuma](../manual/assemblies.md) sayfasındadır.

## Kaynağı olmayan kodda hata ayıklama {#debug}

Programınız durduğunda **Çağrı Yığını** penceresinde bir kitaplığa ait bir çerçeveyi açın. OpenDevelop kitaplığı kaynak koda dönüştürür ve çalışmakta olan deyimi gösterir. Oradan itibaren kendi kodunuzdaki gibi çalışır:

- Kaynak koda dönüştürülmüş dosyada kesme noktaları koyun. Programı bir sonraki başlatışınızda yeniden vurulurlar.
- Deyimler arasında adımlayın.
- Yerel değişkenlere bakın.

Hata ayıklayıcı kitaplığın özgün sembollerini ve kaynağını bulursa onun yerine bunları gösterir. [Kaynağı olmayan kodda hata ayıklama](../manual/debugging.md#decompiled-code) bölümü bunun nasıl yapılacağını ve kod açılmadığında ne yapılacağını anlatır.

## IDE'nin geri kalanını kullanma {#in-the-ide}

- Bir kitaplık türünde **Tanıma Git** onun kodunu açar.
- **Başvuruları Bul**, kodunuzdan açık bir bütünleştirilmiş koda ve geri gider.
- **Çözümle**, bir türün veya üyenin nerede kullanıldığını gösterir.
- **IL'yi Göster**, talimatlar arasında C# deyimleriyle birlikte IL'yi de açar.
- **C# Projesi Olarak Kaydet...** kodu bir klasöre yazar.

Kaynak koda dönüştürücünün araması, meta veri tabloları, kaynakları ve iki bütünleştirilmiş kodun karşılaştırılması da vardır. ILSpy'ı biliyorsanız [OpenDevelop'u ILSpy yerine kullanma](../manual/ilspy.md) sayfasına bakın.

## Bilinmesi gerekenler {#good-to-know}

- Kod, derlenmiş dosyadan oluşturulur. Özgün kaynaktan farklı görünebilir ve kaydedilen bir proje değişiklik yapılmadan derlenmeyebilir.
- Büyük bir kitaplıkta ilk kez hata ayıklamak zaman alır. .NET'in çekirdek kitaplığı benim bilgisayarımda 20 ile 25 saniye sürdü.
- .NET Framework programları okunabilir, ancak hataları ayıklanamaz.

Bunu macOS ve Linux'ta çoğunlukla IDE'nin otomasyonu aracılığıyla denedim; Windows'ta hata ayıklamayı geliştiriciler denedi. Nelerin denenmediğini el kitabı sayfaları belirtir.

Sırada: [OpenDevelop'u yükleyin](../manual/installation.md).
