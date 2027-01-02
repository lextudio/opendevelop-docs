# Ek eklentiler (önizleme)

[lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) deposu OpenDevelop paketiyle gelmeyen eklentileri yayımlar. Gereksindiğinizde onları **Eklenti Yöneticisi**'nden yükleyin.

> **Daha az kararlı, daha az destek.** Bu eklentiler OpenDevelop ile gelen eklentilerden daha az kararlıdır. Daha az destek de alırlar. Eksik bölümler, çevrilmemiş etiketler ve her platformda çalışmayan özellikler bekleyin. Sorunları [OpenDevelop sorun kayıtlarında](https://github.com/lextudio/OpenDevelop/issues) bildirin.

## Yükleme {#install-them}

OpenDevelop 6.0, `lextudio/opendevelop-addins` deposuna hazır olarak güvenir. Eklentileri **Araçlar > Eklenti Yöneticisi** içinde **Kullanılabilir** altında listelenir. O deponun GitHub yayınlarından `.odaddin` dosyaları olarak gelirler.

1. **Araçlar > Eklenti Yöneticisi**'ni açın.
2. **Kullanılabilir** içinde bir eklenti seçin ve **Yükle** düğmesine basın. Onay iletişim kutusu çıkmaz.
3. OpenDevelop'u yeniden başlatın. Eklenti yeniden başlatmadan sonra yüklenir.

Yönetici deponun en yeni yayınını sunar. Hâlâ eski birini gösteriyorsa veya yeni bir eklentiyi göstermiyorsa **Yenile**'yi seçin: liste önceki bir ziyaretten gelebilir.

Güncel yayın `v6.0.2`'dir ve OpenDevelop 6.0.0 ve sonrasıyla çalışır. Dokuz eklenti ekler: Python, PowerShell, Firefox hata ayıklayıcısı, .NET MAUI tasarımcısı, Aspire, Azure Functions, AWS Lambda, Google Cloud ve Copilot CLI for Chat. Diğer eklentiler `v6.0.1`'deki ile aynıdır. [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) ve [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) yayın notları değişiklikleri ve bilinen sorunları listeler.

Sisteminizi desteklemeyen bir eklenti yüklenmez. macOS'ta **C++ Binding**, "Cpp Binding cannot be installed here: it supports only windows, and this is macos." gösterir. **File Type Registerer** da macOS'ta yüklenmez.

`v6.0.2`'nin 29 eklentisi birlikte yaklaşık 330 MB'lık bir indirmedir. Bunun 117 MB'ı Uno ve WinUI tasarımcısı, 87 MB'ı .NET MAUI tasarımcısı, 70 MB'ı ise Stride Game Studio'dur.

## Eklentiler {#the-addins}

macOS'ta (Apple silicon) OpenDevelop 6.0.1'e `v6.0.1` yayınının 14 eklentisini yükledim: Profil Oluşturucu, Kod Kapsamı, Container Manager, File Type Registerer, Stride Game Studio ve C++ Binding dışında hepsini. Hepsi yüklendi. Son sütunda `v6.0.1` yazan yerlerde bunu o sürümde gördüm. Geri kalanı daha önceki test derlemelerinden ve yayın adaylarından gelir; başka bir sistem belirtilmemişse macOS'tandır. Windows'ta geliştiriciler 6.0.0'ın geç bir test sürümünde Eklenti Yöneticisi ile `v6.0.0-rc12` yayınından üç eklenti yükledi: C++ Binding, Reporting ve Workflow Designer. Üçü de yüklendi. Diğerlerinin biraz daha eski derlemeleri de orada yüklendi. Ubuntu'da geliştiriciler Workflow Designer ve Code Coverage eklentilerini Eklenti Yöneticisi ile yükledi: Workflow Designer, yüzen bir pencerenin üzerinde açılan iletişim kutularıyla birlikte kullanıldı; Code Coverage ise yalnızca yüklendi.

| Eklenti | Ne yapar | Nerede bulunur | Ne görüldü |
|---|---|---|---|
| [Python](python.md) | Python için tamamlama, çalıştırma, hata ayıklama ve testler | Bir `.py` dosyası açın | Renkler ve ty ile ilgili ileti |
| [PowerShell](powershell.md) | Betiklerde tamamlama, çalıştırma ve hata ayıklama | Bir `.ps1` dosyası açın | Tamamlama çalışıyor |
| [Firefox hata ayıklayıcısı](web-projects.md#debug-in-firefox) | Firefox'ta sayfalarda hata ayıklar | `firefox` türünde bir `launch.json` yapılandırması | Bir klasör için sunuluyor |
| [.NET MAUI tasarımcısı](maui-designer.md) | MAUI sayfaları tasarlar | Bir MAUI `.xaml` dosyası açın | Eksiklerle çalışıyor |
| [Copilot CLI for Chat](chat.md#github-copilot) | Sohbet'e GitHub Copilot'u ekler | **Görünüm > Sohbet** | Aracı olarak listeleniyor |
| HTTP Client | `.http` dosyalarından istek gönderir | **Araçlar > HTTP Client** | Çalışıyor |
| Resource Editor | `.resx` dosyalarını düzenler | Bir `.resx` dosyası açın | Çalışıyor |
| Normal İfade Araç Seti | Normal ifadeleri sınar | **Araçlar > Normal İfade Araç Seti** | Çalışıyor |
| [Hex Editor](#hex-editor) | İkili dosyaları onaltılık gösterir | **Projeler**'deki bir dosyada **Birlikte Aç...** | Çalışıyor |
| [İş Akışı Tasarımcısı](#workflow-designer-and-mewui-designer) | Windows Workflow Foundation (CoreWF) etkinliklerini tasarlar | Bir iş akışı `.xaml` dosyası açın | Çalışıyor |
| MewUI Designer | Aprillz.MewUI pencerelerini tasarlar | Bir `.mxaml` dosyası açın | Çalışıyor |
| [GTK Designer](#gtk-designer) | GTK 4 için pencere tasarlar | GTK 4 için bir `.ui` dosyası açın | Windows'ta çalışıyor; `v6.0.1` macOS'ta da |
| [Uno ve WinUI tasarımcısı](#uno-and-winui-designer) | Uno Platform ve WinUI için XAML tasarlar | Böyle bir projenin bir `.xaml` dosyasını açın | `v6.0.1`'de yeni |
| Sınıf Diyagramı | Bir projenin türlerini çizer | Projenin bağlam menüsünde **Sınıf Diyagramı** | Eksiklerle çalışıyor |
| Profil Oluşturucu | CPU ve ayırma profilleri kaydeder | **Analiz > Profil Oluşturucu** | Eksiklerle çalışıyor |
| Kod Kapsamı | Testlerin hangi kodu çalıştırdığını gösterir | **Analiz > Test > Tüm testleri kod kapsamıyla çalıştır** | Eksiklerle çalışıyor |
| Container Manager | Kapsayıcıları ve görüntüleri listeler | **Görünüm > Kapsayıcılar** | Kısmen |
| [Google Cloud](google-cloud.md) | `gcloud`, Cloud Run hizmetleri ve günlüklerini gösterir ve Cloud Run'a dağıtır | **Araçlar > Google Cloud...** | Açılıyor |
| [AWS Lambda](aws-lambda.md) | `aws`, Lambda işlevleri ve günlüklerini gösterir ve Lambda'ya dağıtır | **Araçlar > AWS Lambda...** | Açılıyor |
| [Azure Functions](azure-functions.md) | Azure Functions projelerini yerel olarak oluşturur ve çalıştırır | **Araçlar > Azure Functions...** | Açılıyor |
| [Aspire](aspire.md) | Aspire uygulamaları oluşturur, AppHost'u çalıştırır ve hata ayıklayıcıyı ekler | **Araçlar > Aspire...** | Eksiklerle çalışıyor |
| Veritabanı Gezgini | Veritabanı bağlantılarına göz atar | **Görünüm > Veritabanı Gezgini** | Panel açılıyor |
| Code Quality | Bütünleştirilmiş kodların bağımlılık matrislerini gösterir | **Analiz > Kod Kalitesini Çözümle** | Açılıyor |
| Icon Editor | `.ico` dosyalarını düzenler | Bir `.ico` dosyası açın | Windows'ta çalışıyor; `v6.0.1` macOS'ta da bir simge gösteriyor |
| AddIn Scout | Yüklü AddIn ağacına göz atar | **Araçlar > AddIn Scout** | `v6.0.1`'de çalışıyor |
| File Type Registerer | OpenDevelop dosya türlerini kaydeder | **Araçlar > Seçenekler > Genel > Dosya Türü İlişkilendirmeleri** | Yalnızca Windows |
| [Reporting](#report-designer) | Rapor tasarlar | Bir `.srd` dosyası açın | Windows'ta eksiklerle çalışıyor; `v6.0.1` macOS'ta bir tanesini açıyor |
| [Stride Game Studio](#stride-game-studio) | Stride varlık ve sahne düzenleyicilerini barındırır | Bir Stride oyununun `.sdpkg` dosyasını açın | Eksiklerle çalışıyor |
| [C++ Binding](cpp-projects.md) | C++ projelerini açar ve derler | Bir `.vcxproj` dosyası açın | Windows'ta eksiklerle çalışıyor. Yalnızca Windows |

`v6.0.2`'de yeni olan dokuz eklentinin dokuzunu da geliştiriciler Ubuntu'da (ARM64) OpenDevelop 6.0.2'ye Eklenti Yöneticisi ile yükledi. Hepsi listelendi ve yüklendi. Son sütun orada ne görüldüğünü söyler. Eklentilerin sayfaları daha fazlasını anlatır.

## Eklentiye göre notlar {#notes-per-addin}

### HTTP Client {#http-client}

`.http` dosyalarında sözdizimi renklendirme vardır. İmleci bir isteğe getirin ve **Araçlar > HTTP Client > Send HTTP Request** komutunu veya sağ tıklama menüsündeki aynı komutu seçin. Yanıt; durum satırı, üst bilgiler ve gövdeyle yeni bir belgede açılır.

Bu eklentinin bütün komutları **Araçlar > HTTP Client** içindedir.

Bu, bir ASP.NET Core projesiyle iyi çalışır. `webapi` şablonu, `GET {{Api_HostAddress}}/weatherforecast/` isteğiyle `Api.http` oluşturur:

1. Projeyi **Projeyi Hata Ayıklayıcı Olmadan Çalıştır** ile çalıştırın. Çıktı penceresi `Now listening on: http://localhost:5104` gibi adresi gösterir. `Api.http` dosyasının başındaki `@Api_HostAddress` aynı adrese sahiptir.
2. İmleci `GET` satırına getirin ve gönderin. Yanıt `HTTP/1.1 200 OK` ve JSON hava tahminini gösterir.

Yanıt belgesi değiştirilmemiş olarak açılır; bu yüzden **Tümünü Kaydet** ve derlemeler onu kaydetmenizi istemez.

Başarısız olan bir istek, "Request failed: Connection refused (127.0.0.1:18766)" gibi nedeni içeren bir hata penceresi gösterir. Kapatmak için **Devam**'ı seçin.

### Resource Editor {#resource-editor}

Her kaynağın **Name**, **Type**, **Content** ve **Comment** bilgilerini bir **Filtre** kutusuyla gösterir.

### Hex Editor {#hex-editor}

İkili bir dosya metin düzenleyicide açılır. Onu onaltılık görmek için **Projeler** panelinde sağ tıklayın, **Birlikte Aç...** ve ardından **Hex editor** seçin.

Onaltılık düzenleyici, satırda 16 bayt olmak üzere `0`'dan `F`'ye sütun etiketleriyle uzaklığı, baytları ve metni gösterir. Düzenleyici dar olduğunda yatay bir kaydırma çubuğu baytları ve metni kaydırır, uzaklık sütunu yerinde kalır.

Metin sütunu her bayt için bir karakter gösterir: yazdırılabilir ASCII karakterleri olduğu gibi, diğer her bayt için bir nokta.

Baytları seçmek için iki sütundan birinde üzerlerinden sürükleyin. Seçim o sütunda vurgulanır, diğerinde çerçevelenir. Bir bayta tıklamak imleci üzerine koyar ve noktalı bir kutu diğer sütunda aynı baytı işaretler. İkisi de görünüm kaydırıldığında çalışır. Bayt kopyalama denenmedi.

### Workflow Designer ve MewUI Designer {#workflow-designer-and-mewui-designer}

İkisi de yan yana bir **Tasarım** ve kaynak görünümü ile bir araç kutusuyla açılır.

- **Workflow Designer:** Şablonlarından birinden bir iş akışı oluşturun veya içinde bir iş akışı olan bir `.xaml` dosyası açın. Bir konsol projesinde `v6.0.1`'in araç kutusu 43 etkinlik listeler ve durum satırı iş akışındaki etkinlik sayısını bildirir.
- **MewUI Designer:** önizleme pencereyi çizer.

macOS'ta `v6.0.1` ile bir konsol projesine şablondan bir iş akışı ekledim, bir **WriteLine** etkinliği ekledim ve onu sonuna kadar çalıştırdım. Bir `.mxaml` dosyası da açtım.

**Bir iş akışında hata bulma.** Bir etkinliği seçin ve tasarımın üstündeki **Breakpoint** düğmesini (Ctrl+E, B), ardından **Çalıştır**'ı seçin. Yanındaki düğmeler devam eder:

| Düğme | Ne yapar | Tuşlar |
|---|---|---|
| **Devam** | Sonraki kesme noktasına kadar çalışır | Ctrl+E, D |
| **Step** | İç içe olan dahil sonraki etkinliğe gider | Ctrl+E, S |
| **Üzerinden Adımla** | Aynı düzeydeki sonraki etkinliğe gider ve içtekileri durmadan çalıştırır | |
| **Dışına Adımla** | Bunun çevresindeki etkinlikten çıkılana kadar çalışır | |

Kesme noktası etkinliği çalışmadan önce durdurur ve iş akışını değiştirdiğinizde etkinlikle birlikte kalır. Bir akış çizelgesinin bağlı olmayan adımları da gösterilir. Geliştiriciler Windows'ta `v6.0.0-rc12` yayınıyla bir kesme noktasını ve **Üzerinden Adımla**'yı denedi. Diğer düğmeler ve bu paragrafın geri kalanı yayının notlarını ve kaynağı izler.

Tasarım görünümü, çalıştırmanın durduğu etkinliği gösterir.

İş akışını çalıştıran motor, Andrei Oros'un [Rehosted Workflow Designer](/tr/openavalon/showcase#rehosted-workflow-designer) projesinden gelir.

### GTK Designer {#gtk-designer}

GTK 4 için yapılmış `.ui` dosyalarına bir **Tasarım** sekmesi ekler. GTK 3 dosyaları yalnızca metin düzenleyicisinde açılır. GTK 4'ün bilgisayarınızda yüklü olması gerekir.

Tasarımcıda yeniden adlandırdığınız bir nesne kodda da yeni adı alır ve **Geri Al** ikisini de geri alır. Geliştiriciler Windows'ta tasarımcıyla bir pencere açtı. Ben denemedim.

Bir denetimi bir kutu kapsayıcının içinde sürüklerken, bir çizgi nereye yerleşeceğini gösterir. Bunun için OpenDevelop 6.0.1 gerekir.

### Uno ve WinUI tasarımcısı {#uno-and-winui-designer}

Windows, macOS ve Linux'ta Uno Platform projeleri ve Windows'ta WinUI projeleri için Hot Reload'lu XAML tasarımcısıdır. XAML'ini açmadan önce projeyi derleyin. Bir WinUI projesinin önizlemesi her zaman açık temalıdır. **Araçlar > Seçenekler** altında, varsayılan olan Surface ana bilgisayarını koruyun: Microsoft WinUI ana bilgisayarı eklentinin parçası değildir. Bu eklentiyi yükledim ama onunla bir proje açmadım.

### Rapor tasarımcısı {#report-designer}

**Reporting** eklentisi, `.srd` dosyaları olan raporları tasarlar. Boş bir tane oluşturmak için **Dosya > Yeni > Dosya** komutunu seçin ve `report` arayın. Bir raporun üç sekmesi vardır: tasarım, **XmlView** içinde XML'i ve **WpfPreview** içinde bir önizleme.

Fareyle çalışırsınız:

- **Öğe ekleme:** **Araç Kutusu** panelinden bir bölüme sürükleyin veya orada seçip çizin. `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` ve `Image` vardır.
- **Değiştirme:** başka bir bölüme de olmak üzere taşıyın veya tutamaçlarını sürükleyin. Birkaç öğeyi seçmek için çevrelerine bir çerçeve çizin. **Özellikler** paneli ortak özelliklerini gösterir.
- **Diğer komutlar:** **Kes**, **Kopyala**, **Yapıştır**, **Sil** ve **Kodu Göster** için bir öğeye sağ tıklayın. Bölümün boş bir yerinde yalnızca **Yapıştır** bulunur. Bölümlerin kendisi silinemez.

SharpDevelop 4'ten bir rapor, kaydettiğinizde bu tasarımcının bilmediği şeyleri korur.

**Gruplar ve sıralama**, **Özellikler** içinde veya bir iletişim kutusunda düzenlenir. Önizleme, veritabanınızdaki verileri değil örnek satırları gösterir ve PDF'ye dışa aktarır.

Beklediğiniz gibi çalışmayabilecekler:

- Sayfa alt bilgisindeki `sum()`, SharpDevelop 4'teki gibi sayfanın satırlarını değil, raporun tüm satırlarını toplar.
- 200 karakterden uzun metni olan bir öğe silinemeyebilir.
- Tasarım odaktayken tuşlarıyla **Dosya > Aç** (Ctrl+O) hiçbir şey yapmaz. Önce başka bir panele tıklayın.

macOS'ta `v6.0.1` ile şablondan oluşturulmuş bir raporu tasarımcıda açtım. Düzenlemedim.

Geri kalanını geliştiriciler Windows'ta kendi OpenDevelop ve eklenti derlemeleriyle denedi. `v6.0.0-rc12` yayınıyla bir öğeyi taşıdılar, raporu kaydettiler ve sağ tıklama menüsünü açtılar. Listenin son iki maddesi bu yayınla görüldü.

### Stride Game Studio {#stride-game-studio}

OpenDevelop geliştiricileri macOS'ta `v6.0.0-rc9` yayınıyla sahneler açtı. Aynı anda yalnızca bir Stride oyunu açık olabilir.

Stride'ın daha eski bir sürümüyle yapılmış bir oyun, örneğin 4.3'ten 4.4'e, yükseltme gerektirir. OpenDevelop önce sorar ve nelerin değiştiğini listeler:

- **Atla** hiçbir şeyi değiştirmez. Oyun açılmaz.
- **Upgrade** projeyi değiştirir ve oyunu açar. Özgün proje dosyası, oyunun yanında zamanlı bir `.stride-backup-` klasöründe tutulur.

Yükseltme varlıkları bozabilir; bu yüzden öncesinde oyunu commit edin veya kopyalayın. **Atla**'dan sonra OpenDevelop'u yeniden başlatın: `v6.0.0-rc9` yayınında, iletinin dosyayı kapatıp yeniden açabileceğinizi söylemesine rağmen o zamana kadar hiçbir Stride oyunu açılmaz.

İki yanıtı da varlıksız küçük bir oyunla, Apple silicon işlemcili macOS'ta OpenDevelop 6.0.0'ın bir test sürümünde denedim.

### Sınıf Diyagramı {#class-diagram}

**Projeler** panelinde bir projenin bağlam menüsünden **Sınıf Diyagramı**'nı seçin. `<project>.cd` dosyasını oluşturur ve projenin türlerini çizer. Durum satırı türleri ve ilişkilerini sayar.

Bir `record` türünün birincil oluşturucusunda bildirdiği özellikler gösterilmez. Yalnızca record gövdesindeki özellikler görünür.

### Profil Oluşturucu {#profiler}

**Analiz > Profil Oluşturucu > Geçerli Projenin Profilini Oluştur (CPU)** başlangıç projesini başlatır ve "Collecting samples..." yazan küçük bir pencere gösterir. Programı kullanın, ardından **Durdur ve Raporu Göster**'i seçin. Rapor, zaman çizelgesi ve **Çağrı Ağacı** ile `cpu.nettrace` olarak açılır. Dosyaları çözümün `.od/profiling` klasöründe tutulur.

Bir ASP.NET Core projesinde çağrı ağacının çoğu web uygulaması değil `dotnet run` işlemiydi (`Microsoft.DotNet.Cli...`). Profil oluşturucu bir konsol veya masaüstü projesiyle denenmedi.

### Kod Kapsamı {#code-coverage}

**Analiz > Test > Tüm testleri kod kapsamıyla çalıştır** testleri derler, AltCover ile çalıştırır ve **Kod Kapsamı** panelini açar.

`xunit` şablonundan yapılmış bir xUnit projesinde panel test çerçevesinin bütünleştirilmiş kodlarını (`xunit.core`, `Microsoft.TestPlatform...`) listeledi ve hiçbir kodlarının ziyaret edildiğini bildirmedi. Şablonda sınanan bir proje yoktur. Ayrı bir sınanan projenin kapsamı denenmedi.

### Container Manager {#container-manager}

**Kapsayıcılar** paneli Apple'ın `container` komut satırı aracını buldu ve sürümünü ve "1 containers (1 running), 8 images" gibi bir sayım gösterdi. Listenin kendisi boş kaldı. **Araçlar > Container Manager...** denenmedi.

Eklenti Dockerfile dosyalarını da renklendirir. [Dockerfile vurgulama ve kod tamamlama](dockerfile.md) sayfasına bakın.

**Kapsayıcıda bir .NET projesinde hata ayıklama.** Bunu denemedim. Proje .NET 10 veya daha yenisini hedeflemelidir.

- Bir projenin bağlam menüsündeki **Add Container Launch Profile**, `"commandName": "Docker"` içeren bir başlatma profili yazar. Bu profille F5 projede yeni bir Linux kapsayıcısında hata ayıklar, Ctrl+F5 orada çalıştırır. Program bittiğinde kapsayıcı kaldırılır.
- Kapsayıcılar listesindeki **Attach Debugger**, hata ayıklayıcıyı çalışan bir kapsayıcıdaki bir .NET programına bağlar.
- C# [Çalışırken Yeniden Yükleme](debugging.md#change-code-while-it-runs) bir kapsayıcıda çalışır. F5 ile fazladan bir şey gerekmez. **Attach Debugger** ile kapsayıcının `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug` ile başlatılmış olması ve projenin çıktı klasöründeki aynı derlemeyi çalıştırması gerekir. Aksi halde **Hata Ayıklama** çıktısında "No Hot Reload:" ile başlayan ve nedeni veren bir satır bulunur; bu olmadan da hata ayıklayabilirsiniz.
- Bir projeyi açtıktan hemen sonra başvuruları hâlâ yükleniyor olur. OpenDevelop o zaman değişikliği birazdan yeniden uygulamanızı isteyebilir.

Çalışırken Yeniden Yükleme, Apple silicon işlemcili macOS'ta Apple'ın `container` aracında bir .NET 10 konsol uygulamasıyla sınandı. Web projeleri, Docker, Podman, Windows ve Linux sınanmadı.

### Veritabanı Gezgini {#database-explorer-and-chat}

Panel **Bağlantı ekle...** ve bir **Veritabanları** düğümü gösterir. Geliştiriciler Linux ve macOS'ta SQLite'a bir bağlantı kurdu. Ben hiç denemedim.

[Sohbet](chat.md), OpenDevelop'un bir parçasıdır ve yüklediğiniz bir eklenti değildir.

### Code Quality {#code-quality}

**Code Quality Analyzer**'ı bir **Bağımlılık Matrisi** sekmesi, **Bütünleştirilmiş Kod Ekle** ve **Geçerli Projenin Bütünleştirilmiş Kodunu Ekle** düğmeleri ve "Please select an assembly" ile açar. Bütünleştirilmiş kod yükleme denenmedi.

### Normal İfade Araç Seti {#regular-expressions-toolkit}

Belge sekmesi olarak açılır. **Regex** içine bir desen, alttaki kutuya biraz metin yazın, ardından **Bul**'u seçin. Eşleşmeler **Değer**, **İndeks**, **Son**, **Uzunluk** ve **Gruplar** ile listelenir. Yalnızca **Bul** denendi.

### AddIn Scout {#addin-scout}

Sekme, solda eklentilerin ve yollarının listesi, sağda ayrıntılarla açılır.

### Icon Editor {#addins-that-did-not-work}

Bir simgenin resimlerini bütün boyutlarda ve renk derinliklerinde gösterir. Geliştiriciler Windows'ta denedi, ben de macOS'ta `v6.0.1` ile bir simge açtım.

### StyleCop kuralları {#stylecop}

Kodu StyleCop ile denetleyen Source Analysis eklentisi artık yayınlanmıyor. Sizde varsa **Eklenti Yöneticisi**'nde kaldırın. Gerekli değildir: C# projenize `StyleCop.Analyzers` [NuGet paketini ekleyin](packages.md#add-a-package). Derlediğinizde derleyici kuralları SA1300 gibi numaralarla uyarı olarak bildirir. Paketin 1.2.0-beta.556 sürümünü macOS'ta küçük bir konsol projesi ve `dotnet build` ile, IDE'de değil, denedim.

## Eklenti kaldırma {#remove-an-addin}

**Yüklü** içinde seçin ve **Kaldır** veya **Devre dışı bırak**'ı seçin, ardından yeniden başlatın. [Eklentiler](addins.md) sayfasına bakın.
