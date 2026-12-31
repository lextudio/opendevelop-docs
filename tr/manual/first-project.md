---
description: OpenDevelop'ta ilk C# konsol uygulamanızı oluşturun, derleyin ve çalıştırın; elinizdeki bir projeyi açın.
---

# İlk projeniz

Bu sayfada bir konsol uygulaması oluşturulur, derlenir ve çalıştırılır.

Burada, yüklediğiniz sürüm anlatılır. [Web sürümü](web.md) daha az proje türünü çalıştırır ve [kendine özgü adımları](web.md#make-a-project) vardır.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Var olan bir projenizi açın](walkthroughs/open-existing-project.md), [C# öğrenin](walkthroughs/learn-csharp.md), [İlk konsol programınız](walkthroughs/first-console-program.md), [Visual Basic öğrenin](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Projeyi oluşturma {#create-the-project}

1. **Dosya > Yeni > Çözüm** komutunu seçin. Yeni Proje penceresi açılır. Şablon listesinin dolması biraz zaman alabilir.
2. Arama kutusuna `console` yazın, **Konsol Uygulaması** (Console App) şablonunu seçin ve **İleri** düğmesine tıklayın. Şablonlar .NET SDK'dan gelir; bu yüzden `dotnet new install` ile yüklediğiniz şablonlar da listededir.
3. Proje adı olarak `HelloWorld` girin ve bir konum seçin. Siz değiştirmezseniz çözüm de aynı adı alır.
4. **Çözüm için dizin oluştur** seçeneğini işaretli bırakın ve **Oluştur** düğmesine tıklayın.

OpenDevelop, `HelloWorld.slnx` adlı bir çözüm dosyası ve proje için bir klasör oluşturur, ardından çözümü açar. **Projeler** paneli çözümün içeriğini gösterir ve `Program.cs` düzenleyicide açılır. Açılmazsa panelde dosyaya çift tıklayın; bu adımı son sürümde denemedim.

![Projeler panelinde yeni çözüm, düzenleyicide Program.cs](../../manual/images/first-project.png)

Bir şablonun, hedeflenecek çerçeve gibi kendi seçenekleri olabilir. Bunlar pencerenin ikinci adımında, adın yanındadır. [Proje türleri ve diller](templates.md) sayfası iki adımı da anlatır.

## Derleme ve çalıştırma {#build-and-run}

1. **Derle > Çözümü Derle** komutunu seçin veya Ctrl+Shift+B (macOS'ta Cmd+Shift+B) tuşlarına basın. **Çıktı** paneli derlemenin ne yaptığını gösterir. Derleme kodda hata bulursa **Hata Listesi** paneli bunları listeler; bir hataya gitmek için ona çift tıklayın.
2. **Hata Ayıkla > Hata Ayıklayıcı Olmadan Çalıştır** komutunu seçin veya Ctrl+F5 (macOS'ta Alt+F5) tuşlarına basın. Program başlar.
3. Programı bunun yerine hata ayıklayıcıda çalıştırmak için F5 tuşuna basın. [Hata ayıklama](debugging.md) sayfası orada neler yapabileceğinizi gösterir.

## Elinizdeki bir projeyi açma {#open-a-project-you-already-have}

**Dosya > Aç > Proje/Çözüm** komutunu seçin ve bir çözüm veya proje dosyası belirleyin. Projeler [SDK stilinde](projects.md#sdk-style) olmalıdır; daha eski projeleri önce dönüştürün.

Klasör OpenDevelop için yeniyse OpenDevelop önce ona güvenip güvenmediğinizi sorar. Bir projeyi derlemek, bir tasarımcıyı açmak veya bir çözümleyiciyi çalıştırmak o klasördeki kodu yürütebilir; bu yüzden **Klasöre Güven** seçeneğini yalnızca klasörün nereden geldiğini biliyorsanız belirleyin. Aksi hâlde **Kısıtlı Mod** seçeneğini belirleyin: dosyaları temel renklendirmeyle okuyup düzenleyebilirsiniz, ancak derleyemez, çalıştıramaz, hata ayıklayamaz veya test edemezsiniz.

**Araçlar > Çalışma Alanı Güveni** güvendiğiniz klasörleri gösterir; açık klasöre güvenmenizi veya güveni geri almanızı sağlar.

OpenDevelop'ta oluşturduğunuz bir çözüme güvenilir: bir konsol projesi oluşturdum ve hemen derledim.

## Çözüme ekleme {#add-to-the-solution}

- Yeni bir dosya veya klasör: **Projeler** panelinde projeye sağ tıklayın ve **Ekle** menüsünü kullanın.
- Başka bir proje: çözüme sağ tıklayın ve **Ekle** menüsünü seçin.
- Bir NuGet paketi: **Proje > Paketleri Yönet** komutunu seçin.

Çözümde çalıştırılabilen birkaç proje varsa **Projeler** panelinde başlatılacak olanı seçin ve **Proje > Başlangıç Projesi Olarak Ata** komutunu kullanın.
