# Sorun giderme

Belirtiyi bulun, ardından bağlantıyı izleyin. Her girdi, OpenDevelop'un bugünkü hâlinde görülen bir durumu anlatır.

## Derleme başlamıyor veya hemen başarısız oluyor {#the-build-does-not-start-or-it-fails-at-once}

- **Çözüm Kısıtlı Moddadır.** OpenDevelop'un güvenmediği bir çözüm okunabilir ve düzenlenebilir, ancak derlenemez, çalıştırılamaz, test edilemez ve hataları ayıklanamaz. Klasörüne güvenmek için **Araçlar > Çalışma Alanı Güveni** komutunu seçin. [İlk projeniz](first-project.md#open-a-project-you-already-have) sayfasına bakın.
- **Proje daha yeni bir .NET gerektiriyor.** Derleme, **Araçlar > Seçenekler > Genel > .NET SDK** sayfasında seçili SDK'yı kullanır. Proje, bu SDK'nın desteklemediği bir .NET sürümünü hedefliyorsa başka bir SDK seçin veya bir klasördeki SDK için **Özel Yol Ekle** seçeneğini belirleyin. [OpenDevelop'u yükleme](installation.md#choose-the-net-sdk) ve [Derleme](building.md) sayfalarına bakın.
- **Proje dosyası eski türdedir.** OpenDevelop yalnızca SDK stilindeki projeleri destekler. [Eski bir projeyi tanıma ve dönüştürme](projects.md#sdk-style) bölümüne bakın.

## Derleme MSB3086 ve al.exe hatasıyla duruyor {#al-exe}

Windows'ta [Visual Studio MSBuild'i](installation.md#build-tools) ile, `Strings.de.resx` gibi ikinci bir dilde kaynakları olan proje `MSB3086: Task could not find al.exe` hatasıyla durabilir. `al.exe` aracı .NET Framework SDK araçlarındandır. OpenDevelop dışında MSBuild ile de aynısı olur. Şunlardan birini yapın:

- .NET Framework SDK araçlarını Visual Studio Installer ile kurun.
- Proje dosyasına şunu ekleyin. .NET SDK bu dosyaları `al.exe` olmadan kendisi yazar:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## İlk derleme uzun sürüyor {#the-first-build-takes-a-long-time}

Bir projenin ilk derlemesi NuGet paketlerini indirir; bu birkaç dakika sürebilir. OpenAvalon kullanan bir proje onu da indirir. Sonraki derlemeler hızlıdır. [Derleme](building.md#packages) sayfasına bakın.

## Düzenleyici, derlemede olmayan hataları işaretliyor {#the-editor-marks-errors-that-the-build-does-not-have}

Düzenleyici, ilk derlemeden önce henüz bulamadığı türleri ve diğer adları işaretleyebilir. Derleme paketleri indirir ve eksik kodu oluşturur; ardından işaretler kaybolur. Çözümü derleyin. [İlk OpenAvalon programınız](../ui-framework/first-program.md) sayfasına bakın.

## Tasarım görünümü boş veya çizemediğini söylüyor {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Hiç derlenmemiş bir programın gösterecek bir şeyi yoktur.** Önce çözümü derleyin. [Görsel tasarımcılar](designers.md) sayfasına bakın.
- **macOS'ta ve Linux'ta, Microsoft WPF kullanan bir program çizilemez.** Tasarım görünümü bunu bildirir. Projeyi OpenAvalon'a geçirin. [Bir WPF veya Windows Forms programını taşıma](../ui-framework/migrating.md) sayfasına bakın.
- **Proje, IDE'dekinden daha yeni bir OpenAvalon kullanıyor.** Tasarım görünümü bu durumda OpenDevelop'u güncelleştirmenizi ister. Programı derlemek ve çalıştırmak yine mümkündür. [Güncelleştirmeler](installation.md#updates) bölümüne bakın.
- **Bir Windows formu, denetimleri yerine kutular gösteriyor.** Yavaş bir bilgisayarda, OpenAvalon kullanan bir projede IDE başladıktan sonra açtığınız ilk form tel çerçeve olarak kalabilir. Tasarım, görüntüsü hazır olduğunda formu kendiliğinden çizer. Kodunuz bundan etkilenmez.

## Linux'ta bir ileti kutusu ekranda kalıyor {#message-box-stays}

X11'de, bir iletişim kutusunun üzerindeki ileti kutusu, **Tamam** seçildikten sonra da bir sonraki pencere açılana kadar görünür kalabilir. Artık bir işlevi yoktur ve hiçbir şey kaybolmaz. Bu, OpenDevelop 6.0.1'in bilinen bir sınırlamasıdır.

## Wayland kullanan Linux'ta pencereler titriyor veya siyah kalıyor {#wayland}

6.0.1'den başlayarak pencereler Wayland üzerinde yeni bir yöntemle gösterilir; bu yöntem yalnızca Mesa sürücüleriyle GNOME üzerinde test edilmiştir. Pencereler titriyorsa, siyah kalıyorsa veya güncellenmeyi bırakıyorsa OpenDevelop'u şu şekilde başlatın ve sürücünüzü ve masaüstü ortamınızı [bize bildirin](https://github.com/lextudio/OpenDevelop/issues):

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Wayland ile Hot Reload rozetindeki **Canlı Görsel Ağaç** düğmesi OpenDevelop'u öne getirmez. Penceresine kendiniz geçin.

## GNOME'da bir menü veya tuş tuhaf davranıyor {#gnome}

- Açık bir menü, masaüstüne tıklandıktan sonra da açık kalır. Kapatmak için Escape tuşuna basın.
- GNOME, Ctrl+Alt+F10 kısayolunu kendisi kullanır. **İmlece Kadar Çalıştırmaya Zorla** için **Araçlar > Seçenekler > Genel > Klavye** altında başka bir tuş seçin.

## Birim Testleri paneli test göstermiyor veya testleri çalıştıramıyor {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Panel, testleri yalnızca Microsoft.Testing.Platform aracılığıyla çalıştırır. .NET 10 xUnit, MSTest veya NUnit şablonundan oluşturulan bir proje, daha eski olan VSTest çalıştırıcısını kullanır. [Microsoft.Testing.Platform kullanma](unit-testing.md#microsoft-testing-platform) bölümüne bakın.

## Bir kesme noktasında hiç durulmuyor {#a-breakpoint-is-never-hit}

Debug yapılandırmasını derleyin; kod son derlemeden sonra değiştiyse yeniden derleyin. [Hata ayıklama](debugging.md#if-a-breakpoint-is-not-hit) sayfasına bakın.

## Bir dosyada öneri veya renk yok {#no-suggestions-or-no-colors-in-a-file}

Bir dosyanın dili uzantısından tanınır. Önce bunu denetleyin. Kısıtlı Moddaki bir çözümde yalnızca temel renklendirme vardır. [Yazı tipleri, renkler ve temalar](appearance.md) ve [HTML IntelliSense](html-intellisense.md) sayfalarına bakın.

<a id="known-problems-in-60-rc2"></a>

## Sorun sürüyorsa {#still-stuck}

[GitHub](https://github.com/lextudio/OpenDevelop/issues) üzerinde bir sorun kaydı açın. **Yardım > Hakkında** penceresinde gösterilen, kullandığınız sürümü, işletim sisteminizi ve ne yaptığınızı belirtin. Sorularınızı ve fikirlerinizi de orada bekliyoruz.
