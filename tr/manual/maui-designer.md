# .NET MAUI tasarımcısı

.NET MAUI tasarımcısı bir MAUI sayfasını macOS, Windows ve Linux'ta değiştirebileceğiniz bir resim olarak gösterir.

> **Yeni ve önizleme.** Eklenti, [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) deposunun `v6.0.2` yayınının bir parçasıdır ve OpenDevelop 6.0.0 ve sonrasıyla çalışır. [Ek eklentiler](extra-addins.md) sayfasında anlatıldığı gibi **Eklenti Yöneticisi**'nden yükleyin. Sayfaları çizen programlar GPL 3.0 kapsamındaki ayrı programlardır; paket onların kaynağını belirtir.

## Gerekenler {#what-you-need}

- **macOS:** başka bir şey gerekmez.
- **Windows:** [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 veya daha yenisi.

Windows App Runtime veya GTK olmadan bir sayfanın XAML'ini düzenleyebilirsiniz ama sayfa çizilmez.

## Sayfa tasarlama {#design-a-page}

Bir MAUI sayfasının `.xaml` dosyasını açın ve **Tasarım** görünümünü seçin.

- Bir öğeyi seçmek için üzerine tıklayın. **Özellikler** paneli ve **Document Outline** seçimi izler.
- **Araç Kutusu**'ndan bir öğeyi sayfaya sürükleyin.
- Bir öğeyi taşımak için sürükleyin. Boyutunu değiştirmek için bir tutamağı sürükleyin. Yığın düzeninde taşımak sırayı değiştirir.
- Silme, kesme, kopyalama, yapıştırma ve geri alma tuşlarla ve sağ tıklama menüsüyle çalışır.
- Bir metni yerinde değiştirmek için çift tıklayın.
- Resmin üzerindeki listede telefon, tablet ve masaüstü boyutları ile açık ve koyu tema bulunur.

Her değişiklik sayfanın XAML'ine yazılır.

## Bilinen sorunlar {#known-issues}

- Resim ve XAML yan yana olduğunda XAML bir değişikliği ancak içine tıkladıktan sonra gösterir. Değişiklik kaybolmaz.
- MAUI XAML'de tamamlama yoktur.
- Android öykünücüsünde ve iOS Simulator'da önizlemeler yoktur.
- Farklı ölçekli iki ekranda resim bunlardan birinde bulanık görünebilir.

## Neler denendi {#what-was-tried}

Geliştiriciler eklentiyi Ubuntu'da (ARM64) OpenDevelop 6.0.2'ye Eklenti Yöneticisi ile yükledi. Sayfa GTK ile çizildi, bir düğme seçildi, metni değiştirildi ve dosya kaydedildi. Windows'ta yayından hemen önceki bir derlemeyle bir düğmeyi fareyle seçtiler, taşıdılar, boyutunu değiştirdiler ve geri aldılar. macOS'ta OpenDevelop 6.0.1'de daha eski bir derlemeyi denediler. Bu eklentiyi ben denemedim.
