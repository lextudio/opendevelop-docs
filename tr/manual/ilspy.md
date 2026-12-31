# OpenDevelop'u ILSpy yerine kullanma

[ILSpy](https://github.com/icsharpcode/ILSpy) açık kaynaklı .NET kaynak koda dönüştürücüsüdür. OpenDevelop, motorunu ve işlevlerinin çoğunu IDE'nin içinde barındırır; bu yüzden derlenmiş bir kitaplığı başka bir program olmadan inceleyebilirsiniz.

[Kaynağı olmadan bir bütünleştirilmiş kodu okuma](assemblies.md) ile başlayın: bir bütünleştirilmiş kodun nasıl açılacağını, kodunun nasıl okunacağını ve kaydedileceğini anlatır. Bu sayfa ILSpy'dan bildiğiniz işlevlerle ilgilidir.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Kaynağı olmayan kodun içine bakın](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## 6.0'da taşınanlar {#moved}

6.0'dan önce OpenDevelop'un kaynak koda dönüştürücüsünün kendi **Bütünleştirilmiş Kodlar** paneli vardı. Şimdi:

| ILSpy'da ve 6.0'dan önce | 6.0.0'dan itibaren |
|---|---|
| Bütünleştirilmiş kod ağacı | **Projeler** paneli. Her bütünleştirilmiş kod salt okunur bir projedir |
| Ağaçtaki ad alanları, türler ve üyeler | **Projeler** panelinde [bütünleştirilmiş kodun altında](assemblies.md#find-a-type) |
| Ağaçtaki temel türler ve türetilmiş türler | Her türün altında. Ayrıca düzenleyici menüsünde **Temel Sembolleri Bul** ve **Türetilmiş Sembolleri Bul** |
| **Metadata**, **Başvurular** ve **Kaynaklar** | **Projeler** panelinde bütünleştirilmiş kodun altında |
| Bütünleştirilmiş kodun menüsü | **Projeler** panelinde bütünleştirilmiş kodun menüsü |
| **Ara** ve **Çözümle** panelleri | Aynı paneller |

Kaynak koda dönüştürücü araç çubuğunda arama, bütünleştirilmiş kod listeleri, dil, C# sürümü ve **Seçenekler...** bulunur. **Pencere > Pencere Düzenini Uygula > Kaynak koda dönüştürücü düzeni**, **Ara** panelini kodun üstüne, **Çözümle** panelini altına koyar.

## Arama {#search}

Kaynak koda dönüştürücü araç çubuğunun arama düğmesini seçin ve bir ad yazın. Bir ön ek aramayı daraltır:

| Ön ek | Bulur |
|---|---|
| `t:` | türler, örneğin `t:JsonConvert` |
| `m:` | üyeler |
| `n:` | ad alanları |
| `a:` | bütünleştirilmiş kodlar |
| `c:` | sabitler |
| `/.../` | normal ifadeyle eşleşen adlar |
| `inassembly:` ve `innamespace:` | yalnızca o bütünleştirilmiş kodda veya ad alanında |

Son satır için yazmanız gerekmez: kodda sağ tıklayın ve **Aramayı Bu Bütünleştirilmiş Kodla Sınırla** veya **Aramayı Bu Ad Alanıyla Sınırla** seçeneğini seçin. Bir sonuca çift tıklamak projenin dosyasını doğru yerde açar.

Arama, açık olan bütünleştirilmiş kodları kapsar. Bir bütünleştirilmiş kodun kullandığı kitaplıkları dahil etmek için ona sağ tıklayın ve **Bağımlılıkları Yükle**'yi seçin.

## IL okuma {#read-il}

Kodda bir türe veya yönteme sağ tıklayın ve **IL'yi Göster**'i seçin. Bir yöntem için **IL'yi C# ile Göster** talimatların arasına C# deyimlerini de koyar.

Kaynak koda dönüştürücü araç çubuğunun dil listesinde **C#**, **IL** ve **IL with C#** da vardır. Kaynak koda dönüştürücünün kendi gösterdiği şeyler için geçerlidir; bir projenin dosyaları C# kalır.

## Bir şeyin nerede kullanıldığını bulma {#find-where-something-is-used}

Kodda bir türe veya üyeye sağ tıklayın ve **Çözümle**'yi seçin. **Çözümle** paneli **Used By**, **Uses**, **Implements** ve **Implemented By** gibi grupları gösterir; hangilerini göstereceği seçtiğinize bağlıdır. Aramasını çalıştırmak için bir grubu açın. Grup o zaman sonuç sayısını ve süreyi gösterir, örneğin **Used By (3 in 57ms)**. Hiçbir şey bulmayan grup boş kalır ve sayı göstermez.

Bir sonuca çift tıklamak kodu açar. Bir sembolü panelden temizlemek için sağ tıklayın ve **Kaldır**'ı seçin.

## Meta veriler ve kaynaklar {#metadata}

Bütünleştirilmiş kodu **Projeler** panelinde açın. **Metadata** dosyanın üst bilgilerini ve tablolarını içerir ve her biri ızgara olarak açılır. **Başvurular** her kitaplığın hangi dosyadan yüklendiğini söyler. **Kaynaklar** gömülü dosyaları içerir.

Derlenmiş bir XAML kaynağı (`.baml`), macOS ve Linux'ta da XAML olarak açılır. Orada .NET SDK, Microsoft'un WPF başvuru bütünleştirilmiş kodlarını sağlar ve ilk seferde bunları NuGet'ten indirebilir. .NET SDK gerekir, ancak ağ gerekmez: başvuru bütünleştirilmiş kodları olmadan XAML yine açılır, yalnızca özgününden daha fazla sözcükle.

Bir öğenin gösterdiğini kaydetmek için ona sağ tıklayın ve **Save Code...**'u seçin. Seçilen birkaç başvuru için **Decompile to new tab** onları tek bir belgede gösterir.

Bir `.baml` kaynağının menüsündeki **Save Code...**, XAML'yi değil derlenmiş dosyayı kaydeder. `.xaml` dosyaları elde etmek için bütünleştirilmiş kodu proje olarak kaydedin.

## Bütünleştirilmiş kod menüsünde daha fazlası {#assembly-menu}

| Menü öğesi | Ne yapar |
|---|---|
| **Compare With...** | Bütünleştirilmiş kodu başka bir dosyayla karşılaştırır. Açık iki bütünleştirilmiş kod için ikisini de seçin ve **Karşılaştır**'ı seçin |
| **Diyagram Oluştur...** | Türlerin bir diyagramını web sayfası olarak yazar |
| **Taşınabilir PDB Oluştur** | Sembolü olmayan bir bütünleştirilmiş kod için sembol yazar |
| **PDB Seç...** | Seçtiğiniz PDB'yi kullanır ve yerel değişkenler onun adlarını alır |
| **Hedef Çerçeveyi Ayarla...** ve **Hedef Çerçeveyi Sıfırla** | Bütünleştirilmiş kodun başvurularının hangi çerçeve için aranacağını belirtir |
| **Tüm Paket Girdilerini Ayıkla** | Tek dosyalık bir programın içindeki dosyaları bir klasöre yazar. **Extract package entry** birini yazar |
| **İçeren Klasörü Explorer'da Aç** ve **Terminalde Aç** | Dosyanın klasörüne gider |
| **Yeniden Yükle** | Dosyayı yeniden okur, örneğin derlemeden sonra |

## Bütünleştirilmiş kod listeleri ve seçenekler {#toolbar}

Bütünleştirilmiş kod listesi, açık bütünleştirilmiş kodların adlandırılmış bir kümesidir. Kaynak koda dönüştürücü araç çubuğunda birini seçin; OpenDevelop listede olmayanları kapatır. **Bütünleştirilmiş kod listelerini yönet** liste ekler ve kaldırır.

**Seçenekler...**, **Araçlar > Seçenekler** penceresini **Kaynak koda dönüştürücü** sayfasında açar.

## Kaynak koda dönüştürücünün seçenekleri {#options}

**Araçlar > Seçenekler > Kaynak koda dönüştürücü** altında C# sürümü ve kaynak koda dönüştürücünün her anahtarı bulunur; özelliği getiren C# sürümüne göre gruplar halinde, ardından başka gruplar. Bir anahtarı bulmak için **Filtre** kutusuna yazın. **Varsayılanlara sıfırla** kaynak koda dönüştürücünün varsayılanlarını sayfaya koyar, **Tamam** onları saklar. **Tamam**'dan sonra açık olan bütünleştirilmiş kodlar yeniden kaynak koda dönüştürülür.

**Araçlar > Seçenekler > Kaynak koda dönüştürücü > Display** altında şunlar vardır:

- **Girinti**: sekmeler veya boşluklar, sekme boyutu ve girinti boyutu;
- **Kaynağa dönüştürme görünümü seçenekleri**: hata ayıklama sembollerinden bilgi, her talimattan önceki ham uzaklıklar ve baytlar ve çözülmüş özel öznitelik blobları;
- **Ağaç görünümü seçenekleri**: meta veri belirteçleri, boş meta veri tabloları ve iç içe ad alanları;
- **Diğer seçenekler**: arama sonuçlarını uygunluğa göre sıralama.

ILSpy'ın satır numaraları, sözcük kaydırma ve benzeri ayarları orada yoktur. Kaynak koda dönüştürülmüş kod, kendi seçenekleri olan IDE düzenleyicisinde açılır.

## Arabirim dilini seçme {#language}

OpenDevelop dilini sisteminizden alır; **Araçlar > Seçenekler** altında da seçebilirsiniz. Kaynak koda dönüştürücünün işlevleri onu izler. Çeviriler makine yapımıdır ve hiçbir ana dil konuşuru incelememiştir.

## Denenmeyenler {#not-tried}

İşlevleri macOS ve Linux'ta, çoğunlukla IDE'nin otomasyonu aracılığıyla denedim. Denenmeyenler: bütünleştirilmiş kod listelerinin düğmeleri ve Windows'ta meta veri tabloları.

## Ayrıca bakın {#see-also}

- [Kaynağı olmadan bir bütünleştirilmiş kodu okuma](assemblies.md)
- [Kaynağı olmayan kodda hata ayıklama](debugging.md#decompiled-code)
