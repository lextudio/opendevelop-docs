# Proje türleri ve dilleri

**Dosya > Yeni > Çözüm**, Yeni Proje penceresini açar. Şablonları **Araçlar > Seçenekler > Genel > .NET SDK** altında seçili .NET SDK'dan gelir; bu yüzden liste, o SDK için `dotnet new list` komutunun gösterdiği listedir. `dotnet new install` ile eklediğiniz şablonlar da görünür.

Pencerenin iki adımı vardır: önce bir şablon seçersiniz, sonra projeye ad verip ayarlarsınız. Bu sayfa macOS'ta OpenDevelop 6.0 penceresini anlatır. Eski sürümlerde tek sayfa vardı.

## 1. Adım: şablon seçin {#step-1-choose-a-template}

![Aramanın Console App ile daraltıldığı Yeni Proje penceresinin ilk adımı](../../manual/images/new-project.png)

Her şablon; simgesi, açıklaması ve `C# · F# · VB · Common · Console` gibi dilleri ile etiketlerini gösteren bir satırla listelenir. Listenin altındaki satır kaç şablonun gösterildiğini söyler.

- **Arama kutusu.** `console` veya `blazor` gibi bir adın, kısa adın, açıklamanın veya etiketin bir kısmını yazın. Kutu, denemediğim Ctrl+E kısayolunu gösterir. `console` ile satır "1 of 238 template(s) match." yazdı. IDE başka bir dilde çalıştığında, SDK'da varsa SDK şablonlarının adları o dilde olur. Kutu o zaman İngilizce adı bulmaz, ama `console`, `classlib`, `xunit` veya `webapi` gibi kısa adı yine bulur.
- **Sol taraf.** **Proje türü** listeyi tek bir gruba daraltır: **Konsol**, **Masaüstü**, **Web**, **Mobil**, **Kitaplık**, **Test**, **Bulut ve hizmetler**, **AI** veya **Diğer**. **Platform** listeyi **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Tarayıcı** veya **Tizen** şablonlarına daraltır. **Tüm proje türleri** her şeyi gösterir; bu sayfa için kullanılan derlemede 55 girdiydi. Bir proje oluşturduktan sonra en üstteki **En Son** girdisi kullandığınız şablonları listeler. Pencere ayrıca en son seçtiğiniz grubu hatırlar.
- **Dil kutusu.** Arama alanının yanındaki kutu dile göre süzer. **Tüm diller** ile başlar. Test aracı açık listesini okuyamadığından hangi seçenekleri sunduğunu denetleyemedim.

Bir şablon seçin ve **İleri**'yi seçin.

## 2. Adım: projeyi ayarlayın {#step-2-set-up-the-project}

![Console App için Yeni Proje penceresinin ikinci adımı](../../manual/images/new-project-configure.png)

Başlık şablonu ve dilini adlandırır, örneğin "Configure your new project: Console App (C#)".

1. **Proje adı** girin ve özellikle ilk seferde **Konum** alanını denetleyin. **Çözüm adı**, siz değiştirmedikçe proje adını izler. Alttaki **Oluşturma yeri** satırı oluşturulacak klasörü gösterir.
2. Çözüm dosyasını kendi klasörüne koymak için **Çözüm için dizin oluştur** seçeneğini seçili bırakın.
3. **Dil**, `C# (.NET 10)` gibi .NET sürümüyle birlikte şablonun dilini gösterir.
4. Gerekirse **Şablon seçenekleri**'ni ayarlayın. Bunlar şablonun kendi seçenekleridir. Örneğin Console App; **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** ve **Enable native AOT publish** sunar. **Ek şablon seçenekleri (gelişmiş)**, `dotnet new` komutundan sonra yazacağınız gibi diğer seçenekleri alır.
5. **Oluştur**'u seçin. Proje adı boşken düğme devre dışıdır. **Geri** ilk adıma döner.

**Oluştur**'u seçtiğimde OpenDevelop `HelloWorld.slnx` dosyasını ve proje klasörünü yazdı. Çözümü açmadan önce klasöre güvenip güvenmediğimi sordu; [İlk projeniz](first-project.md#open-a-project-you-already-have) sayfasına bakın.

## .NET olmayan projeler {#folder-projects}

6.0.1 sürümünden itibaren Yeni Proje, Lazarus projesi gibi bir çözümün içeremeyeceği projeleri de oluşturabilir. OpenDevelop'un kendisinde böyle bir şablon yoktur; bir uzantıdan gelir veya `dotnet new install` ile sizin eklediğiniz bir şablondur.

Böyle bir şablonda OpenDevelop çözüm yazmaz ve çözüm alanlarını gizler. Yeni proje, [Klasör açma](projects.md#open-a-folder) işleminde olduğu gibi klasör olarak açılır. Projenin kendi adını taşıyan bir klasöre konması için **Proje için dizin oluştur** seçili kalsın; seçili değilse dosyalar doğrudan seçilen konuma yazılır. Açık bir çözüme proje eklerken bu şablonlar listelenmez.

Böyle bir şablon yazıyorsanız, `template.json` dosyasında ona `"opens": "folder"` etiketini verin.

## Hangi iş için hangi şablon {#which-template-for-which-job}

| İstediğiniz | Arayın |
|---|---|
| Komut satırı programı | **Console App** |
| Kod paylaşmak için kitaplık | **Class Library** |
| Windows masaüstü uygulaması | **WPF Application** veya **Windows Forms App**; [kullanıcı arabirimi çerçeveleri](../ui-framework/README.md) sayfasına bakın |
| Windows, macOS ve Linux için WPF uygulaması | **WPF Application (OpenAvalon)**. macOS'ta denendi: derlenir, F5 ile başlar ve tasarımcıda açılır |
| Web sitesi veya hizmet | **ASP.NET Core** şablonları, **Blazor Web App**, **Web API**, **Worker Service** |
| Testler | **xUnit**, **MSTest** veya **NUnit** test projeleri; [Birim testi](unit-testing.md) sayfasına bakın |
| Telefon veya platformlar arası uygulama | **.NET MAUI**, **Avalonia**, **Uno Platform** |

6.0.1'den itibaren macOS ve Linux'ta Microsoft'un WPF ve Windows Forms şablonları listenin sonunda yer alır, **Yalnızca Windows** olarak işaretlenir ve her yerde çalışan OpenAvalon şablonunun adını verir. Orada böyle bir proje oluşturduğunuzda OpenDevelop, projenin Windows dışında derlenmesi için gereken `EnableWindowsTargeting` ayarının eklenip eklenmeyeceğini sorar. **İptal** pencereye geri döner.

WPF ve Windows Forms tasarımcıları [Görsel tasarımcılar](designers.md) sayfasında anlatılır.
