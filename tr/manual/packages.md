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
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

Paket, bir sonraki derlemenizde geri yüklenir. **Proje > Paketleri Geri Yükle**, derlemeden bir projenin başvurduğu paketleri indirir. O zamana kadar **Yüklü** sekmesi paket için "Not restored yet" der.

**Paketleri Geri Yükle**, **Araçlar > Seçenekler > Genel > .NET SDK** altında seçtiğiniz SDK'yı kullanır. [Kısıtlı Modda](workspace-trust.md) çalışmaz. İkisini de macOS'ta denedim.

## Paket kaldırma veya güncelleştirme {#remove-or-update-a-package}

**Yüklü** sekmesi projenin paketlerini listeler. Bir paketi çıkarmak için satırında **Kaldır** düğmesine basın; satırı proje dosyasından kaldırılır. **Güncelleştirmeler** sekmesi daha yeni sürümü olan paketleri listeler. Testte boştu; bu yüzden güncelleştirme denenmedi.

Pencerede daha fazla sekme vardır: **Son kullanılanlar**, **Bağımlılıklar**, **Birleştir** ve **Merkezi paketler**. Bunlar denenmedi.

## Paket kaynakları {#package-sources}

Arama kutusunun üstündeki açılır liste aramanın nereye bakacağını seçer. Liste, **Araçlar > Seçenekler > Paket Yönetimi > Paket kaynakları** altındaki listedir. Önizleme sürümlerini görmek için **Ön Sürümleri Dahil Et**'i işaretleyin; bu denenmedi.

## İmza denetimi {#signatures}

NuGet, bir paketi yüklemeden önce imzasını denetler. Paket iyi olmasına rağmen bu denetim bilgisayarınızda başarısız olursa macOS ve Linux'ta kapatabilirsiniz: **Araçlar > Seçenekler > Paket Yönetimi > Genel** altında **NuGet paketlerinin imzalarını denetleme** seçeneğini işaretleyin. Denetim olmadan sahte veya değiştirilmiş bir paketi kimse fark etmez; bu yüzden gerekmedikçe açık bırakın. Windows'ta NuGet her zaman denetler. Bu seçeneği denemedim.

## Paket Yöneticisi Konsolu {#the-package-manager-console}

**Görünüm > Paket Yönetimi Konsolu**, **Terminal** panelinde projenin adıyla "Package Manager Console" adlı bir sekme açar. Açıldı ve boş bir istem gösterdi. Neleri kabul ettiği denenmedi.
