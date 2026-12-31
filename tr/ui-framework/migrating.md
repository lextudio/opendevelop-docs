# WPF veya Windows Forms programını taşıma

Pek çok program için [OpenAvalon](openavalon.md)'a taşıma, proje dosyasında tek satırdır. Bu sayfa bunu OpenDevelop'ta iki küçük örnekle yapar. Resimler macOS'tandır.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Bir WPF veya Windows Forms programını her sistemde çalıştırın](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Başlamadan önce {#before-you-start}

- OpenDevelop 6.0.0 veya daha yenisini kullanın.
- Geri dönebilmek için çalışmanızı commit edin.
- Proje dosyası SDK stilinde olmalıdır: ilk satırı bir `Sdk` adlandırır. Önce Windows'ta [eski projeyi dönüştürün](../manual/projects.md#sdk-style).
- Proje .NET 10 veya .NET 11'i hedeflemelidir. .NET Framework'ü veya daha eski bir .NET'i hedefliyorsa önce Windows'ta yükseltin ve hâlâ çalıştığını denetleyin.
- [Daha fazla çalışma gerektirenler](#what-needs-more-work) bölümündeki kısımlara bakın.

## WPF {#wpf}

Örnek, metin kutusu, kaydırıcı ve veri bağlamalı bir pencere olan [TipCalculator](../../ui-framework/samples/TipCalculator) örneğidir.

### 1. Projeyi açın {#1-open-the-project}

**Dosya > Aç > Proje/Çözüm** komutunu seçin ve `TipCalculator.csproj` dosyasını seçin. macOS ve Linux'ta `MainWindow.xaml` tasarım görünümü, Microsoft WPF projesini gösteremeyeceğini söyler:

![Tasarım görünümü projenin yalnızca Windows'ta çalışan Microsoft WPF kullandığını söylüyor](../../ui-framework/images/wpf-before.png)

**Derle > Çözümü Derle** de orada başarısız olur. **Hata Listesi** paneli, Windows'u hedefleyen bir projenin bu işletim sisteminde derlenemeyeceğini söyler. Windows'ta ikisi de çalışır.

### 2. SDK'yı değiştirin {#2-change-the-sdk}

**Projeler** panelinde projeye sağ tıklayın ve **Proje Dosyasını Düzenle**'yi seçin. İlk satırı değiştirin, başka hiçbir şeyi değil:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Dosyayı kaydedin. OpenDevelop projeyi yeniden yükler.

![Yeni ilk satırlı proje dosyası ve altında son derlemenin hataları](../../ui-framework/images/wpf-project-file.png)

Hedef çerçeve `net10.0-windows` olarak kalır ve `UseWPF` da kalır. Program yine her sistemde çalışır.

### 3. Derleyin ve pencereye bakın {#3-build-and-look-at-the-window}

**Derle > Çözümü Derle** komutunu seçin. İlk derleme OpenAvalon'u indirir. `MainWindow.xaml` tasarım görünümü ardından pencereyi gösterir ve altındaki satır OpenAvalon'u adlandırır:

![Tasarım görünümü bahşiş hesaplayıcısının penceresini gösteriyor](../../ui-framework/images/wpf-after.png)

### 4. Çalıştırın {#4-run-it}

**Hata Ayıkla > Hata Ayıklayıcı Olmadan Çalıştır** komutunu seçin. XAML ve C# dosyaları hâlâ eskisiyle aynıdır.

## Windows Forms {#windows-forms}

Örnek, metin kutusu, düğme ve listesi olan bir form olan [Notes](../../ui-framework/samples/Notes) örneğidir. Adımlar aynıdır ve satır da aynıdır:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` ve hedef çerçeve olduğu gibi kalır.

Derlemeden sonra tasarım görünümü formu gösterir:

![Tasarım görünümü not programının formunu gösteriyor](../../ui-framework/images/winforms-after.png)

## Birkaç projeli çözümler {#solutions-with-several-projects}

Sürümü bir kez, çözümün klasöründeki bir `global.json` dosyasına yazın:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Projeler ardından sürümsüz `Sdk="OpenAvalon.Sdk"` kullanır. Zaten bir `global.json` dosyanız varsa ona `msbuild-sdks` bölümünü ekleyin. WPF veya Windows Forms kullanan her projeyi değiştirin. İkisini de kullanmayan projeler olduğu gibi kalır.

## Düzenleyici hâlâ hata gösteriyorsa {#if-the-editor-still-shows-errors}

Çözümü derleyin. Düzenleyici, bir derleme paketleri indirip eksik kodu oluşturana kadar yeni SDK'nın türlerini ve diğer adları hata olarak işaretleyebilir.

## Daha fazla çalışma gerektirenler {#what-needs-more-work}

Derlenen bir program bitmiş değildir. Bu kısımlar Windows'a bağlıdır; bu yüzden tek tek bakın:

| Programınız şunu kullanıyorsa | Ne beklenmeli |
|---|---|
| `DllImport` ile Windows işlevleri, pencere tanıtıcıları (`HWND`) veya COM | macOS ve Linux'ta yoktur. Değiştirin veya yalnızca Windows'ta çağırın. |
| `D3DImage`, Direct3D veya bir pencere içinde yerel denetimler | Taşınabilir değil. Bir yedek planlayın. |
| WPF programında yazdırma | macOS ve Linux'ta CUPS kullanır. Kendi belgelerinizle sınayın. |
| Windows Forms programında yazdırma | Yalnızca Windows'ta çalışır. 12.0.0-preview.225'ten itibaren baskı önizleme macOS ve Linux'ta da açılır, ancak **Print** düğmesi orada başarısız olur. |
| `NotifyIcon`, bildirim alanındaki bir simge | Program macOS ve Linux'ta çalışır, ancak orada simge görünmez. Bir pencereyi açmanın veya kapatmanın tek yolu yapmayın. |
| Örneğin bir pencereyi resim olarak kaydetmek için `RenderTargetBitmap` | macOS'ta küçük bir programda çalıştı. Diğer sistemlerde sınayın. |
| Ekran okuyucular ve diğer erişilebilirlik araçları | Windows ve macOS'ta kısmi, Linux'ta henüz hiç yok. |
| Başka şirketlerin kitaplıkları | Pek çoğu değişiklik olmadan çalışır. Özellikle Windows'u kendisi çağırıyorsa her birini sınayın. |
| Dosya yolları | `Path.Combine` kullanın. Çoğu Linux sisteminde dosya adları büyük/küçük harfe duyarlıdır. |

[OpenAvalon'un sundukları](openavalon.md#what-openavalon-provides) her kısmın durumunu gösterir.

Ardından programı desteklemek istediğiniz her sistemde sınayın.

Bir şey Microsoft'un sürümüyle çalışıp burada çalışmıyorsa lütfen onu gösteren küçük bir programla [bir issue açın](README.md#getting-help).

İki örneği de Apple silicon işlemcili macOS'ta 6.0.0'ın bir test sürümünde IDE'nin otomasyonu aracılığıyla denedim: .NET 11 ile derlendiler, tasarımcıda açıldılar ve başladılar. .NET 10 ile derlendiler ve başladılar. Bu 12.0.0-preview.220 ileydi. 12.0.0-preview.242 ile onları yalnızca derledim. Windows ve Linux'u denemedim.
