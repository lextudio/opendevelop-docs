# OpenAvalon

[OpenAvalon](/tr/openavalon/), LeXtudio'nun bakımını yaptığı, WPF ve Windows Forms'un açık kaynaklı bir dağıtımıdır. Tanıdık bir programlama modelini masaüstü, mobil ve tarayıcı hedeflerine getirir. OpenDevelop OpenAvalon kullanır ve diğer uygulamalar onu OpenDevelop olmadan kullanabilir. Paketler önizleme sürümleridir ve uyumluluk uygulamaya ve platforma bağlıdır.

OpenAvalon, Wiesław Šoltés'in üç açık kaynak projesinin, LibreWPF, LibreWinForms ve ProGPU'nun kodunu bir araya getirir ve kendi tasarım çalışmalarımızı ve yamalarımızı ekler. Bu projeler için minnettarız: yeni çalışmalarını alırız ve değişikliklerimizi onlara geri sunarız. Paketler `OpenAvalon.*` adlarını taşır ve birbirine uyar; bu yüzden programınız yalnızca onlara başvurur.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Bir WPF veya Windows Forms programını her sistemde çalıştırın](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Metin nasıl çizilir {#how-text-is-drawn}

Düzen ve karakter şekli (glif) konumları OpenAvalon'un kendi grafik altyapısından gelir; bu yüzden satırlar her modda aynı yerlerde bölünür. Yalnızca gliflerin pikselleri farklıdır. Sistemin rasterleştiricisinden gelebilirler ve o zaman oradaki diğer programların metni gibi görünürler veya OpenAvalon'un kendisinden (ProGPU) gelebilirler ve o zaman her sistemde aynı görünürler.

Windows'ta bu, isteğe bağlı bir mod olan OpenAvalon'un kendi işleyicisinin çizdiği pencerelerle ilgilidir. Sıradan WPF pencereleri orada WPF'nin kendi işleyicisini kullanır.

| Sistem | Mod | Neye uygun | Sınırlar | Nasıl elde edilir |
|---|---|---|---|---|
| Windows | DirectWrite ile **ClearType**: kırmızı, yeşil ve mavi ayrı ayrı kaplanır | %100'de sıradan LCD ekranlarda en keskin metin ve WPF programlarının normalde gösterdiği | Opak pencere gerektirir. Metin büyütüldüğünde, ekran görüntülerinde de renkli kenarlar görünür | Windows'ta ClearType açıksa varsayılan; `UseClearType` = `true` |
| Windows | DirectWrite ile **Gri tonlama**: her piksel için tek bir kaplama | Renkli kenar yok. Saydam pencerelerde ve önbelleğe alınmış katmanlarda da doğru. WinUI görünümü | %100'de ClearType'tan biraz daha yumuşak | Windows'ta ClearType kapalıysa varsayılan; `UseClearType` = `false` |
| macOS | Yazı tipi yumuşatmalı **Core Text**: her piksel için tek bir kaplama | Yerel Mac programlarına yakın, biraz daha kalın çizgiler. Renkli kenar yok. Değişken yazı tiplerini işler | Aynı programın diğer sistemlerdeki görünümünden farklı görünür | `UseNativeGlyphRasterization` = `true` |
| Linux, 64 bit | Hinting olmadan, çizgileri hafifçe güçlendirilmiş **FreeType** | Diğer Linux programlarına yakın | `libfreetype.so.6` gerektirir. Değişken yazı tiplerini OpenAvalon çizer | `UseNativeGlyphRasterization` = `true` |
| Tümü | **OpenAvalon'un kendisi** | Her sistemde aynı görünüm | Sistemin diğer programlarından farklı görünür | macOS ve Linux'ta varsayılan; Windows'ta `UseNativeGlyphRasterization` = `false`. iPad, Android ve tarayıcıda şimdiye kadarki tek mod |

Hangisini seçmeli:

- Normal bir masaüstü programı için **Windows'ta hiçbir şey ayarlamayın**. Orada saydam pencereler için veya programınızın resimlerini alırken **gri tonlamayı seçin**.
- Programınız orada diğerleri gibi görünmesi gerektiğinde macOS ve Linux için **sistemin rasterleştiricisini açın**. OpenDevelop ikisinde de bunu yapar; macOS'ta seçeneklerindeki **Metni macOS gibi çiz** bunu kapatır.
- Her yerde aynı görünmesi gerektiğinde **OpenAvalon'un kendisini seçin**.

### Modu ayarlama {#set-the-text-mode}

Proje dosyasında:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Veya kodda, `System.Windows.Media.ProGPU.ProGpuWpfTextRendering` sınıfıyla:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` aynı iki yolla ayarlanır. Değişiklik, pencere bir sonraki kez çizildiğinde görünür.

### Başka bir mod ne zaman devreye girer {#when-another-mode-takes-over}

- ClearType'ın çalışamadığı yerde metin gri tonlamayla çizilir. `UseClearType` Windows dışında hiçbir şeyi değiştirmez ve orada ClearType isteyen metni OpenAvalon'un kendisi çizer.
- OpenAvalon, sistemin rasterleştiricisinin çizmediği glifleri çizer: Windows'ta döndürülmüş metni, macOS ve Linux'ta renkli glifleri ve 6'dan küçük veya 48'den büyük fiziksel piksel boyutlarını.
- Bir öğedeki `TextOptions.TextRenderingMode` ayarların önüne geçer.
- `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` ortam değişkeni her sistemde sistemin rasterleştiricisini kapatır. Karşılaştırmak için kullanın.

Windows'ta geliştiriciler modları, Inter yazı tipiyle 12-24 piksel arasında, 0-255 ölçeğinde DirectWrite ile karşılaştırdı: ClearType en fazla 4, gri tonlama en fazla 2, OpenAvalon'un kendi çizimi ise ortalama 13-36 farklıdır.

Bu bölüm OpenAvalon 12.0.0-preview.242'yi anlatır. macOS'ta iki ayarla bir program derledim, ancak modları her sistemde karşılaştırmadım. Yazı tipi kullanılabilirliği ve giriş yöntemleri platforma göre değişir. OpenDevelop'un metin ayarları için [Yazı tipleri, renkler ve temalar](/tr/manual/appearance#editor-font) sayfasına bakın.

## Tek programda WPF ve Windows Forms {#wpf-and-windows-forms-in-one-program}

Bir program iki çerçeveyi de kullanabilir ve depoda bunun bir örneği (`WpfWinFormsHello`) vardır. Alttaki yığının bir kısmını paylaşırlar, henüz tamamını değil:

| Katman | Durum |
|---|---|
| Metin ve işleme | Paylaşılan: iki çerçeve de `OpenAvalon.Rendering` ve `OpenAvalon.Text` üzerinden çizer (yazı tipleri, şekillendirme, glif rasterleştirme, zengin metin) |
| Giriş yöntemi ve dosya iletişim kutuları | Paylaşılan: WPF ve Windows Forms'a kodun tek bir kopyası hizmet eder |
| WebView2 | Paylaşılan: WPF ve Windows Forms denetimleri aynı WebView2 çekirdeği üzerinde durur |
| macOS'ta erişilebilirlik | Paylaşılan: yerel erişilebilirlik API'lerine tek bir köprü ikisine de hizmet eder |
| Çalışma zamanı bütünleştirilmiş kodları | Paylaşılan: `System.Private.Windows.Core` ve Accessibility'nin tek kopyası |
| Pano ve diğer programlarla sürükle ve bırak | 12.0.0-preview.225'ten itibaren paylaşılan. Windows'ta WPF kendi pano kodunu korur |
| Pencereler ve açılır pencereler, monitörler, ileti, renk ve yazı tipi iletişim kutuları | Henüz paylaşılmıyor: her çerçevenin kendisininki var |
| `WindowsFormsHost` (WPF içinde Windows Forms) | macOS ve Linux'ta (arm64, Wayland ve X11) çalışır. Windows'ta barındırılan form WPF penceresinde görünür; içindeki giriş, odak ve yeniden boyutlandırma denetlenmedi |

Bunu deponun destek matrisinden okudum ve bu sayfa için örnekleri çalıştırmadım. "Zengin metin paylaşılır", metin yığınının tasarımıdır; ayrıca denetlemedim.

## Büyük bir programda her gün kullanılıyor {#used-every-day-by-a-large-program}

OpenDevelop büyük bir WPF programıdır: yerleştirme, kod düzenleyicisi, tasarımcılar, terminal, hata ayıklayıcı ve birçok araç penceresi olan bir IDE. Windows, macOS ve Linux'ta OpenAvalon üzerinde çalışır ve kendi testleri gerçek IDE'yi başlatıp sürer: sürekli tümleştirmede Windows ve Linux'ta, macOS'ta ise geliştiricinin kendi Mac'inde çalışırlar. Bu yüzden düzen, giriş, metin, açılır pencereler veya pencerelerdeki bir sorun önce OpenDevelop'ta ortaya çıkar ve OpenAvalon'da giderilir. Bu, bir çerçevenin kendi örneklerinin gördüğünden daha fazla kullanımdır. Kendi programınızı her hedefte sınamanın yerini tutmaz.

## OpenAvalon'un sundukları {#what-openavalon-provides}

OpenAvalon, masaüstünde WPF ve Windows Forms programlarını çalıştırmanın yanı sıra şunları sunar:

| Özellik | Size ne verir | Durum |
|---|---|---|
| XAML kaynak üreteci | Veri türü sağlandığında türlü bağlama yollarıyla XAML'yi koda derler | Windows, macOS, Linux, iOS ve Android'de çalıştırıldı |
| C#, Visual Basic ve F# aynı biçimde | SDK üçüne de başlangıç kodunu verir. XAML kaynak üreteci Visual Basic'i Visual Basic yazan aynı üreteçle, F#'ı ise bir MSBuild aracıyla destekler. F# yolunda C# ifadeleri ve Çalışırken Yeniden Yükleme yoktur | F# örnekleri ve üreteçli ve derlenmiş XAML (BAML) ile Visual Basic örnekleri macOS, Windows ve Linux'ta (x64 ve ARM64) pencerelerini açar. Doğru çizdikleri yalnızca macOS'ta denetlendi |
| NativeAOT | Desteklenen uygulama yolları için yerel yayımlamayla derlenmiş XAML | Apple silicon işlemcili macOS'ta bir prototip; iOS'ta bir uygulama önceden derlenip simülatörde ve bir iPad'de çalıştırıldı; diğer yerlerde planlanıyor. Her WPF özelliği kırpma veya AOT ile çalışmaz |
| Mobil | Paylaşılan bir uygulamayı çalıştıran iOS ve Android başlıkları (head) | Çalıştırmalar iOS simülatöründe ve Android öykünücüsünde yapıldı; bu yüzden telefonlar önizlemedir. Bir Android cihazında kare hızı ayarlaması ve imzalı bir mağaza derlemesi denenmedi |
| Tarayıcı | Tarayıcı başlığı: .NET 11'de, yayımlama için Mono AOT ile, WebAssembly'de bir WebGPU tuvalinde aynı WPF görünümü. Giriş, pano, dokunma, fare imleci ve (TextCore üzerinden) giriş yöntemleri sayfadan iletilir | Bir önizleme. Başlıkta erişilebilirlik, web görünümü, yazdırma, dosya iletişim kutuları veya Windows Forms yoktur. macOS'ta Chromium ve Safari'de ve bir iPhone'da Safari'de denendi (Mono AOT ve Brotli ile ilk kare yaklaşık 12 saniye sonra). `wasm-tools` iş yükünü ve WebGPU ile WebAssembly exnref içeren bir tarayıcıyı (Chrome 137 veya üstü) gerektirir. Denenmeyenler: Firefox, gerçek bir Android telefon ve GPU'lu bir Linux masaüstü. Tarayıcıda sistem yazı tipleri yoktur; bu yüzden Çince, Japonca veya Korece için bir uygulama kendi yazı tipini sunar |
| Web içeriği | Sistemin web görünümüyle `WebBrowser` denetimi | macOS, iOS ve Android'de çalışır; Linux'ta çalışmaz. `Document` özelliği yoktur ve sayfası, WPF'nin pencerede çizdiği her şeyin üstünde durur |
| WebView2 | Sistemin web görünümü üzerinde `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) olarak Microsoft'un ad alanlarındaki WebView2 API'si. Microsoft'un API'sinin bir alt kümesidir (çekirdeğin 127 türünden 37'si); bu yüzden kod yalnızca bu alt kümeyi kullandığında değişmeden derlenir. WPF ve Windows Forms `WebBrowser` denetimleri onun üzerinde çalışır | preview.199'dan itibaren: macOS, iOS simülatörü, Android öykünücüsü ve Windows (x64 ve ARM64); çerezler, ana nesneler, izinler, indirmeler ve yeni pencerelerle. Windows'ta WPF örneği 42 denetimin 40'ını geçti; başarısız olan ikisi, dahil olan ancak tam denetlenmeyen indirmelerle ilgilidir. Windows Forms denetimi Windows'ta denenmedi. Linux veya tarayıcı için arka uç yoktur |
| Pano ve sürükle ve bırak | WPF ve Windows Forms için diğer programlarla alışverişi yapılan metin, HTML, RTF, görüntü, dosya ve kendi biçimleriniz | 12.0.0-preview.225'ten itibaren Windows, macOS ve Linux'ta. Diğer programlardan ve programlara sürüklemeler telefonlarda ve tarayıcıda çalışmaz. [OpenAvalon notları](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) sınırları listeler. Windows'ta bir WPF ve bir Windows Forms programıyla denendi: Ekran Alıntısı Aracı'ndan görüntü yapıştırma ve Dosya Gezgini'nden dosya bırakma. Diğer biçimler, bir programdan dışarı sürükleme, macOS ve Linux denenmedi |
| WPF'de yazdırma | macOS ve Linux'ta CUPS, iOS ve Android'de sistemin yazdırma ekranı | Bu sistemlerde çalıştırıldı. Windows Forms yalnızca Windows'ta yazdırır |
| Erişilebilirlik | WPF otomasyon eşlerinden yerel erişilebilirlik API'lerine platform köprüleri | Windows, macOS, iOS ve Android'de kısmi, Linux'ta ve tarayıcıda yok. Henüz hiçbir ekran okuyucu onu onaylamadı. Desteklediğiniz yardımcı teknolojiyle sınayın |
| `WindowsFormsHost` | WPF içinde Windows Forms barındırma | macOS ve Linux'ta (arm64) çalışır. Windows'ta barındırılan form görünür; giriş, odak ve yeniden boyutlandırma denetlenmedi |

Güncel örnekler ve sınandıkları yapılandırmalar için [OpenAvalon deposuna](https://github.com/lextudio/openavalon/tree/main/samples) bakın.

## Paketleri alın {#get-the-packages}

[OpenAvalon paketlerini kullanma](use-openavalon.md) sayfası paket kaynağını, SDK sürümünü ve XAML kaynak üretecini açıklar.

## Sorun bildirme {#report-a-problem}

[OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) deposunda bir issue açın. Paket sürümünü, işletim sistemini ve mimariyi ve sorunu yeniden üreten küçük bir programı ekleyin.
