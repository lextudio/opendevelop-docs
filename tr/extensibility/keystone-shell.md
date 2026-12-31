# Keystone Shell: OpenDevelop ana uygulaması üzerine kurulu ürünler {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell, OpenDevelop'u bağımsız ürünlere bölen bir deneydir. Bir ürün; kendi adı ve simgesiyle OpenDevelop penceresi ve eklenti yükleyicisi, IDE'nin yalnızca gereksindiği parçaları ve bir veya birkaç eklentidir. Visual Studio'nun yalıtılmış kabuğunda da aynı fikir vardı. "Keystone Shell", Keystone'un kendisi gibi bir kod adıdır.

Bu sayfa nasıl çalıştığını ve neden böyle olduğunu açıklar. Bir ürünün nasıl derleneceğini söylemez, çünkü bunun için henüz bir SDK yoktur.

::: warning Durum
Standart bir taslaktır ve 6.x boyunca deneyseldir. Üç ürün vardır ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) ve [OpenProbe](../tools/openprobe.md)); onları yalnızca Apple silicon işlemcili macOS'ta yerel olarak derleyip denedim. İndirilebilecek bir şey yoktur, Windows ve Linux denenmedi.
:::

## Fikir {#the-idea}

OpenDevelop'un yaptığı işlerin bir kısmı, çevresinde bir IDE olmadan da yararlıdır: kapsayıcıları yönetmek, derlenmiş bir kitaplığı okumak, bir programın profilini oluşturmak. Her biri için ikinci bir uygulama yazmak yerine, işi yapan eklenti IDE'nin yüklediğiyle aynıdır. Ürün yalnızca bir ad, bir simge ve bir liste ekler.

Bundan dört kural çıkar:

- **Tek eklenti, iki ev.** Ürün hiçbir işlev kodu içermez. İşlevleri, IDE'ye de değiştirilmeden yüklenen eklentilerde bulunur ve bir eklenti hangi üründe çalıştığını asla sormaz. Bir yeteneğin orada olup olmadığını sorar.
- **Yalnızca Keystone.** Bir üründeki eklentiler yalnızca [Keystone API](concepts.md) kullanır. Eski eklenti sistemi ana uygulamanın iç yapısını açığa çıkarır ve onun üzerine kurulu bir standart bu yapıyı dondurur.
- **İsteğe bağlı parçalar.** Bir ürün, ana uygulamanın yalnızca listelediği pencerelerini gösterir. Sonraki bir ana uygulamanın eklediği bir parça, var olan ürünlerde kapalıdır; bu yüzden ana uygulamayı güncelleştirmek onlara asla menü eklemez.
- **Paylaşılan durum yok.** Bir ürünün kendi ayar klasörü, kendi tek örnek kimliği, kendi geçici klasörü ve kendi macOS paket tanımlayıcısı vardır. OpenDevelop'un ayarlarını hiç okumaz veya yazmaz; bu yüzden ikisi yan yana çalışabilir.

## Ürün nedir {#what-a-product-is}

Ürün, uygulamanın kök klasöründe `product.json` dosyası bulunan bir klasördür. Ana uygulama onu, açılış ekranı dahil her şeyden önce okur. Bu dosya olmadan ana uygulama OpenDevelop'tur.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` ters DNS biçiminde bir addır. Ayar klasörü, tek örnek kimliği ve paket tanımlayıcısı ondan türetilir; bu yüzden asla değişmez.
- `name`, `version`, `publisher` ve `icon` başlık çubuğunda, macOS menüsünde, ileti kutularında ve Hakkında kutusunda kullanılır. Yedek bir ad yoktur: adı olmayan bir ürün derlenmez.
- `extensions`, yüklenen eklentileri tam olarak listeler. Klasördeki diğer her şey yok sayılır.
- `workspace`, ürünün açabileceği en büyük çalışma alanıdır: `none`, `folder` veya `solution`. Ana uygulama henüz `solution` değerini kabul etmiyor.
- `updates` isteğe bağlıdır. O olmadan ürün hiç güncelleştirme denetlemez ve OpenDevelop'un akışını asla kullanmaz.

## Parçalar {#parts}

Parça, ana uygulamanın kendi pencerelerinin adlandırılmış bir bölümüdür. Ürün menü yollarını veya sınıf adlarını değil, parçaları adlandırır; böylece ana uygulama menülerini ve panellerini serbestçe taşıyabilir. İlk sürümde şunlar vardır:

| Parça | Ne ekler |
|---|---|
| (her zaman) | Pencere, durum çubuğu ve Dosya > Çıkış, Görünüm, Pencere ve Yardım > Hakkında menüleri |
| `options` | Araçlar > Seçenekler |
| `themes` | Tema seçimi. O olmadan ürün sistemi izler |
| `terminal` | Terminal paneli |
| `output` | Çıktı paneli |
| `editor` | Metin belgeleri ve Düzen, Biçim ve Arama menüleri |
| `folders` | Klasör Aç, Klasör Görünümü ve Çalışma Alanı Güveni. `editor` gerektirir |
| `decompiler` | ILSpy eklentisinin bütünleştirilmiş kod tarayıcısı ve kaynak koda dönüştürücüsü, ILSpy'ın kendi menü öğeleriyle. `editor` gerektirir |

`properties`, `errors`, `projects` ve `debugger` de standartta adlandırılmıştır, ancak ana uygulama bunları henüz gerçekleştirmiyor. Ana uygulamanın tanımadığı bir ad, başlatmayı bir iletiyle durdurur.

Öğesi olmayan bir menü gösterilmez. Listelenen bir eklentinin öğe eklediği bir menü, OpenProbe'daki Analiz gibi ürünün aksi halde sahip olmayacağı bir ana uygulama menüsü olsa bile gösterilir.

## Ana uygulama ne yükler {#what-the-host-loads}

Ana uygulama yalnızca listelenen parçaların arkasındaki eklentileri ve listelenen eklentileri yükler. Ana uygulamanın kendisine ait üç eklenti parçaya göre süzülür. Bir eklentinin ne eklediği kendi işidir.

Bir eklenti, ürünün dışarıda bıraktığı bir parçaya ait bir eklentiye bağımlı olabilir. Örneğin Profil Oluşturucu, **Profile Selected Tests** komutu için birim testi eklentisine bağımlıdır. Ana uygulama bu durumda eklentiyi o eklenti olmadan yükler ve ona yapılan başvuruları dışarıda bırakır. Buna feragat edilen bağımlılık denir. Eksik parçayı gerektiren komutların gizlenmesi gerekir.

## Bir parçayı istemek {#asking-for-a-part}

Bulunmayan bir parçayı kullanan eklenti, parçanın adını belirten bir `ExtensibilityUnavailableException` alır. Asla sessizce hiçbir şey olmaz. Bir parçası eksik olan üründe bir komutu gizlemek için etkinleştirme kısıtlamasını kullanın:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Ürünün dışarıda bıraktığı parçaları listeleyen `Shell.AbsentParts` bağlam değerini okur. IDE'de her parça vardır; bu yüzden komut eskisi gibi görünür. `ShellPart`, Visual Studio'nun genişletilebilirlik modelinde karşılığı olmayan, OpenDevelop'a özgü API'dir; bu yüzden deneyseldir ve `ODEXT003` tanılamasını taşır.

## Neden büyükler {#why-they-are-big}

Şimdiye kadar derlenen bir ürün açılmış olarak 180 ile 200 MB, paketlenmiş olarak yaklaşık 50 MB'tır. Bunun yaklaşık 24 MB'ı ürünün taşıdığı .NET çalışma zamanıdır. OpenDevelop'un kendisi 922 MB'tır.

| Uygulama | Parçalar | Açılmış | Paketlenmiş |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` ve Profil Oluşturucu | 180 MB | 48 MB |

Bunlar, ana uygulamanın hata ayıklama derlemesinden alınan macOS Apple silicon derlemeleridir. Kazancın çoğu hiç yüklenmeyen şeylerden gelir: .NET bir bütünleştirilmiş kodu yalnızca onu kullanan bir yöntem derlendiğinde yükler; bu yüzden projesi olmayan bir ana uygulama, hiçbir başlatma yolu bunlara dokunmadığı sürece Roslyn, MSBuild veya NuGet gerektirmez. Bir bütünleştirilmiş kodun içinden hiçbir şey kırpılmaz. Ana uygulama türleri bildirimlerden ve XAML'den adlarına göre bulur; bu yüzden IL bağlayıcısı ve Native AOT uygulanmaz.

## Yapılmayanlar {#what-is-not-done}

- Windows ve Linux. Paketleme betiği onlar için yazılmıştır ve orada çalıştırılmamıştır.
- Ürünler için bir SDK: derleme denetimleri, F5, paketleme ve uygunluk denetimi olan bir proje türü. Bugün bir ürün, OpenDevelop deposundaki bir betikle paketlenir.
- Standartta yalnızca adlandırılan parçalar.
- Hiçbir yayın bir ürün derlemiyor ve şema dondurulmadı. Üzerine ikinci, farklı bir ürün derlendikten sonra dondurulacak.

## Ayrıca bakın {#see-also}

- [Eklentiler nasıl çalışır](concepts.md)
- [Bağımsız araçlar](../tools/README.md): üç ürünün ne yaptığı.
- OpenDevelop deposundaki, yetkili metin olan [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) tasarım notu.
