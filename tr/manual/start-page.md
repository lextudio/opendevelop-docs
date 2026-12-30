# Başlangıç Sayfası ve Yardım menüsü

OpenDevelop, açılacak bir çözüm veya dosya olmadan başladığında **Başlangıç Sayfası** açılır. Daha önce açtığınız çözümleri listeler. **Yardım** menüsünde projenin web sayfalarına bağlantılar, güncelleştirme denetimi ve Hakkında penceresi bulunur.

Bu bölümler Windows'ta ve macOS'ta (Apple silicon) 6.0.0'ın test sürümleriyle denendi.

## Başlangıç Sayfası {#the-start-page}

![Dört son çözümle Başlangıç Sayfası](../../manual/images/start-page.png)

Sayfa, belge alanında şu bölümleri olan bir sekmedir:

- Logoyu, ürün adını, **The .NET Workbench** sözcüklerini ve sağda sürümü gösteren bir başlık şeridi.
- **Proje Seç** kutusu. Son çözümlerinizi listeler. Her girdi adı, son değişikliğin tarihini ve yolu gösterir. Artık diskte olmayan çözümler gösterilmez.
- Listenin altındaki **Çözüm Aç**, **Yeni Çözüm** ve **GitHub deposu aç...** düğmeleri. [GitHub](../../manual/github.md) hesabınızla oturum açtıysanız adınız bunların yanındadır.
- **Öğrenin** bölümü. Tamamlamadığınız ilk [adım adım kılavuzları](walkthroughs.md), pencerede yer olduğu kadar gösterir. Adımlarını **Adım adım kılavuzlar** panelinde açmak için birini, listenin tamamı için **Tüm kılavuzlar** seçeneğini belirleyin. **Gizle** bölümü kaldırır. Geri getirmek için **Yardım > Adım adım kılavuzlar** komutunu seçin ve panelin altındaki **Başlangıç sayfasında göster** seçeneğini işaretleyin.
- En altta telif hakkı bildirimi ve OpenDevelop'un MIT Lisansı ile lisanslandığını belirten ifade.

### Sayfayı yeniden açma {#open-the-page-again}

**Görünüm > Başlangıç sayfasını göster** komutunu seçin. Sayfa, başlangıçta yalnızca başka bir şey yüklenmediğinde açılır. Program koduna göre, komut satırında verdiğiniz bir çözüm veya dosya yüklenmiş sayılır ve o durumda Başlangıç Sayfası gösterilmez; bunu denemedim. Sayfayı kapatan bir ayar bulamadım.

### Son çözümlerden birini açma {#open-a-recent-solution}

Çözümün adına tıklayın veya girdisini seçip Enter tuşuna basın. Çözüm açılır ve Başlangıç Sayfası kendiliğinden kapanır. Klasöre henüz güvenmediyseniz OpenDevelop önce [yazarlarına güvenip güvenmediğinizi](../../manual/workspace-trust.md) sorar.

Bir girdiye sağ tıklamak, iki komutlu bir menü açar:

- **Explorer'da klasör içeriğini aç** çözümün klasörünü sisteminizin dosya yöneticisinde gösterir.
- **Son projeler listesinden kaldır** girdiyi listeden çıkarır. Çözümün dosyaları kalır.

### Denenmeyenler {#not-tried}

**Explorer'da klasör içeriğini aç** komutu, GitHub'da oturum açtıktan sonraki sayfa ve Linux'taki sayfa.

## Yardım menüsü {#the-help-menu}

Menüde şu girdiler bulunur:

| Girdi | Ne yapar |
|---|---|
| Yardım içeriği (F1) | Hiçbir şeyin açık olmadığı testte soluktu. Başka bir durumda denenmedi. |
| Yardım Konuları (Alt+F1) | Menü tanımına göre tarayıcınızda `https://github.com/lextudio/OpenDevelop/blob/master/README.md` adresini açar. Tıklamadım. |
| Adım adım kılavuzlar | Bütün [adım adım kılavuzların](walkthroughs.md) bulunduğu paneli açar. |
| Web | Bir bağlantı listesi; aşağıya bakın. |
| Güncelleştirmeleri Denetle… | Daha yeni bir sürüm arar. [Yükleme](installation.md#updates) sayfasına bakın. |
| Hakkında… | Hakkında penceresini açar. |

OpenDevelop'un kendi yardım görüntüleyicisi yoktur: **Yardım Konuları** girdisi bir web sayfası açar.

### Web alt menüsü {#the-web-submenu}

Bağlantılar şunlardır: GitHub'da OpenDevelop, Belgeler, İndirmeler, Sorun Bildir, Katkıda Bulun, Üçüncü Taraf Bildirimleri ve OpenDevelop'a Sponsor Ol; ardından OpenDevelop'un temel aldığı projeler: AvalonEdit, AvalonDock, ILSpy, LibreWPF ve SharpDbg. Girdiler ve web adresleri menü tanımından alınmıştır. Bunları açmadım.

### Hakkında penceresi {#the-about-window}

**Yardım > Hakkında…** komutu **OpenDevelop Hakkında** penceresini açar. Penceredeki **Hakkında** sekmesi OpenDevelop'un ne olduğunu açıklar; sürümü, .NET sürümünü, işletim sistemini, kültürü, işlemin 32 mi yoksa 64 bit mi olduğunu ve kullanılan belleği listeler. **Sürüm Bilgisi** sekmesi açılmadı. Pencere, sekmelerin altında sürümü ve telif hakkını gösterir. Bir sorun bildirirken bu penceredeki bilgileri aktarın; [Sorun giderme](troubleshooting.md) sayfasına bakın.
