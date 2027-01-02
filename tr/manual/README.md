# OpenDevelop kullanıcı el kitabı

Bu el kitabı, program yazmak için OpenDevelop kullananlar içindir. [Desteklenen sistemler](installation.md#supported-systems) olan Windows, macOS ve Ubuntu'daki 6.0.2 sürümünü anlatır. Diğer Linux dağıtımları olanaklar ölçüsünde desteklenir.

## Buradan başlayın {#start-here}

1. [OpenDevelop'u yükleme](installation.md): indirin, başlatın ve bir .NET SDK seçin.
2. [İlk projeniz](first-project.md): bir konsol uygulaması oluşturun, derleyin ve çalıştırın.
3. [Projeler ve çözümler](projects.md): bir çözüm açın, dosya ve başvuru ekleyin, başlangıç projesini seçin.

Aşağıdaki sayfalar ihtiyacınıza göre gruplandırılmıştır: öğreticiler yaparak öğretir, nasıl yapılır kılavuzları bir işte yardımcı olur, başvuru sayfaları da bakılacak bilgileri listeler.

## Öğreticiler {#tutorials}

- [İlk projeniz](first-project.md): bir konsol uygulaması oluşturun, derleyin ve çalıştırın.
- [Bir çözümde birkaç proje](several-projects.md): bir sınıf kitaplığı ekleyin, ona başvurun ve programı çalıştırın.
- [Adım adım kılavuzlar](walkthroughs.md): C#, masaüstü, web ve mobil programlar, hata ayıklama, Git, Sohbet ve eklentiler için kısa kılavuzlar.

## Nasıl yapılır kılavuzları {#everyday-work}

### Kurulum {#setting-up-the-ide}

- [OpenDevelop'u yükleme](installation.md): indirin, başlatın ve bir .NET SDK seçin.
- [Tarayıcıda OpenDevelop](web.md): IDE'yi yüklemeden Chrome veya Edge'de kullanın (önizleme) ve dosyalarınızın nerede olduğunu öğrenin.
- [Web sürümünü kendi sunucunuza koyma](web-server.md): web sürümünü kendi adresinizden sunun.
- [Yazı tipleri, renkler ve temalar](appearance.md): IDE teması, düzenleyicinin yazı tipi ve kodun renkleri.
- [Pencereler, paneller ve düzenler](windows.md): panelleri gösterin ve gizleyin, düzenleri kaydedip uygulayın ve düzenlerin nerede saklandığını öğrenin.
- [Eklentiler](addins.md): Eklenti Yöneticisi ile eklentileri yükleyin, güncelleştirin ve kaldırın.
- [Ek eklentiler (önizleme)](extra-addins.md): opendevelop-addins deposundaki eklentiler.
- [HTML IntelliSense](html-intellisense.md): HTML dosyaları için dil sunucusunu yükleyin.
- [Dockerfile vurgulama ve kod tamamlama](dockerfile.md): Dockerfile dosyalarını renklendirin ve dil sunucularını yükleyin.

### Kod yazma {#write-code}

- [Projeler ve çözümler](projects.md): bir çözüm açın, dosya ve başvuru ekleyin, başlangıç projesini seçin.
- [Kod düzenleme](editor.md): kod tamamlama, gezinti, arama, yeniden düzenleme ve biçimlendirme.
- [Yer imleri](bookmarks.md): satırları işaretleyin ve aralarında geçiş yapın.
- [Sohbet ve yapay zekâ ile kod tamamlama](chat.md): kendi yüklediğiniz bir kodlama ajanıyla çalışın.
- [.resx dosyalarını çevirme](translator.md): çevirileri düzenleyin ve denetleyin.
- [Birçok dosyayı birlikte çevirme](translation-projects.md): bir uygulamanın bütün dosyaları için aynı terimlerle tek bir liste.
- [Arama](search.md): dosyalarda metin bulun ve Arama Sonuçları panelini okuyun.
- [NuGet paketleri](packages.md): bir projenin paketlerini ekleyin, kaldırın ve geri yükleyin.
- [Metin şablonları (T4)](text-templates.md): kod veya metin yazan `.tt` şablonlarını çalıştırın.
- [Görsel tasarımcılar](designers.md): XAML dosyalarının ve formların tasarım görünümü.
- [F# projeleri](fsharp.md): F# ile nelerin çalıştığı, dosyaların sırası, betikler, testler ve hata ayıklama.
- [WPF ve Windows Forms ile Visual Basic ve F#](vb-fsharp-desktop.md): şablonlar, tasarımcı ve derlemeyle ilgili bir sınırlama.
- [C++ projeleri](cpp-projects.md): Windows'ta neler yüklenmeli ve hata iletileri ne anlama geliyor.
- [Python](python.md): Python için tamamlama, çalıştırma, hata ayıklama ve testler (önizleme eklentisi).
- [PowerShell](powershell.md): betik ve Pester testi yazma, çalıştırma ve hata ayıklama (önizleme eklentisi).
- [.NET MAUI tasarımcısı](maui-designer.md): macOS, Windows ve Linux'ta MAUI sayfaları tasarlayın (önizleme eklentisi).

### Derleme, çalıştırma ve test etme {#build-run-and-test}

- [Derleme](building.md): derleme komutları, yapılandırmalar, hatalar ve paketler.
- [Hatalar ve görevler](problems.md): Hata Listesi ve Görev Listesi panelleri.
- [Hata ayıklama](debugging.md): kesme noktaları, adımlama, değişkenler ve başlatma profilleri.
- [Birim testi](unit-testing.md): Birim Testleri paneliyle testleri bulun, çalıştırın ve hatalarını ayıklayın.
- [Web projeleri](web-projects.md): ASP.NET Core projeleri oluşturun ve çalıştırın: Web API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK ve öykünücüler](android.md): Android SDK Yöneticisi ve Cihaz Yöneticisi.
- [Android uygulamaları](android-apps.md): bir Android uygulaması derleyin ve komut satırından veya Hata Ayıkla ile öykünücüde çalıştırın.
- [iOS uygulamaları](ios-apps.md): bir iOS uygulaması derleyin ve komut satırından veya Hata Ayıkla ile simülatörde çalıştırın.
- [Program yayımlama](publishing.md): bir disk görüntüsü, paket, Android uygulaması veya web sunucusu için klasör oluşturun.
- [Bütünleştirilmiş kodu kaynağı olmadan okuma](assemblies.md): bir .dll veya .exe dosyasını, C# dosyalarından oluşan salt okunur bir proje olarak açın.
- [OpenDevelop'u ILSpy yerine kullanma](ilspy.md): arama, Çözümle, meta veriler, IL, karşılaştırma ve PDB dosyaları.

### Diğer araçlar {#other-tools}

- [Git](git.md): değişen dosyaları ve satırları görün, commit edin, karşılaştırın ve geçmişi okuyun.
- [GitHub](github.md): oturum açın, bir depoyu klonlayın ve açın.
- [Terminal](terminal.md): IDE'nin içinde bir komut satırı.
- [C# ve F# Interactive](interactive.md): kodu, proje olmadan, girdikçe çalıştırın.
- [Google Cloud](google-cloud.md): Cloud Run hizmetlerini ve günlüklerini görün, `gcloud` ile Cloud Run'a dağıtın (önizleme eklentisi).
- [AWS Lambda](aws-lambda.md): Lambda işlevlerini ve günlüklerini görün, `dotnet lambda` ile Lambda'ya dağıtın (önizleme eklentisi).
- [Azure Functions](azure-functions.md): Core Tools ile Azure Functions projelerini yerel olarak oluşturun ve çalıştırın (önizleme eklentisi).

### Sorunları giderme {#fix-problems}

- [Sorun giderme](troubleshooting.md): derleme, tasarımcı, testler veya düzenleyici çalışmadığında yapılacaklar.

## Başvuru {#reference}

- [Proje türleri ve diller](templates.md): Yeni Proje penceresi ve hangi şablonun hangi işe uygun olduğu.
- [Klavye kısayolları](shortcuts.md): menülerin kısayolları tek bir yerde.
- [Seçenekler penceresi](options.md): Araçlar > Seçenekler altındaki her sayfanın ne işe yaradığı ve bunları açıklayan sayfaların bağlantıları.
- [Başlangıç Sayfası ve Yardım menüsü](start-page.md): son çözümleri yeniden açma, Web bağlantıları ve Hakkında penceresi.

## Açıklamalar {#explanation}

- [.NET çalışma zamanı ve .NET SDK](dotnet-sdks.md): IDE'yi hangi .NET çalıştırır, projelerinizi hangisi derler.
- [OpenDevelop bir klasöre güvenip güvenmediğinizi neden sorar](workspace-trust.md): Kısıtlı Mod neleri engeller ve neden.
- [Kod renklerini nasıl alır](coloring.md): dil bilgisi, dil hizmeti ve her birinin ayarları.

## Bir sayfa yazma {#write-a-page}

Bir sayfa eksik veya yanlışsa [CONTRIBUTING.md](../../CONTRIBUTING.md) dosyasına bakın.

## Yardım alma {#getting-help}

Sorularınızı, fikirlerinizi ve hata bildirimlerinizi [GitHub sorun kayıtları](https://github.com/lextudio/OpenDevelop/issues) olarak bekliyoruz. **Yardım > Hakkında** penceresinde gösterilen, kullandığınız sürümü ve işletim sisteminizi belirtin.

## Yazım kuralları {#conventions}

**Derle > Çözümü Derle** şu anlama gelir: **Derle** menüsünü açın ve **Çözümü Derle** komutunu seçin. **Araçlar > Seçenekler** seçenekler penceresini açar; ardından gelen adlar, o penceredeki kategori ve sayfadır.

Kısayollar Windows ve Linux için yazılmıştır. macOS'ta Ctrl yerine Command kullanılır; yani Ctrl+S aynı zamanda Command+S'dir. macOS bazı kısayolları kendisi için ayırır, bu yüzden birkaç komutun orada başka bir tuşu vardır: **Hata Ayıklayıcı Olmadan Çalıştır** Alt+F5'tir. Her kısayolu **Araçlar > Seçenekler > Genel > Klavye** sayfasında değiştirebilirsiniz.

6.0.1'den itibaren, başka bir [tuş şeması](shortcuts.md) seçmediğiniz sürece tuşlar Visual Studio'nunkilerdir.
