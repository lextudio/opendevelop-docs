# İlk OpenAvalon programınız {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Bu sayfa küçük bir pencere oluşturur ve çalıştırır. Adımlar Windows, macOS ve Linux'ta aynıdır.

OpenDevelop 6.0.0 veya daha yenisine ve .NET 10 SDK veya sonrasına gereksiniminiz vardır; [OpenDevelop'u yükleme](../manual/installation.md) sayfasına bakın. Paketler nuget.org'dan gelir; bu yüzden ayarlanacak başka bir şey yoktur. Çerçevenin ne olduğunu [OpenAvalon](openavalon.md) söyler.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [İlk WPF programınız](../manual/walkthroughs/first-wpf-program.md), [Verileri bir WPF penceresinde gösterin](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Projeyi oluşturma {#create-the-project}

1. **Dosya > Yeni > Çözüm** komutunu seçin.
2. Arama kutusuna `openavalon` yazın ve OpenAvalon'un C# **WPF Application** şablonunu seçin.
3. `HelloWpf` proje adını girin ve bir konum seçin.
4. **Framework** seçeneğini sahip olduğunuz .NET sürümüne ayarlayın.
5. **Oluştur**'u seçin.

## Bunun yerine bir Microsoft WPF projesi kullanma {#switch-to-librewpf}

Diğer **WPF Application** şablonu, yalnızca Windows'ta çalışan Microsoft WPF için bir proje oluşturur. Tek bir satır bunu değiştirir: **Projeler** panelinde projeye sağ tıklayın, **Proje Dosyasını Düzenle**'yi seçin ve ilk satırı `<Project Sdk="Microsoft.NET.Sdk">` yerine şununla değiştirin:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Eğik çizgiden sonraki sayı sürümdür. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) daha yenilerini listeler. Bununla ilgili daha fazlası [Program taşıma](migrating.md) sayfasındadır.

## Biraz metin ekleme {#add-some-text}

`MainWindow.xaml` dosyasını açın ve `Title` ile başlayan son satırlarını şunlarla değiştirin:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Derleme ve çalıştırma {#build-and-run}

1. **Derle > Çözümü Derle** komutunu seçin. İlk derleme paketleri indirir; bu birkaç dakika sürebilir.
2. `MainWindow.xaml` dosyasının **Tasarım** sekmesini seçin. Pencereyi metninizle gösterir:

   ![Tasarım görünümü pencereyi metniyle gösterir](../../ui-framework/images/first-program.png)

3. **Hata Ayıkla > Hata Ayıklayıcı Olmadan Çalıştır** komutunu seçin. Pencere açılır.

İlk derlemeye kadar düzenleyici WPF türlerini ve diğer adları hata olarak işaretleyebilir. Derleme paketleri indirir ve eksik kodu oluşturur; ardından işaretler kaybolur.

## Sonraki adımlar {#next-steps}

- [Zaten sahip olduğunuz bir programı taşıyın](migrating.md).
- [Kod düzenleme](../manual/editor.md) ve [Hata ayıklama](../manual/debugging.md) diğer her projedeki gibi çalışır.

Bu şablondan bir projeyi Apple silicon işlemcili macOS'ta .NET 11 ile 6.0.0'ın bir test sürümünde IDE'nin otomasyonu aracılığıyla denedim: tasarımcıda açıldı ve başladı. Projeyi iletişim kutusunda değil, komut satırında oluşturdum. OpenAvalon 12.0.0-preview.242 ile macOS'ta yalnızca derledim. Windows'ta yeni bir proje 12.0.0-preview.225 ile derlenip başlatıldı. Linux'u denemedim.
