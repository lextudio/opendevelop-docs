# Google Cloud

Google Cloud eklentisi, Google Cloud komut satırı aracının (`gcloud`) durumunu gösterir, Cloud Run hizmetlerinizi ve günlüklerini listeler ve bir projeyi Cloud Run'a dağıtır. `gcloud` için bir ön uçtur: onu içermez ve asla parola veya belirteç istemez ya da saklamaz.

> **Yeni ve önizleme.** Eklenti, [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) deposunun `v6.0.2` yayınının bir parçasıdır ve OpenDevelop 6.0.0 ve sonrasıyla çalışır. [Ek eklentiler](extra-addins.md) sayfasında anlatıldığı gibi **Eklenti Yöneticisi**'nden yükleyin.

## Önce gerekenler {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). Eklenti `gcloud` komutunu `PATH` içinde ve olağan yükleme klasörlerinde arar.
- Hizmetleri listelemek veya dağıtmak için faturalandırması açık bir Google Cloud projesi. Cloud Run, kullanım ücretsiz kota içinde kalsa bile ücretli bir hizmettir.
- Dağıtım için o projede etkin **Cloud Run Admin API** ve güvenilen klasör olarak açtığınız bir proje.

## OpenDevelop'a gcloud'un yerini bildirin {#tell-opendevelop-where-gcloud-is}

`gcloud` eklentinin bakmadığı bir yerde yüklüyse **Araçlar > Seçenekler > Araçlar > Google Cloud** altında seçin. Sayfa otomatik aramanın ne bulduğunu gösterir. Onu kullanmak için kutuyu boş bırakın. Seçtiğiniz dosya tek başına kullanılır: yoksa Google Cloud penceresi başka bir `gcloud` kullanmak yerine bunu söyler.

## Hizmetlerinize bakın {#look-at-your-services}

OpenDevelop 6.0.2 ve daha eski sürümlerde pencere, ilk kez açtığınızda eski bir ipucu gösterebilir. OpenDevelop 6.0.3 bunu düzeltir.

1. **Araçlar > Google Cloud...** komutunu seçin. Pencere `gcloud` sürümünü, hesabı, projeyi, bölgeyi ve Application Default Credentials olup olmadığını gösterir.
2. Hesap yoksa **Sign In (gcloud)...** komutunu seçin. **Terminal** panelinde `gcloud auth login` çalıştırır ve `gcloud` istediği gibi tarayıcıda oturum açarsınız.
3. Liste projenin Cloud Run hizmetlerini gösterir. URL'sini, hazır olma durumunu ve en son sürümünü görmek için birini seçin; en son günlük satırlarını **Çıktı** penceresine yazdırmak için **Logs** veya **Copy URL** kullanın.

`gcloud` eksik izin veya etkin olmayan bir API gibi bir hata bildirdiğinde pencere iletisini altta gösterir.

## Bir projeyi dağıtma {#deploy-a-project}

**Projeler** panelinde bir proje seçin ve **Araçlar > Deploy to Cloud Run...** komutunu seçin. Eklenti bir hizmet adı ve bölge ister, tam `gcloud run deploy` komutunu gösterir ve siz onayladıktan sonra **Terminal** panelinde çalıştırır. Kimliği doğrulanmamış isteklere izin verilip verilmeyeceği gibi `gcloud`'un kendi sorularını orada yanıtlayın. Eklenti sonucu görmez: sonrasında Google Cloud penceresinde **Yenile**'yi seçin.

Cloud Run'ın sağladığı bağlantı noktasını dinleyen bir ASP.NET Core minimal API için **Cloud Run Web** proje şablonu da vardır.

## Neler denendi {#what-was-tried}

Pencere, hizmet listesi, günlükler ve hata satırı OpenDevelop 6.0'da macOS'ta, sabit yanıtlar veren sahte bir `gcloud` ile denendi. `gcloud` 596.0.0'ın gerçek çıktısının ayrıştırılması, bir projede oturum açmış gerçek bir `gcloud` ile denetlendi ve gerçek bir Cloud Run hizmeti listelenip günlükleri aynı komutlarla okundu. **Deploy to Cloud Run...** IDE'den Google Cloud'a karşı çalıştırılmadı. Windows ve Linux denenmedi.
