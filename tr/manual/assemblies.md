# Kaynağı olmadan bir bütünleştirilmiş kodu okuma {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop, derlenmiş bir .NET programını veya kitaplığını C# kodu olarak gösterir. Kullandığınız bir kitaplığın nasıl çalıştığını görmek veya derlediğiniz bir programın içine bakmak için kullanın. Kaynak koda dönüştürücü, [ILSpy](https://github.com/icsharpcode/ILSpy) motorudur.

Bir bütünleştirilmiş kod **Projeler** panelinde salt okunur bir proje olarak açılır. Önceki sürümlerin **Bütünleştirilmiş Kodlar** paneli artık yoktur. **Çözümle**, meta veri tabloları ve karşılaştırma gibi kaynak koda dönüştürücünün diğer işlevleri için [OpenDevelop'u ILSpy yerine kullanma](ilspy.md) sayfasına bakın.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Kaynağı olmayan kodun içine bakın](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Bir bütünleştirilmiş kodu açma {#open-an-assembly}

1. **Dosya > Aç > Bütünleştirilmiş Kod...** komutunu seçin.
2. Bir veya birkaç `.dll` veya `.exe` dosyası, bir NuGet paketi (`.nupkg`) veya tek dosya olarak yayımlanmış bir program seçin.

Bunun için çözüm gerekmez. Biri açıksa bütünleştirilmiş kod projelerinin yanında görünür.

Bir paket, aynı kitaplığı .NET'in birkaç sürümü için barındırabilir. OpenDevelop o zaman hangi **Assemblies to open** olacağını sorar; en yeni .NET için olan zaten seçilidir. İkisini açarsanız ikisi de **Projeler** panelinde aynı ada sahip olur; her dosyanın ilk satırları hangisinden geldiğini belirtir.

### Diğer yollar {#other-ways-in}

- **Dosya > Aç > Çalışan İşlemden Aç...**, hesabınız altında çalışan .NET programlarını listeler. Bütünleştirilmiş kodlarını görmek için birini seçin, ardından istediklerinizi ekleyin veya **Giriş Bütünleştirilmiş Kodunu Ekle** komutunu seçin.
- **Dosya > Aç > GAC'den Bütünleştirilmiş Kod Aç...** yalnızca Windows'ta vardır.
- Kaynağı olmayan bir kitaplığın türü veya üyesinde **Tanıma Git** onun kodunu açar.
- Hata ayıklarken kaynağı olmayan bir çerçeveyi açın. [Kaynağı olmayan kodda hata ayıklama](debugging.md#decompiled-code) bölümüne bakın.

Kendi açtığınız bütünleştirilmiş kodlar sonraki başlatmada yeniden açılır. OpenDevelop'un bir tanım için açtıkları açılmaz. Birini kapatmak için **Projeler** panelinde sağ tıklayın ve **Kapat** komutunu seçin.

## Bir tür veya üye bulma {#find-a-type}

Ad alanlarını görmek için **Projeler** panelinde bütünleştirilmiş kodu genişletin. Türlerini görmek için bir ad alanını, üyelerini görmek için bir türü genişletin. Bir türün ayrıca **Base Types** ve başka türler ondan türeyebiliyorsa **Derived Types** öğeleri vardır.

- Hangi dosyanın kodunu içerdiğini görmek için bir türe veya üyeye bir kez tıklayın. **Kaynak** klasörü açılır ve bir çerçeve dosyayı işaretler. Tıkladığınız seçili kalır ve hiçbir dosya açılmaz.
- Kodunu doğru satırda açmak için bir türe veya üyeye çift tıklayın.
- Panelde dosyaya gitmek için ona sağ tıklayın ve **Kaynak kodda göster** komutunu seçin. Aynı menüde **Çözümle**, **Decompile to new tab** ve **Save Code...** bulunur.

**Kaynak** klasöründe bütünleştirilmiş kodun her tür için bir tane olmak üzere bütün C# dosyaları bulunur ve başlangıçta kapalıdır. Düzenleyicide açık olan dosya orada da işaretlenir.

<a id="the-toolbar"></a>

## Kodu okuma {#read-the-code}

Bir tür veya **Kaynak** içindeki bir dosya açın. Sekmesinde bir kilit ve adın ardından **[decompiled]** bulunur. Kodu okuyup kopyalayabilirsiniz, ancak değiştiremezsiniz.

İlk satırlar kodun nereden geldiğini söyler: bütünleştirilmiş kod ve sürümü, dosya veya paket ile kaynak koda dönüştürücü motorunun ve OpenDevelop'un sürümleri. Bütünleştirilmiş kodun bir PDB'si varsa yerel değişkenler kaynaktaki adlarını korur.

- **Tanıma Git** ve **Başvuruları Bul** kendi kodunuzdaki gibi çalışır. **Başvuruları Bul** kodunuz ile açık bir bütünleştirilmiş kod arasında iki yönde de gider.
- **Temel Sembolleri Bul** ve **Türetilmiş Sembolleri Bul** bir türün üstündeki ve altındaki türleri listeler.
- **Microsoft Docs'ta Ara...**, bir .NET türünün veya üyesinin belgelerini web tarayıcınızda açar.
- **IL'yi Göster**, bir tür veya yöntemin [IL](ilspy.md#read-il) kodunu açar.

Bu öğeler bir adın üzerine sağ tıklayınca açılan menüdedir. İlk seferde menüde **Tanıma Git**, **Başvuruları Bul** ve ondan sonraki iki komut bulunmayabilir, çünkü OpenDevelop adı hâlâ arar. Menüyü yeniden açın.

## Proje olarak kaydetme {#save-as-a-project}

**Projeler** panelinde bütünleştirilmiş koda sağ tıklayın, **C# Projesi Olarak Kaydet...** komutunu seçin ve bir klasör belirleyin. OpenDevelop orada bütünleştirilmiş kodun adını taşıyan bir klasör oluşturur. O klasör varsa ve boş değilse hiçbir şey kaydedilmez. Birkaç bütünleştirilmiş kodu birlikte kaydetmek için onları seçin ve **Çözüm Olarak Kaydet...** komutunu seçin.

Bir ileti, kaç bölümün kaynak koda dönüştürülemediğini söyler. Kaynaklar da kaydedilir ve derlenmiş XAML yeniden `.xaml` dosyalarına dönüşür.

Kaydedilen kod bir başlangıçtır ve değişiklik yapılmadan derlenmeyebilir. Bir .NET Standard kitaplığının projesi, bilgisayarınızdaki .NET çalışma zamanı dosyalarına başvurabilir. Derlenmiyorsa bu başvuruları kitaplığın kullandığı NuGet paketleriyle değiştirin.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Seçenekler {#options}

**Araçlar > Seçenekler > Kaynak koda dönüştürücü**, C# sürümünü ve kodun stilini ayarlar. **Tamam** seçeneğinden sonra açık olan bütünleştirilmiş kodlar yeniden kaynak koda dönüştürülür. [Kaynak koda dönüştürücünün seçenekleri](ilspy.md#options) bölümüne bakın.

Hata ayıklama oturumu sırasında kaynak koda dönüştürülmüş kod istemiyorsanız **Decompile code without symbols while debugging** seçeneğinin işaretini kaldırın.

## Denenen ve denenmeyen {#tried-and-not-tried}

Bu adımları macOS ve Linux'ta Newtonsoft.Json, Serilog, .NET kitaplıkları ve kendi programlarımla, çoğunlukla IDE'nin otomasyonu aracılığıyla denedim. Windows'ta geliştiriciler GAC'den ve çalışan bir işlemden açmayı denedi.

**Projeler** panelindeki türleri ve üyeleri Newtonsoft.Json ile 6.0.0'ın bir test sürümünde macOS'ta, gerçek bir fareyle değil otomasyon aracılığıyla denedim.
