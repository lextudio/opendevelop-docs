---
title: 'Proje olmadan tek bir C# dosyasını çalıştırın ve hatalarını ayıklayın'
description: Tek bir .cs dosyası açın, F5 tuşuna basın; kesme noktalarıyla çalışır. Proje gerekmez. C# ve F# Interactive pencereleriyle; Windows, macOS ve Linux'ta.
---

# Projesiz C# dosyaları

Küçük bir araç veya hızlı bir deneme için çözüme de projeye de gereksiniminiz yoktur. OpenDevelop'ta tek bir `.cs` dosyası açın ve F5 tuşuna basın. Program başlar ve kesme noktalarınızda durur.

```csharp
var name = args.Length > 0 ? args[0] : "world";
Console.WriteLine($"Hello, {name}!");
```

Bu sayfa 6.0.0 ve sonrası içindir.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Tek dosyada C#](../manual/walkthroughs/single-file-program.md).
<!-- /walkthroughs -->

## Bir dosyayı çalıştırma ve hatalarını ayıklama {#run}

Önce dosyanın klasörünü, sonra dosyayı açın.

| Yapılacak iş | Basılacak tuş |
|---|---|
| Dosyada kesme noktaları ve değişkenlerle hata ayıklama | F5 |
| Dosyayı **Terminal** panelinde çalıştırma | Ctrl+F5 (macOS'ta Alt+F5) |

Dosyanın üst düzey deyimleri veya statik bir `Main` yöntemi olması ve klasöründe veya üstündeki bir klasörde C# projesi bulunmaması gerekir. `dotnet run` bir dosyayı nasıl çalıştırıyorsa öyle çalışır; bu yüzden .NET SDK 10 veya sonrasına gereksiniminiz vardır.

### Argüman verme {#arguments}

**Hata Ayıkla > Dosya Tabanlı Uygulama Başlatma Ayarları** komutunu seçin. OpenDevelop programınızın yanına, `hello.cs` için `hello.run.json` gibi bir dosya yazar ve onu açar. Argümanları `commandLineArgs` içine yazın. F5 ve Ctrl+F5 bunları kullanır, `dotnet run` da kullanır.

### Klasör olmadan {#no-folder}

Açık bir klasör yokken veya bir çözüm açıkken düzenleyicide sağ tıklayın ve **Dosya Tabanlı Uygulamada Hata Ayıkla** veya **Dosya Tabanlı Uygulamayı Çalıştır** komutunu seçin.

## Birkaç satır deneme {#interactive}

**Görünüm > C# Interactive** ve **Görünüm > F# Interactive**, kodu girdiğiniz anda çalıştıran bir pencere açar. Dosyanızda da kalabilirsiniz: **Alt+Enter** tuşlarına basın; imlecin bulunduğu satır pencerede çalışır. Sonraki satır için yeniden basın.

```text
> var a = 20;
> a + 1
21
```

Komutlar [C# ve F# Interactive](../manual/interactive.md) sayfasındadır.

## Hangisi kullanılmalı {#choose}

| İstediğiniz | Kullanın |
|---|---|
| Bir ifadeyi veya birkaç satırı denemek | C# veya F# Interactive |
| Küçük bir program yazıp kesme noktalarında durmak | Tek bir `.cs` dosyası ve F5 |
| Birkaç dosya, test veya bir kullanıcı arabirimiyle çalışmak | [Bir proje](../manual/first-project.md) |

Bir dosya kendine sığmaz olduğunda **Derle > Dosya Tabanlı Uygulamayı Projeye Dönüştür** komutunu seçin. OpenDevelop dosyanın yanındaki bir klasöre bir proje yazar ve dosyayı korur.

## Bilinmesi gerekenler {#good-to-know}

- C# Interactive projenizi veya paketlerini tanımaz.
- F#'ta etkileşimli pencere vardır, ancak tek bir F# dosyası F5 ile başlamaz.
- Yukarıdaki programı bir kesme noktası ve bir argümanla, iki etkileşimli pencereyle birlikte Apple silicon işlemcili macOS'ta, IDE'nin otomasyonu aracılığıyla denedim. Windows'u ve Linux'u denemedim.

Ayrıntılar el kitabındaki [C# dosya tabanlı uygulamaları](../manual/projects.md#file-based-apps) bölümündedir. Sırada: [OpenDevelop'u yükleyin](../manual/installation.md).
