# Birim testi

**Birim Testleri** paneli çözümünüzdeki testleri bulur, çalıştırır ve hangilerinin geçtiğini gösterir. Solda, **Projeler** panelinin yanındadır. Görünmüyorsa **Görünüm** menüsünden açın.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Kodunuzu test edin](walkthroughs/unit-tests.md).
<!-- /walkthroughs -->

## Microsoft.Testing.Platform kullanma {#microsoft-testing-platform}

Panel testleri, test projesinin kendisinde yerleşik olan test çalıştırıcısı [Microsoft.Testing.Platform](https://learn.microsoft.com/dotnet/core/testing/microsoft-testing-platform-intro) aracılığıyla çalıştırır. Eski VSTest çalıştırıcısı desteklenmez. Bunun proje şablonları için bir sonucu vardır: .NET 10 SDK'nın **xUnit Test Project**, **MSTest Test Project** ve **NUnit Test Project** şablonları VSTest projeleri oluşturur. Panel testlerini kaynaktan listeler, ancak çalıştıramaz ve bunu bu bölüme bir bağlantıyla söyler.

### Yeni proje {#a-new-project}

Daha yeni .NET SDK'larının şablonları, Yeni Proje penceresinde doğru çalıştırıcıyı bir seçenek olarak sunabilir; örneğin bir xUnit v3 seçeneği veya MSTest ve NUnit için bir test çalıştırıcısı seçeneği. Orada seçin. .NET 10 şablonlarında xUnit ve NUnit için böyle bir seçenek yoktur; bu yüzden projeyi oluşturduktan sonra proje dosyasını değiştirin.

### Mevcut bir VSTest projesi {#an-existing-vstest-project}

Proje dosyasını aşağıdaki gibi değiştirin ve üç durumda da `OutputType` değerini `Exe` yapın:

- **xUnit:** `xunit` yerine `xunit.v3` paketine başvurun ve `UseMicrosoftTestingPlatformRunner` değerini `true` yapın. `Microsoft.NET.Test.Sdk` ve `xunit.runner.visualstudio` başvurularını kaldırın.
- **MSTest:** `EnableMSTestRunner` değerini `true` yapın.
- **NUnit:** `EnableNUnitRunner` değerini `true` yapın.

Ardından çözümü derleyin. Panel projeyi derlemeden sonra algılar.

OpenDevelop 6.0.0 ve önceki sürümlerde panel, siz çözümü kapatıp yeniden açana kadar değişikliği görmez.

## Test çalıştırma {#run-tests}

![Başarılı bir çalıştırmadan sonra Birim Testleri paneli](../../manual/images/unit-tests.png)

Panel son derlemenin testlerini listelediğinden önce çözümü derleyin. Ardından **Analiz > Test** menüsünü kullanın:

| Yapmak istediğiniz | Komut |
|---|---|
| Çözümdeki her testi çalıştırma | **Analiz > Test > Tüm testleri çalıştır** |
| Bir projenin testlerini çalıştırma | **Analiz > Test > Geçerli projedeki testleri çalıştır** |
| Çalıştırmayı durdurma | **Analiz > Test > Testleri durdur** |

Aynı komutlar panelin araç çubuğundadır. Yalnızca bazı testleri çalıştırmak için panelde bir projeye, sınıfa veya teste sağ tıklayın ve **Testleri Çalıştır**'ı seçin.

Yeşil daire geçen, kırmızı daire başarısız olan bir testtir. Panelin altındaki satır bunları sayar. **Çıktı** panelinin **Birim Testleri** kategorisinde, her test için bir satır olacak şekilde çalıştırmanın metni bulunur.

## Testte hata ayıklama {#debug-a-test}

Panelde bir teste sağ tıklayın ve **Hata ayıklayıcı ile çalıştır**'ı seçin. Hata ayıklayıcı, bir programda olduğu gibi koyduğunuz kesme noktalarında ve bir onaylamanın başarısız olduğu test satırında durur. [Hata ayıklama](debugging.md) sayfasına bakın.

## Teste gitme {#go-to-a-test}

Kaynağını açmak için panelde bir teste sağ tıklayın ve **Tanıma git**'i seçin.

## Seçenekler {#options}

**Araçlar > Seçenekler > Araçlar > Birim Testleri** panelin seçeneklerini içerir.
