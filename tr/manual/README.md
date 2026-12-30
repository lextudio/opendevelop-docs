# OpenDevelop kullanıcı el kitabı

Bu el kitabı, program yazmak için OpenDevelop kullananlar içindir. [Desteklenen sistemler](installation.md#supported-systems) olan Windows, macOS ve Ubuntu'daki 6.0.0 sürümünü anlatır. Diğer Linux dağıtımları olanaklar ölçüsünde desteklenir.

## Buradan başlayın {#start-here}

1. [OpenDevelop'u yükleme](installation.md): indirin, başlatın ve bir .NET SDK seçin.
2. [İlk projeniz](first-project.md): bir konsol uygulaması oluşturun, derleyin ve çalıştırın.
3. [Projeler ve çözümler](projects.md): bir çözüm açın, dosya ve başvuru ekleyin, başlangıç projesini seçin.

Aşağıdaki sayfalar ihtiyacınıza göre gruplandırılmıştır: öğreticiler yaparak öğretir, nasıl yapılır kılavuzları bir işte yardımcı olur, başvuru sayfaları da bakılacak bilgileri listeler.

## Öğreticiler {#tutorials}

- [İlk projeniz](first-project.md): bir konsol uygulaması oluşturun, derleyin ve çalıştırın.
- [Bir çözümde birkaç proje](../../manual/several-projects.md): bir sınıf kitaplığı ekleyin, ona başvurun ve programı çalıştırın.
- [Adım adım kılavuzlar](walkthroughs.md): C#, masaüstü, web ve mobil programlar, hata ayıklama, Git, Sohbet ve eklentiler için kısa kılavuzlar.

## Nasıl yapılır kılavuzları {#everyday-work}

### Kurulum {#setting-up-the-ide}

- [OpenDevelop'u yükleme](installation.md): indirin, başlatın ve bir .NET SDK seçin.
- [Tarayıcıda OpenDevelop](../../manual/web.md): IDE'yi yüklemeden Chrome veya Edge'de kullanın (önizleme) ve dosyalarınızın nerede olduğunu öğrenin.
- [Web sürümünü kendi sunucunuza koyma](../../manual/web-server.md): web sürümünü kendi adresinizden sunun.
- [Yazı tipleri, renkler ve temalar](../../manual/appearance.md): IDE teması, düzenleyicinin yazı tipi ve kodun renkleri.
- [Pencereler, paneller ve düzenler](../../manual/windows.md): panelleri gösterin ve gizleyin, düzenleri kaydedip uygulayın ve düzenlerin nerede saklandığını öğrenin.
- [Eklentiler](../../manual/addins.md): Eklenti Yöneticisi ile eklentileri yükleyin, güncelleştirin ve kaldırın.
- [Ek eklentiler (önizleme)](../../manual/extra-addins.md): opendevelop-addins deposundaki eklentiler.
- [HTML IntelliSense](../../manual/html-intellisense.md): HTML dosyaları için dil sunucusunu yükleyin.
- [Dockerfile vurgulama ve kod tamamlama](../../manual/dockerfile.md): Dockerfile dosyalarını renklendirin ve dil sunucularını yükleyin.

### Kod yazma {#write-code}

- [Projeler ve çözümler](projects.md): bir çözüm açın, dosya ve başvuru ekleyin, başlangıç projesini seçin.
- [Kod düzenleme](../../manual/editor.md): kod tamamlama, gezinti, arama, yeniden düzenleme ve biçimlendirme.
- [Yer imleri](../../manual/bookmarks.md): satırları işaretleyin ve aralarında geçiş yapın.
- [Sohbet ve yapay zekâ ile kod tamamlama](../../manual/chat.md): kendi yüklediğiniz bir kodlama ajanıyla çalışın.
- [.resx dosyalarını çevirme](../../manual/translator.md): çevirileri düzenleyin ve denetleyin.
- [Birçok dosyayı birlikte çevirme](../../manual/translation-projects.md): bir uygulamanın bütün dosyaları için aynı terimlerle tek bir liste.
- [Arama](../../manual/search.md): dosyalarda metin bulun ve Arama Sonuçları panelini okuyun.
- [NuGet paketleri](../../manual/packages.md): bir projenin paketlerini ekleyin, kaldırın ve geri yükleyin.
- [Metin şablonları (T4)](../../manual/text-templates.md): kod veya metin yazan `.tt` şablonlarını çalıştırın.
- [Görsel tasarımcılar](../../manual/designers.md): XAML dosyalarının ve formların tasarım görünümü.
- [F# projeleri](../../manual/fsharp.md): F# ile nelerin çalıştığı, dosyaların sırası, betikler, testler ve hata ayıklama.
- [WPF ve Windows Forms ile Visual Basic ve F#](../../manual/vb-fsharp-desktop.md): şablonlar, tasarımcı ve derlemeyle ilgili bir sınırlama.
- [C++ projeleri](../../manual/cpp-projects.md): Windows'ta neler yüklenmeli ve hata iletileri ne anlama geliyor.

### Derleme, çalıştırma ve test etme {#build-run-and-test}

- [Derleme](../../manual/building.md): derleme komutları, yapılandırmalar, hatalar ve paketler.
- [Hatalar ve görevler](../../manual/problems.md): Hata Listesi ve Görev Listesi panelleri.
- [Hata ayıklama](debugging.md): kesme noktaları, adımlama, değişkenler ve başlatma profilleri.
- [Birim testi](../../manual/unit-testing.md): Birim Testleri paneliyle testleri bulun, çalıştırın ve hatalarını ayıklayın.
- [Web projeleri](../../manual/web-projects.md): ASP.NET Core projeleri oluşturun ve çalıştırın: Web API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK ve öykünücüler](../../manual/android.md): Android SDK Yöneticisi ve Cihaz Yöneticisi.
- [Android uygulamaları](../../manual/android-apps.md): bir Android uygulaması derleyin ve komut satırından veya Hata Ayıkla ile öykünücüde çalıştırın.
- [iOS uygulamaları](../../manual/ios-apps.md): bir iOS uygulaması derleyin ve komut satırından veya Hata Ayıkla ile simülatörde çalıştırın.
- [Program yayımlama](../../manual/publishing.md): bir disk görüntüsü, paket, Android uygulaması veya web sunucusu için klasör oluşturun.
- [Bütünleştirilmiş kodu kaynağı olmadan okuma](../../manual/assemblies.md): bir .dll veya .exe dosyasını, C# dosyalarından oluşan salt okunur bir proje olarak açın.
- [OpenDevelop'u ILSpy yerine kullanma](../../manual/ilspy.md): arama, Çözümle, meta veriler, IL, karşılaştırma ve PDB dosyaları.

### Diğer araçlar {#other-tools}

- [Git](../../manual/git.md): değişen dosyaları ve satırları görün, commit edin, karşılaştırın ve geçmişi okuyun.
- [GitHub](../../manual/github.md): oturum açın, bir depoyu klonlayın ve açın.
- [Terminal](../../manual/terminal.md): IDE'nin içinde bir komut satırı.
- [C# ve F# Interactive](../../manual/interactive.md): kodu, proje olmadan, girdikçe çalıştırın.
- [Google Cloud](../../manual/google-cloud.md): Cloud Run hizmetlerini ve günlüklerini görün, `gcloud` ile Cloud Run'a dağıtın (önizleme eklentisi).
- [AWS Lambda](../../manual/aws-lambda.md): Lambda işlevlerini ve günlüklerini görün, `dotnet lambda` ile Lambda'ya dağıtın (önizleme eklentisi).
- [Azure Functions](../../manual/azure-functions.md): Core Tools ile Azure Functions projelerini yerel olarak oluşturun ve çalıştırın (önizleme eklentisi).

### Sorunları giderme {#fix-problems}

- [Sorun giderme](troubleshooting.md): derleme, tasarımcı, testler veya düzenleyici çalışmadığında yapılacaklar.

## Başvuru {#reference}

- [Proje türleri ve diller](../../manual/templates.md): Yeni Proje penceresi ve hangi şablonun hangi işe uygun olduğu.
- [Klavye kısayolları](../../manual/shortcuts.md): menülerin kısayolları tek bir yerde.
- [Seçenekler penceresi](../../manual/options.md): Araçlar > Seçenekler altındaki her sayfanın ne işe yaradığı ve bunları açıklayan sayfaların bağlantıları.
- [Başlangıç Sayfası ve Yardım menüsü](start-page.md): son çözümleri yeniden açma, Web bağlantıları ve Hakkında penceresi.

## Açıklamalar {#explanation}

- [.NET çalışma zamanı ve .NET SDK](../../manual/dotnet-sdks.md): IDE'yi hangi .NET çalıştırır, projelerinizi hangisi derler.
- [OpenDevelop bir klasöre güvenip güvenmediğinizi neden sorar](../../manual/workspace-trust.md): Kısıtlı Mod neleri engeller ve neden.
- [Kod renklerini nasıl alır](../../manual/coloring.md): dil bilgisi, dil hizmeti ve her birinin ayarları.

## Bir sayfa yazma {#write-a-page}

Bir sayfa eksik veya yanlışsa [CONTRIBUTING.md](../../CONTRIBUTING.md) dosyasına bakın.

## Yardım alma {#getting-help}

Sorularınızı, fikirlerinizi ve hata bildirimlerinizi [GitHub sorun kayıtları](https://github.com/lextudio/OpenDevelop/issues) olarak bekliyoruz. **Yardım > Hakkında** penceresinde gösterilen, kullandığınız sürümü ve işletim sisteminizi belirtin.

## Yazım kuralları {#conventions}

**Derle > Çözümü Derle** şu anlama gelir: **Derle** menüsünü açın ve **Çözümü Derle** komutunu seçin. **Araçlar > Seçenekler** seçenekler penceresini açar; ardından gelen adlar, o penceredeki kategori ve sayfadır.

Kısayollar Windows ve Linux için yazılmıştır. macOS'ta Ctrl yerine Command kullanılır; yani Ctrl+S aynı zamanda Command+S'dir. macOS bazı kısayolları kendisi için ayırır. Her kısayolu **Araçlar > Seçenekler > Genel > Klavye** sayfasında değiştirebilirsiniz.
