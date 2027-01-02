# PowerShell

PowerShell eklentisi, PowerShell betikleri için tamamlama, denetimler, biçimlendirme, yardım, çalıştırma ve hata ayıklama ekler.

> **Yeni ve önizleme.** Eklenti, [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) deposunun `v6.0.2` yayınının bir parçasıdır ve OpenDevelop 6.0.0 ve sonrasıyla çalışır. [Ek eklentiler](extra-addins.md) sayfasında anlatıldığı gibi **Eklenti Yöneticisi**'nden yükleyin.

## Gerekenler {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 veya daha yenisi (`pwsh`). Eklenti, tamamlama ve denetimleri sağlayan PowerShell Editor Services'i içerir. `pwsh`, OpenDevelop'un bulamadığı bir yere yüklüyse onu **Araçlar > Seçenekler > PowerShell** içinde seçin.

## Betik yazma {#write-a-script}

Bir `.ps1`, `.psm1` veya `.psd1` dosyası açın. Tamamlama, gezinme ve PSScriptAnalyzer bulguları **Hata Listesi**'nde sunulur. Düzenleyicinin sağ tıklama menüsünde ayrıca **Show PowerShell Help** ve **Expand PowerShell Aliases** vardır.

**Format Document**, **Araçlar > Seçenekler > PowerShell** içindeki stili ve seçenekleri izler. Aynı sayfada betiklerinizin bağımsız değişkenleri ve PSScriptAnalyzer'ın ayar dosyası bulunur.

## Çalıştırma ve hata ayıklama {#run-and-debug}

- **Hata Ayıklama > Run PowerShell Script** betiği terminalde çalıştırır.
- **F8** seçili satırları çalıştırır.
- **Hata Ayıklama > Debug PowerShell Script** betikte hata ayıklar. Betik terminaldeki bir PowerShell konsolunda çalışır; duraklatıldığında burada komut yazabilirsiniz.

## Pester testleri {#pester-tests}

`*.Tests.ps1` adlı bir dosyada **Run Pester Tests**, imlecin bulunduğu `Describe`, `Context` veya `It` bloğunu ya da tüm dosyayı çalıştırır. **Debug Pester Tests** aynısını hata ayıklayıcıda yapar. İkisi de Pester 5 veya daha yenisini gerektirir.

## Neler denendi {#what-was-tried}

Geliştiriciler eklentiyi Ubuntu'da (ARM64) OpenDevelop 6.0.2'ye Eklenti Yöneticisi ile yükledi ve PowerShell yüklüyken bir `.ps1` dosyasında tamamlamayı gördü. Bu yayında hata ayıklama ve Pester testleri denenmedi. Bu eklentiyi ben denemedim.
