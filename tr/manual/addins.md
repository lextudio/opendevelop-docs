# Eklentiler

Eklentiler OpenDevelop'a tasarımcı veya dil gibi özellikler ekler. OpenDevelop birçoğuyla birlikte gelir. **Eklenti Yöneticisi** daha fazlasını yükler; onları güncelleştirip kaldırabilir de.

**Araçlar > Eklenti Yöneticisi** ile açın.

![Eklenti Yöneticisi](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Bir eklenti yayımlayın](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Listeler {#the-lists}

Yöneticide üç liste vardır:

- **Yüklü**, yüklediğiniz eklentileri gösterir. OpenDevelop ile birlikte gelenleri de görmek için **Önceden yüklenmiş eklentileri göster** seçeneğini işaretleyin.
- **Kullanılabilir**, yükleyebileceğiniz eklentileri gösterir.
- **Güncelleştirmeler**, sahip olduğunuz eklentilerin yeni sürümlerini gösterir.

Bir listeyi daraltmak için **Ara** kutusuna yazın.

## Eklenti yükleme {#install-an-addin}

**Kullanılabilir** içinde bir eklenti seçin ve **Yükle** düğmesine basın. Bir dosyadan eklenti yüklemek için **Arşivden yükle** komutunu seçin ve `.odaddin` veya `.addin` dosyasını belirleyin. Bir `.odaddin` dosyasını **Dosya > Aç > Dosya** ile açtığınızda OpenDevelop onu yüklemek isteyip istemediğinizi de sorar; bunu denemedim. Değişiklik OpenDevelop'u yeniden başlattıktan sonra geçerli olur. Bir eklenti **Devre dışı bırak** ile kapatılır ve **Kaldır** ile silinir.

## Eklentiler nereden gelir {#where-addins-come-from}

Yönetici, güvendiğiniz depoların GitHub'da yayınladığı eklentileri listeler. OpenDevelop 6.0 başlangıçta `lextudio/opendevelop-addins` deposuna güvenir. Diğerlerini `owner/repository` biçiminde **Araçlar > Seçenekler > Eklentiler > Güvenilen depolar** altından ekleyin. **Araçlar > Seçenekler > Eklentiler > Genel** altında güncelleştirmeleri otomatik denetleme seçeneği vardır.

Bir eklenti, OpenDevelop'un içinde bütün haklarınızla çalışır; bu yüzden sizin yapabileceğiniz her şeyi yapabilir. Yalnızca yazarlarını tanıdığınız depolara güvenin.

Sisteminizi desteklemeyen bir eklenti, yüklemek istediğinizde desteklenen sistemleri adlandıran bir iletiyle reddedilir.

## opendevelop-addins deposundaki eklentiler {#addins-from-the-opendevelop-addins-repository}

`lextudio/opendevelop-addins` deposu; HTTP istemcisi, profil oluşturucu, kod kapsamı, C++ projeleri ve İş Akışı Tasarımcısı gibi OpenDevelop paketiyle gelmeyen eklentileri yayımlar. Bunlar OpenDevelop ile gelen eklentilerden daha az kararlıdır ve daha az destek alır. [Ek eklentiler (önizleme)](extra-addins.md) sayfası onları ve denendiklerinde neler görüldüğünü listeler.

## Kendi eklentinizi yazın {#write-your-own}

[Genişletilebilirlik kılavuzuna](../extensibility/README.md) bakın.
