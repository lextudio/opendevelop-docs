# Pencereler, paneller ve düzenler

IDE penceresi, düzenleyicinin çevresindeki **panellerden** oluşur. Projeler paneli, Özellikler paneli ve Çıktı paneli birer paneldir. **Düzen**, bunların bir yerleşimidir.

Bu sayfanın bazı kısımları OpenDevelop'un kaynağını okumaktan gelir ve IDE'de denenmedi. Bu kısımlar bunu söyler.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [OpenDevelop'u tanıyın](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Paneli gösterme ve gizleme {#show-and-hide-a-pad}

**Görünüm** menüsü panelleri listeler: Araçlar, Ana Hat, Hatalar, Görev Listesi, Çıktı, Özellikler (F4), Projeler, Paket Yönetimi Konsolu ve WPF Tasarımcısı Küçük Resim Görünümü. Altındaki **Araçlar** öğesinde daha fazlası vardır: Arama Sonuçları, Yer İşaretleri, Tanım Görünümü, Birim Testleri ve XPath Sorgusu. **Hata Ayıkla** öğesi hata ayıklama panellerini içerir: Kesme Noktaları, Çağrı Yığını, Konsol, Yüklü modüller, Yerel Değişkenler, İş Parçacıkları ve İzleme. **Terminal**, [C# Interactive ve F# Interactive](interactive.md) de Görünüm menüsündedir.

Açık olmayan bir panel pencerede görünmez. Göstermek için Görünüm menüsündeki öğesini seçin. Bir panelin başlık çubuğundaki kapatma düğmesi onu yeniden gizler. Gizlediğiniz bir panel, alttaki Terminal gibi, yine kendi tarafında açılır. Yeni bir pencerede Ana Hat paneli sol tarafta, Arama Sonuçları, Yer İşaretleri ve Tanım Görünümü panelleri altta gizlidir.

Kaynaktan okunduğuna göre bir panelin başlık çubuğunda üç düğme vardır:

- Ok; Float, Detach to window, Dock, Auto hide ve Hide komutlarını içeren bir menü açar. Tam adları ekranda denetleyin.
- Raptiye otomatik gizlemeyi açıp kapatır. Kendiliğinden gizlenen bir panel pencerenin kenarına daralır.
- Çarpı işareti paneli kapatır.

Bir paneli pencerenin başka bir tarafına sürükleyin veya serbest bırakın. Yerleştirme kitaplığı bunu destekler ve OpenDevelop'ta hiçbir şey onu kapatmaz; denenmedi. Tek bir paneli sıfırlayan komut yoktur.

macOS ve Linux'ta bir paneli veya belgeyi sürükleyip kayan bir pencereye de çıkarabilir, o pencereyi tek sekmesinden taşıyabilir ve başka bir kayan pencerenin içine de olmak üzere yeniden yerleştirebilirsiniz. Linux'ta Wayland ile bir program, pencerelerinin nerede olacağını seçemez. Bu yüzden kayan bir panel, sistemin seçtiği bir yerde yeniden açılır; boyutu, yerleştirilmesi ve otomatik gizlenmesi korunur.

Bir grubun veya pencerenin son sekmesini kapattığınızda, daha önce kullandığınız belge etkin olur; böylece **Pencere** menüsünün komutları kullanılabilir kalır.

## Düzenler {#layouts}

Düzen, panellerin bir adla kaydedilmiş yerleşimidir. Düzenler OpenDevelop 6.0'ın **Pencere** menüsündedir:

| Menü öğesi | Ne yapar |
|---|---|
| **Pencere Düzenini Kaydet...** | Mevcut yerleşimi yazdığınız bir adla kaydeder. |
| **Pencere Düzenini Uygula** | Bir alt menü. **Varsayılan düzen**, **Kaynak koda dönüştürücü düzeni** ve **Yalnızca belgeler** öğelerini, ardından kaydettiğiniz düzenleri listeler. |
| **Pencere Düzenlerini Yönet...** | Kaydettiğiniz düzenler için bir pencere açar. |
| **Pencere Düzenini Sıfırla** | Standart yerleşime döner. |

6.0.1'den itibaren, **Yalnızca belgeler** veya kayıtlı bir düzenden sonra kendi yerleşiminizi geri almak için işaretli düzeni yeniden seçin. Bu arada panellerde yaptığınız değişiklikler kaybolur.

**Varsayılan düzen** yazan eski araç çubuğu listesi ve **Düzenleri Düzenle** penceresiyle **&lt;Edit&gt;** girdisi bu sürümde yoktur.

Bu adımlar macOS'ta 6.0.0'ın bir test sürümüyle, menü öğelerinin pencereleri olmadan yaptığını yapan IDE otomasyonu aracılığıyla denendi. **Pencere Düzenini Kaydet...**, **Pencere Düzenlerini Yönet...** veya **Pencere Düzenini Uygula** alt menüsünü fareyle açmadım; alt menüdeki adlar otomasyonun menü listesinden gelir:

- Projeler, Özellikler ve Görev Listesi panelleri açıkken düzeni `Mine` adıyla kaydettim. Sonra her paneli gizledim. Pencere yalnızca araç çubuklarını ve düzenleyici alanını gösterdi. `Mine` düzenini uygulamak üç paneli oldukları yere geri getirdi.
- **Yalnızca belgeler** her paneli aynı biçimde gizledi.
- Bir düzeni yeniden adlandırmak ve silmek çalıştı ve kayıtlı liste buna uydu. Var olmayan bir adı uygulamak başarısızlık bildirdi ve hiçbir şeyi değiştirmedi.
- **Pencere Düzenini Sıfırla**, Varsayılan düzendeki gibi Projeler, Birim Testleri ve Araçlar sekmelerini sola, Özellikler panelini sağa geri koydu ve Görev Listesi'ni altta tuttu. Açık olan Görev Listesi paneli açık kaldı.

Aynı sürümden daha fazlası:

- Kaydettiğim bir düzen, IDE'yi kapatıp aynı ayarlar klasörüyle yeniden başlattıktan sonra da listedeydi ve uygulanması başarılı oldu.
- **Kaynak koda dönüştürücü düzeni**'ne geçmek Projeler, Araç Kutusu ve Birim Testleri sekmelerini sola, Ara panelini düzenleyicinin üstüne, Özellikler ve Sohbet sekmelerini sağa ve Çözümle, Hata Listesi, Çıktı ve Görev Listesi panellerini alta koydu.
- Küçük bir konsol programında bir kesme noktasına kadar hata ayıkladım. Oturum sırasında etkin düzenin adı Debug idi; oturumu durdurduktan sonra yeniden Default oldu.

Denemediklerim: **Pencere Düzenini Kaydet...** ve **Pencere Düzenlerini Yönet...** pencerelerini fareyle açmak. Bu komutları IDE otomasyonundan çalıştırdığımda hiçbir pencere görünmedi; bu yüzden neye benzediklerini göremedim. Menülerin kendisi, test aracımın tıklayamadığı açılır pencerelerdir.

## Tam ekran {#full-screen}

**Görünüm > Tam Ekran**, pencerenin çerçevesiz biçimde tüm birincil ekranı kaplamasını sağlar. Çıkmak için yeniden seçin. Kısayolu yoktur. Bu kaynaktan gelir; macOS'ta nasıl göründüğü denetlenmedi.

## Düzenlerin saklandığı yer {#where-layouts-are-stored}

Kaydedilen düzenler, ayarlar klasörünün `layouts/saved` klasöründeki dosyalardır. `Index.xml` adlı bir dosya onları listeler ve her düzen `27bb7569974c484eadfeae97ace0019a.xml` gibi üretilmiş bir ada sahip bir dosyadır. Yerleşik yerleşim `layouts/Default.xml` dosyasıdır.

| Sistem | Ayarlar klasörü |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

Dosyalara yalnızca macOS'taki bir test çalıştırmasının ayarlar klasöründe baktım; Windows ve Linux klasörleri kaynaktan gelir. `-configdir:<folder>` başlatma seçeneği tüm ayarlar klasörünü taşır.
