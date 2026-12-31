# Program yayımlama

Programınız başkaları için hazır olduğunda OpenDevelop onların yükleyeceği şeyi oluşturabilir: macOS için bir disk görüntüsü, Windows veya Linux için bir paket, bir Android uygulaması veya web sunucusu için bir klasör.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Bir OpenAvalon uygulaması yayımlayın](walkthroughs/publish-program.md).
<!-- /walkthroughs -->

## Neler oluşturabilirsiniz {#formats}

| Sonuç | Hedef | Oluşturulduğu yer |
|---|---|---|
| Disk görüntüsü (`.dmg`) veya uygulama (`.app`, `.zip` olarak da) | macOS | macOS |
| Paket (`.msix`) | Windows ve Microsoft Store | Windows |
| Paket (`.deb`) | Debian ve Ubuntu | Linux veya macOS |
| Paket (`.aab`) veya doğrudan yükleme dosyası (`.apk`) | Android ve Google Play | Herhangi bir sistem |
| Web sunucusu için klasör | Tarayıcılar | Herhangi bir sistem |

Komut, OpenAvalon kullanan programlar, masaüstü için Uno Platform programları ve Android ile tarayıcı projeleri için vardır. Windows ve Linux paketleri `OpenAvalon.Sdk` 12.0.0-preview.236 veya daha yenisini gerektirir.

Penceresi olan diğer programlar yalnızca macOS biçimlerini alır ve yalnızca `net10.0` gibi düz bir çerçeveyi hedefliyorlarsa. `net10.0-windows` gibi bir hedefi olan Microsoft'un WPF veya Windows Forms projesinde komut yoktur: [Terminal](terminal.md)'de `dotnet publish` kullanın. ASP.NET Core projesinde [**Klasöre Yayımla...**](web-projects.md#publish) vardır.

## Yayımlama {#publish}

1. **Projeler** panelinde projeye sağ tıklayın ve **Yayımla…** komutunu seçin.
2. **Ne oluşturulacak:** sonucu seçin. Bilgisayarınızda oluşturulamayanlar nedeniyle birlikte gridir.
3. **Uygulama hakkında:** adı, `com.example.notes` gibi uygulama kimliğini ve sürümü girin. Bir `.deb` için **Paket sorumlusu**'nu da `Name <name@example.com>` biçiminde girin. Paketi alan herkes onu okuyabilir. Bu değerler proje dosyasına kaydedilir.
4. **Seçenekler:** işlemciyi ve [imzayı](#signing) seçin. Bu seçimler sizindir ve projeyi değiştirmez.
5. **Sonuç klasörü**'nü seçip başlatın. O klasördeki eski bir sonuç korunur.
6. Son sayfa adımları, her birinin onay işareti ve süresiyle listeler. Bittiğinde **Klasörde Göster** klasörü açar.

Başarısız olursa **Çıktı** paneli nedenini gösterir.

Son sayfa komutu da gösterir: özellikleri olan tek bir `dotnet publish`. Aynısını bir betikte veya CI'da yapmak için kopyalayın. Parolalar içinde değildir.

macOS'ta **Özelleştir…**, projede `Platforms/macOS/Info.plist` gibi dosyalar oluşturur; bunlara daha fazla bilgi ekleyebilirsiniz. O andan sonra bunlar kullanılır.

## İmzaya gereksiniminiz var mı? {#signing}

İmza, sisteme programı kimin yaptığını söyler. İlk bir deneme için kendinizinki olmadan yapabilirsiniz:

| Hedef | Kendi imzanız olmadan | İmzayla |
|---|---|---|
| macOS | macOS indirmeyi başlangıçta engeller. Kullanıcılar **System Settings > Privacy & Security** altında izin verir | Apple denetledikten sonra normal açılır |
| Windows | Microsoft Store paketi alır ve kendisi imzalar. Store dışında Windows onu yüklemez | Sertifikaya güvenilen yerde Windows onu yükler |
| Linux | `.deb` imzalanmaz | |
| Android | Yalnızca denemeler için bir test anahtarı | Google Play kabul eder |

Anahtarlar ve sertifikalar projeye değil size aittir. **Araçlar > Seçenekler > Araçlar** altında her tür için bir sayfadadır. Parolalar sisteminizin gizli bilgiler deposunda tutulur. Böyle bir deposu olmayan bir Linux bilgisayarı parolayı her seferinde sorar.

### macOS {#macos}

Apple Developer Program'da ücretli üyelik ve bir App Store Connect anahtarı gerekir. **İmza** yanındaki **Takım Ekle**'yi seçin ve adımları izleyin. Anahtarın **Admin** erişimine sahip olması gerekir ve Apple dosyasını yalnızca bir kez sunar; bu yüzden güvenli bir yerde tutun. OpenDevelop onu Mac'in anahtar zincirinde tutar. Bu, [iOS uygulamalarının](ios-apps.md#sign-the-app) kullandığı Xcode ile oturum açma değildir.

Mac'inizde henüz **Developer ID Application** sertifikası yoksa OpenDevelop sizi istek boyunca yönlendirir. Ardından programı imzalar, denetim için Apple'a gönderir ve yanıtı sonuca ekler.

Son sayfadaki adımlar imzalama, disk görüntüsünü oluşturma, Apple'a gönderme, Apple'ın denetimini bekleme ve yanıtı eklemedir. İmzalarken dosyaları sayar, örneğin "60 / 87". Apple'ın denetimi genellikle birkaç dakika, bazen daha uzun sürer.

- macOS anahtar zincirinizin parolasını sorarsa **Always Allow** seçin. Aksi halde her dosya için yeniden sorar.
- macOS, `Contents/MacOS` içinde programın yanında adında nokta olan bir klasör bulunan uygulamayı imzalayamaz. OpenDevelop bunu başta söyler. Böyle klasörler `Contents/Resources` içine aittir.

Zaten derlediğiniz bir uygulama için **Araçlar > Mac Uygulamasını İmzala…** komutunu kullanın. Bir kopya üzerinde çalışır ve uygulamanın kendisini değiştirmez.

### Windows {#windows}

**Windows İmzalama** kod imzalama sertifikalarınızı listeler. Anahtar bir imzalama belirtecindeyse belirtecin bir penceresi PIN'ini isteyebilir.

**Test Sertifikası Oluştur…**, bir yıl geçerli bir sertifika oluşturur. OpenDevelop onu Windows'un sertifika deposunda değil bir dosyada tutar. Windows onunla imzalanan paketi yalnızca sertifikaya güvenilen bilgisayarlarda yükler: **Sertifikayı Kaydet…**'i seçin, dosyayı oraya götürün ve kendiniz güvenin. OpenDevelop bunu yapmaz.

Microsoft Store için **İmzasız, Microsoft Store için** seçeneğini belirleyin ve Partner Center'ın gösterdiği **Yayımcı**'yı girin.

### Android {#android}

**Android İmzalama** anahtarlarınızı içerir. **Android Anahtarı Ekle…** yeni bir tane oluşturur veya bir dosyadan alır.

::: warning Anahtarın bir kopyasını saklayın
Bir uygulamanın her güncelleştirmesi öncekiyle aynı anahtarı gerektirir. Anahtarı veya parolasını kaybederseniz uygulamayı güncelleştiremeyebilirsiniz. **Kopyasını Kaydet…**'i kullanın.
:::

Bir anahtarı listeden kaldırmak dosyasını silmez.

## Neler denendi {#what-was-tried}

Geliştiriciler bunları 6.0.0'ın yayınından önce denedi:

| Sonuç | Neler denendi |
|---|---|
| `.msix` | Sihirbazla Windows x64'te imzasız oluşturuldu. İçindeki program başlıyor; paket yüklenmedi |
| `.deb` | Sihirbazla ARM64 üzerinde Ubuntu 26.04'te oluşturuldu ve içeriği denetlendi. Program başlıyor. `apt` ile yükleme denenmedi |
| `.app` ve `.zip` | macOS'ta aynı komutla, sertifikasız oluşturuldu. Program başlatılmadı |
| `.apk` | OpenDevelop'un oluşturduğu bir anahtarla imzalandı ve Google'ın `apksigner` aracıyla denetlendi. Yüklenmedi |
| `.dmg`, `.aab`, web sunucusu klasörü | Denenmedi |
| Android ve Windows anahtar sayfaları | Windows ve Ubuntu'da bir Android anahtarı ekleme, kaydetme ve kaldırma |

Apple'ın gerçek bir sertifikasıyla imzalama **Mac Uygulamasını İmzala** içinde bir kez denendi. Sertifika çalıştı, ancak macOS programın yanında adında nokta olan bir klasör bulunduğu için uygulamayı reddetti. Apple'ın denetimi bu pencereden veya **Yayımla…**'dan denenmedi.
