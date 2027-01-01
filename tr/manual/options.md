# Seçenekler penceresi

**Araçlar > Seçenekler**, OpenDevelop ayarlarının penceresini açar. Soldaki ağaç, kategorilere ayrılmış sayfaları listeler ve seçtiğiniz sayfa sağda gösterilir. Bu el kitabında **Araçlar > Seçenekler > Metin Düzenleyicisi > Genel** şu demektir: pencereyi açın, **Metin Düzenleyicisi**'ni, ardından **Genel**'i seçin.

Hangi sayfaları gördüğünüz sisteminize ve sahip olduğunuz [eklentilere](addins.md) bağlıdır. Örneğin **macOS Window** yalnızca macOS'ta vardır.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [OpenDevelop'u tanıyın](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Genel {#general}

| Sayfa | Ne ayarlar |
|---|---|
| **Arabirim Dili** | Menülerin ve pencerelerin dili. 6.0.1'den itibaren her dil listede kendi adıyla yer alır. 6.0.2 sürümünden itibaren [menü satırındaki bir düğme](installation.md#language-of-the-ide) aynı seçimi sunar. |
| **Görünüm** | Görsel stil, durum çubuğu ve araç çubukları ile belge sekmelerinin yeri. |
| **IDE Teması** | Pencerelerin açık, koyu veya mavi teması. [Yazı tipleri, renkler ve temalar](appearance.md) sayfasına bakın. |
| **Klavye** | Kısayollar ve 6.0.1'den itibaren tuş şeması. [Klavye kısayolları](shortcuts.md) sayfasına bakın. |
| **Projeler ve Çözümler** | Projelerin nasıl derlendiği. [Derleme](building.md#build-options) sayfasına bakın. |
| **.NET SDK** | Projelerinizi derleyen, hatalarını ayıklayan ve sınayan SDK. [OpenDevelop'u yükleme](installation.md#choose-the-net-sdk) sayfasına bakın. |
| **Yükle/Kaydet** | Kullanıcı verilerinin yüklenmesi, IDE dışında yapılan değişikliklerin algılanması, varsayılan dosya kodlaması ve silinen dosyaların [geri dönüşüm kutusuna](projects.md#delete) gidip gitmeyeceği. |
| **Çıktı Penceresi** | **Çıktı** panelinin biçimi, sözcük kaydırması ve yazı tipi. |
| **Görev Listesi** | **Görev Listesi** panelinin topladığı açıklama etiketleri. |
| **Güncelleştirmeler** | Yeni sürümlerin denetlenmesi. [OpenDevelop'u yükleme](installation.md#updates) sayfasına bakın. |

Yeni bir **Arabirim Dili**, yeniden başlatmadan menü çubuğuna, panel başlıklarına, durum çubuğuna, bütünleştirilmiş kod tarayıcısına ve **Sohbet** paneline uygulanır. macOS'ta İngilizce, Basitleştirilmiş Çince ve Japonca arasında geçiş yaptım. Durum çubuğunda zaten gösterilen Kısıtlı Mod iletisi ve **Birim Testleri** panelindeki toplam gibi birkaç metin yeniden başlatana kadar eski dili korur.

**macOS Window** ve **Terminal**, [Yazı tipleri, renkler ve temalar](appearance.md) sayfasında anlatılır. Kategoride **Önizleme Özellikleri** de vardır.

## Kodlama {#coding}

**Kod Üretimi**, **Standart Üst Bilgileri Düzenle** ve **Kod Şablonları**. Şablonlar [Kod düzenleme](editor.md#code-templates) sayfasında anlatılır.

## Metin Düzenleyicisi {#text-editor}

**Kod Tamamlama**, **Genel**, **İşaretçiler ve Cetveller** ve **Davranış** [Kod düzenleme](editor.md#display-options) sayfasında anlatılır. **Söz Dizimi Teması** ve **Vurgulama** [Yazı tipleri, renkler ve temalar](appearance.md) sayfasında anlatılır. Kategoride **Yazı Tipleri ve Renkler**, **XML Seçenekleri**, **XML Şemaları** ve **WPF Düzenleyicisi** de vardır.

## Araçlar {#tools}

**iOS İmzalama**, **Android İmzalama** ve **Windows İmzalama** takımlarınızı, anahtarlarınızı ve sertifikalarınızı tutar. [Program yayımlama](publishing.md#signing) ve [iOS uygulaması imzalama](ios-apps.md#sign-the-app) sayfalarına bakın.

**Harici Araçlar**, OpenDevelop'tan başlattığınız programları listeler. **Hizmet Başvuruları**, hizmet başvurusu oluşturan aracın yolunu ayarlar. **Birim Testleri**, [Birim Testleri panelinin](unit-testing.md) seçeneklerini içerir.

## Paket Yönetimi {#package-management}

**Genel** ve **Paket kaynakları**. [Derleme](building.md#packages) sayfasına bakın.

## Eklentiler {#addins}

**Genel** ve **Güvenilen depolar**. [Eklentiler](addins.md) sayfasına bakın.

## Hata Ayıklama {#debugging}

**Genel**, her kaydettiğinizde Çalışırken Yeniden Yükleme değişikliklerini uygulayabilir; [Hata ayıklama](debugging.md#change-code-while-it-runs) sayfasına bakın. Kategoride **Semboller** de vardır.

## Tasarımcılar ve sürüm denetimi {#designers-and-version-control}

**Windows Forms Tasarımcısı**'nda **Genel**, **Izgara Seçenekleri** ve **Yerelleştirme Modeli** sayfaları vardır. **Tasarımcı yüzeyi** WPF tasarımcısının, **Git AddIn** ise Git komutlarının seçeneklerini içerir. [Görsel tasarımcılar](designers.md) ve [Git](git.md) sayfalarına bakın.
