# iOS uygulamaları: Simülatör'de derleme ve çalıştırma

Bu sayfa küçük bir iOS uygulamasını şablondan iOS Simülatörü'ne kadar, önce komut satırıyla, sonra OpenDevelop'ta **Hata Ayıkla** ile adım adım anlatır. Mac gerekir: iOS araçları Xcode kullanır.

![iOS Simülatörü'nde çalışan şablon uygulama](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [İlk mobil uygulamanız](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Önce gerekenler {#what-you-need-first}

- **Xcode** yüklü ve lisansını kabul edip simülatörleri yüklemesi için bir kez açılmış bir Mac.
- .NET **iOS iş yükü**: `dotnet workload install ios`. `dotnet workload list` ile denetleyin.
- OpenDevelop'un Simülatör için imzalama kimliğine veya Apple hesabına gereksinimi yoktur. Gerçek bir cihazın vardır: [iPhone veya iPad'de hata ayıklama](#debug-on-an-iphone-or-ipad) bölümüne bakın.

## Uygulamayı oluşturma ve derleme {#create-and-build-the-app}

Bir terminalde:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

İlk derleme yaklaşık bir dakika sürdü. Xamarin ayar dosyası `Settings.plist`'in kullanım dışı olduğuna dair bir uyarı yazdırdı; derleme yine başarılı oldu. Uygulama `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app` içindedir. Intel Mac'te `iossimulator-x64` kullanın.

Onu elle bir Simülatör'e koymak için:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

Uygulama "Hello, iOS!" gösterdi.

## OpenDevelop'tan çalıştırma {#run-it-from-opendevelop}

1. **Dosya > Aç** komutunu seçin ve `IosApp.csproj` dosyasını belirleyin. OpenDevelop yanında bir `IosApp.sln` oluşturur.
2. **Hata Ayıkla > iOS Simulator** altındaki seçenekler **Otomatik** ve `xcrun simctl`'in listelediği, her biri iOS sürümüyle her simülatördür. Başlatılmış olanda bir nokta vardır. Birini seçin veya **Otomatik** bırakın.
3. **Hata Ayıkla > Çalıştır** (F5) komutunu seçin. **Hata Ayıklama** çıktısı derlemeyi, ardından "Installing on iPhone 17 (iOS 27.2)..." gösterir ve uygulama hata ayıklayıcı ekli olarak Simülatör'de başlar.

**İlk seferde sabırlı olun.** **Otomatik** ile OpenDevelop hiç başlatılmamış iOS 27.2 üzerindeki bir iPhone 17'yi seçti. Yükleme adımı uygulama görünmeden önce yaklaşık beş dakika sürdü ve bu sırada **Hata Ayıklama** çıktısı yeni bir şey göstermedi. Daha önce başlatılmış bir simülatör ve ikinci bir çalıştırma çok daha hızlıydı: tek başına derleme yedi saniye sürdü. Bekleme sizi kaygılandırıyorsa ilk çalıştırmadan önce simülatörü kendiniz bir kez başlatın (`xcrun simctl boot ...` ve `xcrun simctl bootstatus ... -b`).

## iPhone veya iPad'de hata ayıklama {#debug-on-an-iphone-or-ipad}

Uygulama orada Mac'inizin bir işlemi değildir; bu yüzden hata ayıklayıcı ona dışarıdan eklenemez. OpenDevelop uygulamanın içine küçük bir ajan (`SharpDbg.IosAgent`) koyar. Ajan uygulamanın içinde çalışır ve USB kablosu veya Wi-Fi üzerinden IDE ile konuşur.

**Gerekenler.**

- Yukarıdaki her şey ve Mac ile eşleştirilmiş cihaz. USB kablosuyla bağlayın veya Mac ile aynı ağda olsun.
- Xcode'un oturum açtığı bir Apple hesabı. Uygulamanızı denemek için ücretsiz olanı yeterlidir: [Uygulamayı imzalama](#sign-the-app) bölümüne bakın.

**Adımlar.**

1. **Hata Ayıkla > iOS Cihazı** altında veya araç çubuğunda **Çalıştır**'ın yanındaki açılır listede, `devicectl`'in bildiği eşleştirilmiş cihazlar simülatörlerin yanında listelenir. Bir nokta, kabloyla veya Wi-Fi üzerinden erişilebileni işaretler. Cihazınızı seçin. Seçim projeyle saklanır. Uygulamanın cihaz için henüz geçerli bir provizyon profili yoksa F5'e bastığınızda OpenDevelop [nasıl imzalanacağını](#sign-the-app) sorar.
2. F5 tuşuna basın. OpenDevelop, iOS SDK ikisini de imzalasın diye uygulamayı içindeki ajanla `ios-arm64` için derler. Uygulamayı `devicectl` ile başlatır ve ajana bağlanır. Kablo takılıysa kabloyu kullanır. Uygulamanın çıktısı **Hata Ayıklama** panelinde görünür.
3. Kesme noktaları koyun, adımlayın ve değişkenlere bakın. **Hata Ayıkla > İşlemi Durdur** cihazdaki uygulamayı sonlandırır.

**Bilinmesi gerekenler.**

- **iOS, başlaması yaklaşık 20 saniye süren bir uygulamayı sonlandırır** ve kesme noktasında geçen süre sayılır. `FinishedLaunching` içinde bundan daha uzun durduğumda uygulama gitti ve hata ayıklama oturumu sona erdi. Başlangıçtan sonra böyle bir sınır yoktur: uygulamayı bir zamanlayıcıdaki bir kesme noktasında 40 saniye tuttum ve devam etti.
- **Otomatik** her zaman bir simülatör demektir. Seçtiğiniz ve bağlı olmayan bir cihaz hatadır. OpenDevelop sizin yerinize asla başka birini seçmez.
- iOS başlaması çok uzun süren bir uygulamayı sonlandırdığı için uygulama IDE'nin bağlanmasını en fazla 15 saniye bekler.
- Wi-Fi üzerinden hata ayıklayıcı, macOS'un Mac ile eşleştirilmiş cihaz arasında tuttuğu şifreli tüneli kullanır. Hata ayıklama bağlantı noktası ağdaki başkalarına açık değildir.
- Cihazda zaten çalışan bir uygulamaya ekleme desteklenmez.
- Çözümü açtıktan hemen sonra F5 `NETSDK1047` ile başarısız olursa yeniden basın. Bende bir kez oldu.

**Neler çalışıyor, neler çalışmıyor.** Bunu USB üzerinden iOS 17.7 kullanan bir iPad Pro (10,5 inç) üzerinde, Apple silicon işlemcili ve Xcode 27.2 kurulu bir Mac'ten, bir geliştirme derlemesinde denedim.

| Çalışan | Cihazda çalışmayan |
|---|---|
| Uygulama çalışırken eklediğiniz dahil kesme noktaları, işlev kesme noktaları ve kesme noktasında günlük iletisi | **Yerel Değişkenler** penceresinde yeni bir değer |
| Üzerinden, içine ve dışına adımlama ve **Duraklat** | Sonraki deyimi ayarlama |
| Yerel değişkenler, bir nesnenin üyeleri, Otomatikler ve düzenleyicide değerler | Bellek, Yazmaçlar ve Ayrıştırılmış Kod |
| Yöntem çağıran veya `count = 5` gibi değer atayanlar dahil ifade değerlendirme | |
| Çağrı yığını, iş parçacıkları, paralel yığınlar ve yüklenen modüller | |
| İşlenen bir özel durumda, türü ve iletisi bir kartta olacak şekilde durma | |
| Uygulamanın çıktısı, **Hata Ayıklayıcı Olmadan Çalıştır** ve zaten çalışan bir uygulamanın üzerine başlatma | |
| Projeyi derleyip uygulamayı yeniden başlatan **Yeniden Başlat**. 100 saniye sürdü | |

**Wi-Fi üzerinden** şunlar iOS 17.7 kullanan bir iPad'de sınandı: başlatma, kesme noktası, yerel değişkenler, kesme noktasında günlük iletisi, **Yeniden Başlat** ve **İşlemi Durdur**.

**Denenmeyenler:** iPhone, iOS'un daha yeni sürümleri, Release yapılandırması, kesme noktası koşulları ve bağlı olmayan bir cihaz.

## Uygulamayı imzalama {#sign-the-app}

Apple, bir uygulamanın cihazda yalnızca bir ekip imzaladığında çalışmasına izin verir. Ekipler Xcode'daki hesaplardan gelir, çünkü Apple bir Apple hesabında oturum açmaya yalnızca Xcode'a izin verir.

**Araçlar > Seçenekler > Araçlar > iOS İmzalama** Xcode'un takımlarını listeler. Sizinki orada yoksa **Takımlar** yanındaki **Xcode ile Oturum Aç** düğmesine tıklayın. Pencere sizi oturum açma boyunca yönlendirir ve Xcode yeni bir takıma sahip olunca biter. Parolayı Xcode'a girersiniz; OpenDevelop onu görmez. Bir takımı kaldırmak için Xcode'da oturumu kapatın.

| Hesap | Bilinmesi gerekenler |
|---|---|
| Ücretsiz | Bir profil 7 gün geçerlidir ve bir cihazda en fazla 3 böyle uygulama olabilir |
| Apple Developer Program'ın bir takımı (ücretli) | OpenDevelop, eksik olduklarında bir geliştirme sertifikası da oluşturur ve cihazı kaydeder |

Cihaz için geçerli profili olmayan bir uygulamayı başlattığınızda **iOS Cihazı için İmzala** penceresi açılır:

1. Takımı seçin.
2. `com.example.app` gibi **Uygulama Kimliği**'ni denetleyin. Başka bir takıma ait olmamalıdır.
3. **Oluştur ve Devam Et**'i seçin.

Bu, Apple hesabınızda uygulama kimliğini ve bir geliştirme profili oluşturur. **Simülatör Kullan** bunun yerine uygulamayı bu kez orada başlatır.

- **Süresi dolunca otomatik olarak yenile** ile OpenDevelop, eskisi süresi dolduktan sonraki ilk başlatmada yeni bir profil oluşturur. Profil oluşturmasını durdurmak için seçeneklerde **Provizyon profilleri** altında **Yalnızca mevcut olanları kullan**'ı seçin.
- OpenDevelop takımı ve uygulama kimliğini proje dosyasında değil, projenin kendi ayarlarınızda tutar.
- Kendi `CodesignKey` veya `CodesignProvision` değerini adlandıran bir proje olduğu gibi bırakılır.
- Burada App Store Connect anahtarı gerekmez. O yalnızca [Mac uygulamaları](publishing.md#macos) içindir.

Xcode ile oturum açma bir Mac'te denendi. Geliştiriciler ayrıca bir iPad'de çalışan bir uygulama için profil oluşturttu. Bunu F5 ve **iOS Cihazı için İmzala** penceresiyle değil bir komutla yaptılar; o pencere denenmedi.

## Neler denendi {#what-was-tried}

macOS'ta (Apple silicon) Xcode 27.2, iOS iş yükü 27.2, OpenDevelop 6.0 ve yukarıdaki şablonla: iOS 26.5 simülatöründe komut satırından derleme, yükleme ve başlatma; IDE'de de derleyen, iOS 27.2 simülatörüne yükleyen ve uygulama çalışırken "debugging" durumuna ulaşan **Hata Ayıkla > Çalıştır**. **Denenmedi:** Simülatör'de bir iOS uygulamasında kesme noktaları, Çalışırken Yeniden Yükleme, yayın derlemeleri ve App Store, Intel Mac, MAUI iOS uygulamaları (MAUI tasarımcısı için [Tasarımcılar](designers.md) sayfasına bakın).
