# Derleme

## Derleme komutları {#build-commands}

| Yapılacak iş | Komut | Kısayol |
|---|---|---|
| Değişenleri derleme | **Derle > Çözümü Derle** | Ctrl+Shift+B (macOS'ta Cmd+Shift+B) |
| Her şeyi yeniden derleme | **Derle > Çözümü Yeniden Derle** | Alt+F8 (macOS'ta Option+F8) |
| Derleme çıktısını silme | **Derle > Çözümü Temizle** | |
| Çalışan bir derlemeyi durdurma | **Derle > Derlemeyi İptal Et** | |

**Derlemeyi İptal Et**, `dotnet build` komutunu ve başlattığı her şeyi sonlandırır. Bu sayfa için komutu denemedim.

Bir proje seçiliyken **Derle** menüsünde yalnızca o projeye ait komutlar da vardır: Ctrl+B (macOS'ta Cmd+B) onu derler, Alt+F9 (macOS'ta Option+F9) yeniden derler.

Derleme, **Araçlar > Seçenekler > Genel > .NET SDK** altında seçili .NET SDK'nın MSBuild'ini kullanır. Bir proje bu SDK'nın desteklemediği bir .NET sürümünü hedefliyorsa başka birini seçin. Windows'ta bunun yerine Visual Studio'nun MSBuild'iyle derleyebilirsiniz; [Windows'ta Build Tools](installation.md#build-tools) bölümüne bakın.

## Yapılandırmalar {#configurations}

Bir çözümün normalde hata bulmak için en uygun olan Debug yapılandırması ve en iyileştirilmiş Release yapılandırması vardır. Birini **Derle > Yapılandırmayı Ayarla**, platformu **Derle > Platformu Ayarla** altından seçin. Onları eklemek veya değiştirmek için **Derle > Yapılandırmaları/Platformları Düzenle** komutunu seçin.

## Hatalar ve çıktı {#errors-and-output}

**Hata Listesi** paneli hataları, uyarıları ve iletileri listeler. Koda gitmek için bir girdiye çift tıklayın. **Çıktı** panelinde derlemenin tam metni bulunur; başka bir şey gösteriyorsa **Derleme** kategorisini seçin. Bir panel görünmüyorsa **Görünüm > Hata Listesi** veya **Görünüm > Çıktı** ile açın.

![Hata Listesi paneli Program.cs dosyasında bir hata gösteriyor](../../manual/images/error-list.png)

## Paketler {#packages}

**Proje > Paketleri Yönet**, NuGet paketlerini bulur, yükler, güncelleştirir ve kaldırır. Ayrıca hangi paketlerin kullanım dışı olduğunu veya bilinen güvenlik açıkları içerdiğini gösterir. **Proje > Paketleri Geri Yükle**, projenin zaten başvurduğu paketleri indirir; gerektiğinde derleme de bunu yapar.

Paketlerin nereden geldiği **Araçlar > Seçenekler > Paket Yönetimi > Paket kaynakları** altında ayarlanır. Adımlar için [NuGet paketleri](packages.md) sayfasına bakın.

## Derleme seçenekleri {#build-options}

**Araçlar > Seçenekler > Genel > Projeler ve Çözümler** şunları ayarlar:

- aynı anda kaç projenin derleneceği;
- derlemenin **Çıktı** paneline ne kadar ayrıntı yazacağı;
- bir program başlamadan önce neyin derleneceği;
- bir derlemenin ilk başarısız projeden sonra durup durmayacağı.

Bir çözümde OpenDevelop'un yükleyemediği projeler bulunabilir. Derlenmedikleri için derleme çıktısının sonunda adları belirtilir.

### Bir projenin seçenekleri {#project-options}

Tek bir projenin seçenekleri **Proje > Proje Seçenekleri** altındadır. Sayfalarından ikisi:

- **Compiling**, C# ve F# için: koşullu semboller ve iyileştirme gibi derleyici seçenekleri. F# için ayrıca kuyruk çağrıları, dil sürümü, null yapılabilir başvuru türleri ve diğer bayraklar.
- **Bütünleştirilmiş Kod Bilgisi**, C# için: başlık, şirket, telif hakkı, sürümler ve program dosyasının diğer ayrıntıları. Proje bu değerleri kaynak kodunda tutuyorsa sayfa bunu söyler ve hiçbir şeyi değiştirmez.

Bütün sayfalar, `Directory.Build.props` dosyasından gelenler dahil, derlemenin gerçekten kullandığı değerleri gösterir. Kaydetme yalnızca değiştirdiklerinizi yazar. Bu sayfaları henüz denemedim.

## Derleme başlamıyorsa {#if-a-build-does-not-start}

Kısıtlı Moddaki bir çözüm derlenemez. Klasörüne güvenmek istiyorsanız **Araçlar > Çalışma Alanı Güveni** komutunu seçin.
