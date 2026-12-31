---
title: 'Windows, macOS ve Linux için WPF tasarımcısı'
description: macOS ve Linux'ta da çalışan ücretsiz, açık kaynaklı bir görsel WPF tasarımcısı. Denetimleri sürükleyin, özellikleri ve olayları ayarlayın ve temiz XAML'yi koruyun.
---

# Windows, macOS ve Linux için WPF tasarımcısı

OpenDevelop'un WPF pencereleri için görsel bir tasarımcısı vardır. Resim ile XAML yan yanadır ve tasarımcıdaki bir değişiklik XAML dosyasındaki bir değişikliktir.

![Tasarımcıda bir WPF penceresi ve yanında Araç Kutusu paneli](../../manual/images/designer-tools.png)

## Neler yapabilirsiniz {#what-you-can-do}

- Denetimleri **Araç Kutusu** panelinden pencereye sürükleyin.
- XAML yazın ve [siz yazarken tasarımın onu izlediğini](../manual/designers.md#live-design) görün.
- Resimde veya **Ana Hat** panelinde bir öğe seçin ve **Özellikler** panelinde değiştirin.
- Bir olay işleyicisi ekleyin: tasarımcı XAML'ye özniteliği, koda da boş yöntemi yazar. Bu C#, Visual Basic ve F#'ta çalışır.
- XAML Çalışırken Yeniden Yükleme ile çalışan bir programda bir değişikliği görün.

Adımlar el kitabındaki [Görsel tasarımcılar](../manual/designers.md) bölümündedir.

## Hangi projeler nerede çalışır {#which-projects-work-where}

| Projenizin kullandığı | Windows | macOS ve Linux |
|---|---|---|
| Microsoft WPF | Microsoft WPF'nin kendisi çizer | Çizilmez: Microsoft WPF yalnızca Windows'ta çalışır |
| [OpenAvalon](../ui-framework/README.md) | Evet | Evet |

OpenAvalon, WPF programlarını üç sistemde de çalıştıran açık kaynaklı bir çerçevedir. Birçok program için değişiklik proje dosyasının ilk satırıdır; XAML ve C# dosyaları aynı kalır. [Bir WPF programını taşıma](../ui-framework/migrating.md) sayfası bunu bir örnekle gösterir ve daha fazla çalışma isteyen noktaları listeler.

![Aynı pencere değişiklikten sonra macOS'ta tasarım görünümünde](../../ui-framework/images/wpf-after.png)

## Sorular {#questions}

### Tasarımcı ücretsiz mi? {#is-the-designer-free}

Evet. OpenDevelop, ticari çalışmalar için de geçerli olan MIT lisansına sahiptir.

### Mac'te bir WPF penceresi tasarlayabilir miyim? {#can-i-design-a-wpf-window-on-a-mac}

Evet, proje OpenAvalon kullanıyorsa. [İlk OpenAvalon programınız](../ui-framework/first-program.md) sayfası sıfırdan başlar.

Sırada: [OpenDevelop'u yükleyin](../manual/installation.md).
