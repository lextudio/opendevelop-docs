# NuGet paketleri

NuGet paketi, bir projeye eklediğiniz bir kitaplıktır. OpenDevelop paketleri **Paketleri Yönet** penceresinde ekler, güncelleştirir ve kaldırır ve sonucu proje dosyasına yazar.

Bu adımlar macOS'ta bir Windows Forms projesi ve nuget.org paket kaynağıyla denendi.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Bir NuGet paketi kullanın](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Paket ekleme {#add-a-package}

1. **Projeler** panelinde projeyi seçin.
2. **Proje > Paketleri Yönet...** komutunu seçin. Pencere **Kullanılabilir** sekmesi ve popüler paketler listesiyle açılır.
3. Arama kutusuna bir ad yazıp Enter tuşuna basın veya listeden bir paket seçin. Sağdaki bölme seçili paketin yazar, sürüm, lisans ve bağımlılıklar gibi ayrıntılarını gösterir.
4. Paketin satırında **Ekle** düğmesine basın.

![Kullanılabilir sekmesiyle Paketleri Yönet penceresi](../../manual/images/manage-packages.png)

OpenDevelop proje dosyasına bir satır ekler, örneğin:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

Paket, bir sonraki derlemenizde geri yüklenir. **Proje > Paketleri Geri Yükle**, derlemeden bir projenin başvurduğu paketleri indirir. O zamana kadar **Yüklü** sekmesi paket için "Not restored yet" der.

**Paketleri Geri Yükle**, **Araçlar > Seçenekler > Genel > .NET SDK** altında seçtiğiniz SDK'yı kullanır. [Kısıtlı Modda](workspace-trust.md) çalışmaz. İkisini de macOS'ta denedim.

## Paket kaldırma veya güncelleştirme {#remove-or-update-a-package}

**Yüklü** sekmesi projenin paketlerini listeler. Bir paketi çıkarmak için satırında **Kaldır** düğmesine basın; satırı proje dosyasından kaldırılır. **Güncelleştirmeler** sekmesi daha yeni sürümü olan paketleri listeler. Testte boştu; bu yüzden güncelleştirme denenmedi.

Pencerede daha fazla sekme vardır: **Son kullanılanlar**, **Bağımlılıklar**, **Birleştir** ve **Merkezi paketler**. Bunlar denenmedi.

## Tüm çözümün paketleri {#solution-packages}

6.0.1'den başlayarak **Paketleri Yönet** tüm projelerde birlikte de çalışır. **Projeler** panelinde çözümü seçin, sağ tıklayın ve **Paketleri Yönet...** komutunu seçin. SDK stilindeki projelerde çalışır. Tek projeli bir çözüm o proje sayılır.

- **Yüklü** sekmesinde her paket için, bir projenin kullandığı en yüksek sürümle bir satır bulunur. Ayrıntılar projeleri ve sürümlerini listeler.
- **Güncelleştirmeler**, tek bir proje bile geride kaldığında paketi listeler. **Tümünü Güncelleştir**, geride kalan tüm projeleri güncelleştirir.
- Bir satırdaki **Yönet**, her biri bir onay kutusuyla projeleri listeler. **Yüklü** ve **Kullanılabilir** sekmelerinde işaret, projede paketin bulunduğu anlamına gelir: paketi yüklemek için işaretleyin, kaldırmak için işareti kaldırın. Pakete sahip olan bir proje sürümünü korur. Sürümü değiştirmek için **Güncelleştirmeler** veya **Birleştir** sekmesini kullanın. **Güncelleştirmeler** sekmesinde yalnızca daha eski sürümü olan projeleri işaretleyebilirsiniz.

Çözümünüz sürümlerini `Directory.Packages.props` dosyasında tutuyorsa güncelleştirme ortak sürümü değiştirir. Bu sürüm, işaretlemediğiniz projeler için de geçerli olur ve bu projeler bir sonraki derlemelerinde geri yüklenir. `VersionOverride` kullanan bir proje yalnızca kendi sürümünü değiştirir. Bu sürümler paket yöneticisinde, **Projeler** panelinde ve **Özellikler** panelinde de görünür.

Tek bir paket için birden çok `PackageReference` girdisi bulunan bir proje (örneğin her hedef çerçeve için bir tane) güncelleştirilmez. İleti, proje dosyasını düzenlemenizi söyler. `packages.config` burada desteklenmez.

## Bir işlem çalışırken {#package-operations}

6.0.1'den başlayarak pencerenin altındaki satır ne olduğunu söyler; üstünde bir ilerleme çubuğu bulunur. Satır, her değişikliği ve sıra numarasını belirtir; örneğin **Lib içinde Serilog, 4.4.2 sürümüne güncelleştiriliyor (2 / 4)**. Önce tüm projeler değiştirilir, ardından birlikte geri yüklenir. Geri yükleme sırasında satır, geçen süreyi ve çıktının son satırını gösterir.

Durdurmak için satırın yanındaki **İptal** düğmesine veya Escape tuşuna basın. O ana kadar geri yüklenenler kalır, gerisi eski durumuna döner. Pencereyi kapatmak işlemi iptal etmez.

Bir proje geri yüklenemezse, Visual Studio'da olduğu gibi dosyası önceki durumuna döner. Diğer projeler değiştirilmiş olarak kalır. `Directory.Packages.props` dosyasında, başarısız olan projenin kullandığı sürümler tüm projeler için eski değerlerine döner. OpenDevelop başka değişiklikler içeren bir dosyanın üzerine yazmaz ve ileti bunu belirtir.

## Paket kaynakları {#package-sources}

Arama kutusunun üstündeki açılır liste aramanın nereye bakacağını seçer. Liste, **Araçlar > Seçenekler > Paket Yönetimi > Paket kaynakları** altındaki listedir. Önizleme sürümlerini görmek için **Ön Sürümleri Dahil Et**'i işaretleyin; bu denenmedi.

## İmza denetimi {#signatures}

NuGet, bir paketi yüklemeden önce imzasını denetler. Paket iyi olmasına rağmen bu denetim bilgisayarınızda başarısız olursa macOS ve Linux'ta kapatabilirsiniz: **Araçlar > Seçenekler > Paket Yönetimi > Genel** altında **NuGet paketlerinin imzalarını denetleme** seçeneğini işaretleyin. Denetim olmadan sahte veya değiştirilmiş bir paketi kimse fark etmez; bu yüzden gerekmedikçe açık bırakın. Windows'ta NuGet her zaman denetler. Bu seçeneği denemedim.

## Paket Yöneticisi Konsolu {#the-package-manager-console}

**Görünüm > Paket Yönetimi Konsolu**, **Terminal** panelinde projenin adıyla "Package Manager Console" adlı bir sekme açar. Açıldı ve boş bir istem gösterdi. Neleri kabul ettiği denenmedi.
