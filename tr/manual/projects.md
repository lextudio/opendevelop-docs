# Projeler ve çözümler

Bir **çözüm**, birbirine ait projeleri gruplandırır; bir **proje** ise tek bir programı veya kitaplığı derler. **Projeler** paneli ikisini de ağaç olarak gösterir: çözüm, projeleri ve her projenin dosyaları ile bağımlılıkları. Panel görünmüyorsa **Görünüm** menüsünden açın.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Var olan bir projenizi açın](walkthroughs/open-existing-project.md), [Birkaç projeyle çalışın](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Bir çözümü açma {#open-a-solution}

**Dosya > Aç > Proje/Çözüm** komutunu (Ctrl+Shift+O) seçin ve bir çözüm dosyası (`.sln` veya `.slnx`) ya da proje dosyası belirleyin. Bir proje dosyası kendi çözümünde açılır. Yeni bir proje oluşturmak için [İlk projeniz](first-project.md) sayfasına bakın.

### OpenDevelop zaten açıkken {#choose-a-window}

6.0.1'den başlayarak: OpenDevelop'u açılacak dosyalarla yeniden başlatırsanız (örneğin bir dosya yöneticisinden veya komut satırından), bunların **hangi pencerede açılacağını** sorar. Açık pencerelerden birini veya **Yeni pencere** seçeneğini belirleyip **Tamam** düğmesine tıklayın. **İptal** hiçbir şey açmaz. Bir çözüm, proje veya klasör her zaman kendi penceresinde açılır.

## Projeler SDK stilinde olmalıdır {#sdk-style}

OpenDevelop yalnızca SDK stilindeki projeleri destekler. Böyle bir projenin dosyası, genellikle ilk satırında bir SDK belirtir:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Eski bir proje dosyasında `ToolsVersion` bulunur; bu dosya `Microsoft.CSharp.targets` gibi dosyaları kendisi içeri aktarır ve her kaynak dosyasını listeler. Çoğu zaman yanında bir `packages.config` vardır. Böyle bir proje, bazı bölümleri çalışıyor gibi görünse de desteklenmez. Önce dönüştürün:

- **Bir araçla:** Windows'ta Visual Studio'da GitHub Copilot modernleştirme aracısından projelerinizi SDK stiline dönüştürmesini isteyin. Bu aracı, `packages.config` içeriğini de paket başvurularına taşır. Microsoft'un belgelerindeki [SDK stiline dönüştürme](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) bölümüne bakın. Daha eski olan .NET Upgrade Assistant kullanım dışıdır.
- **Elle:** aynı türde yeni bir proje oluşturun ve kaynak dosyalarınızı, paketlerinizi ve başvurularınızı ona ekleyin. Microsoft, [proje dosyasını](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files) açıklar.

Bu aracı denemedim.

C++ projeleri (`.vcxproj`) istisnadır. Bir eklenti gerektirir ve yalnızca Windows'ta çalışırlar: [C++ projeleri](cpp-projects.md) sayfasına bakın.

## Bir klasörü açma {#open-a-folder}

**Dosya > Aç > Klasör Aç** komutu, çözüm gerektirmeyen bir klasörü açar. **Projeler** paneli bu durumda dosyaları `node_modules` olmadan bir **Klasör Görünümü** içinde gösterir ve panelin başlığı bunu belirtir. Panelin **Çözümler ve kullanılabilir görünümler arasında geçiş yap** düğmesi, klasör ile içinde bulunan çözümler arasında geçiş yapar.

Klasör Görünümü, diğer programların oluşturduğu, yeniden adlandırdığı veya sildiği dosya ve klasörleri izler; bu yüzden **Yenile** komutuna gerek yoktur. Bunu Apple silicon işlemcili macOS'ta denetledim, Windows'ta veya Linux'ta denetlemedim.

## C# dosya tabanlı uygulamaları {#file-based-apps}

`dotnet run` komutunun projesiz çalıştırdığı, `#:` yönergeleri içeren tek bir `.cs` dosyası IDE'de çalışır. Önce klasörünü, sonra dosyayı açın: düzenleyici onu böyle bir program olarak çözümler. **Derle > Dosya Tabanlı Uygulamayı Derle** komutu dosyayı derler; **Derle > Dosya Tabanlı Uygulamayı Projeye Dönüştür** komutu dosyanın yanındaki bir klasöre bir proje yazar ve dosyayı korur.

Dosyanın yönerge içermesi gerekmez: üst düzey deyimleri veya statik bir `Main` yöntemi olan bir `.cs` dosyası da çalışır. Ancak dosyanın klasöründe veya üstündeki bir klasörde C# projesi (`.csproj` veya `.shproj`) varsa dosya o projeye aittir.

| Yapılacak iş | Komut |
|---|---|
| Dosyada kesme noktalarıyla hata ayıklama | F5 veya düzenleyicinin sağ tıklama menüsündeki **Dosya Tabanlı Uygulamada Hata Ayıkla** |
| Dosyayı **Terminal** panelinde çalıştırma | Ctrl+F5 (macOS'ta Alt+F5) veya düzenleyicinin sağ tıklama menüsündeki **Dosya Tabanlı Uygulamayı Çalıştır** |

Sağ tıklama menüsündeki iki komut, açık bir klasör yokken veya bir çözüm açıkken de çalışır. Bir çözüm açıkken F5 çözümü başlatır.

Açık bir klasörde F5 ve Ctrl+F5, etkin düzenleyicideki dosyayı başlatır. O dosya tek başına çalışamıyorsa klasörde başka bir program ararlar, örneğin en üst düzeyde bu türdeki tek `.cs` dosyasını. Birkaç tane varsa OpenDevelop, çalıştırılacak olanı açmanızı ister.

Programa argüman veya ortam değişkeni vermek için **Hata Ayıkla > Dosya Tabanlı Uygulama Başlatma Ayarları** komutunu seçin. Bu komut programın yanındaki bir dosyayı açar, örneğin `hello.cs` için `hello.run.json`. Orada `commandLineArgs` değerini ayarlayın. F5 ve Ctrl+F5 bu değeri kullanır.

Bunu Apple silicon işlemcili macOS'ta, 6.0.0'ın bir test sürümünde küçük bir programla denedim: kesme noktası, değişkenler ve çıktı çalıştı. Argümanları IDE'nin otomasyonu aracılığıyla denedim. Windows'u ve Linux'u denemedim.

## Node projeleri {#node-projects}

OpenDevelop'ta Node projeleri (`.nodeproj`) de vardır. `package.json` bulunan bir klasörde **Çözümler ve kullanılabilir görünümler arasında geçiş yap** böyle bir proje oluşturmayı önerir.

Yeni bir proje macOS'ta yüklenir. Windows'u ve Linux'u denetlemedim.

## Bir projeye ekleme {#add-to-a-project}

**Proje** menüsünde ve **Projeler** panelinin sağ tıklama menüsünde aynı **Ekle** komutları bulunur:

| Yapılacak iş | Komut |
|---|---|
| Çözümde bir proje oluşturma | **Ekle > Yeni Proje** |
| Şablondan bir dosya oluşturma, örneğin bir sınıf | **Ekle > Yeni Öğe** |
| Boş bir dosya veya klasör oluşturma | **Ekle > Yeni Dosya**, **Ekle > Yeni Klasör** |
| Zaten var olan bir dosyayı veya klasörü kullanma | **Ekle > Var Olan Dosyayı Ekle**, **Ekle > Var Olan Klasörü Ekle** |

Bazı komutlar yalnızca anlamlı oldukları yerde görünür. Örneğin **Ekle > Yeni Proje** bir çözümde sunulur.

6.0.1 sürümünden itibaren **Ekle > Yeni Öğe** içinde C# ve Visual Basic için **WPF Penceresi**, **WPF Kullanıcı Denetimi**, **WPF Sayfası** ve **WPF Kaynak Sözlüğü** şablonları ile **Windows Formu** ve **Windows Forms Kullanıcı Denetimi** şablonları bulunur. Listenin başında yer alırlar ve yalnızca WPF veya Windows Forms kullanan bir projede (`UseWPF` veya `UseWindowsForms`) görünürler. Yeni bir C# dosyası, projenin kök ad alanını ve ardından klasörlerinin adlarını alır.

Yeni bir klasör panelde hemen görünür ve adını, bir şeyi [yeniden adlandırırken](#rename) olduğu gibi kendi satırında yazarsınız.

### Dosyaları bırakma, kopyalama ve taşıma {#drop-and-paste}

Dosyaları bir projeye fareyle veya panoyla getirebilirsiniz:

- **Dosya Gezgini'nden veya Finder'dan:** dosyaları veya klasörleri **Projeler** panelindeki bir projenin, klasörün veya dosyanın üzerine bırakın ya da orada kopyalayıp panele yapıştırın. OpenDevelop bunları projeye kopyalar.
- **Panelin içinde:** bir dosyayı taşımak için başka bir klasöre sürükleyin. Kopyalamak için Ctrl tuşunu basılı tutun. Başka bir projeye sürüklediğiniz dosya kopyalanır.
- **Klavyeyle:** Ctrl+X, Ctrl+C ve Ctrl+V panelde çalışır.

Bir dosyayı projenin başka bir dosyasının üzerine bıraktığınızda OpenDevelop nereye gideceğini sorar. **O dosyanın altına** seçeneği onu o dosyaya bağlar; `Form1.Designer.cs` dosyasının `Form1.cs` dosyasına ait olması gibi. **Bulunduğu klasöre** seçeneği onu dosyanın yanına koyar.

Aynı ada sahip bir dosya yalnızca size sorulduktan sonra değiştirilir. Bir formu veya pencereyi taşıdığınızda, yeniden adlandırdığınızda, kopyaladığınızda, hariç tuttuğunuzda, dahil ettiğinizde veya sildiğinizde tasarımcı ve kaynak (resource) dosyaları da ona eşlik eder.

Panel ayrıca Razor sayfaları, stil sayfaları ve resimler gibi bir projedeki her dosyayı gösterir.

Bu bölüm kaynak koda ve sürüm notlarına dayanır. Bunu denemedim.

Panel, başka bir programın proje klasöründe oluşturduğu veya sildiği dosyaları izler. Ağacı diskten yeniden yüklemek için panelde sağ tıklayıp **Yenile** komutunu da seçebilirsiniz.

### Bir dosyanın nasıl derleneceğini ayarlama {#file-properties}

**Projeler** panelinde bir dosya seçin. **Özellikler** panelinde dosyanın şu ayarları bulunur:

- **Derleme eylemi**, derlemenin dosyayla ne yapacağını belirtir; örneğin `Compile`, `Content`, `Resource` veya `None`. Listede projenin işlemleri bulunur.
- **Çıktı dizinine kopyala**, dosyanın programın yanına kopyalanıp kopyalanmayacağını belirtir.
- **Özel Araç** ve **Özel Araç Ad Alanı**, [metin şablonlarında](text-templates.md) olduğu gibi, dosyadan kod üreten aracı belirtir.

Bir değişiklik proje dosyasına hemen yazılır. Bu, C++ projeleri için geçerli değildir. Bunu henüz denemedim.

## Bir dosyanın türlerini ve üyelerini görme {#types-in-a-file}

**Projeler** panelinde bir projenin C# dosyasını genişletebilirsiniz. Altında türleri, bir türün altında da üyeleri bulunur.

- Dosyayı ilgili satırda açmak için bir türe veya üyeye çift tıklayın. Tek tıklama onu yalnızca seçer.
- Dosyayı açmak için, önceden olduğu gibi, dosyanın kendisine çift tıklayın.
- Enter da seçili dosyayı açar. Bu tuşu henüz denemedim.

Liste düzenleyiciyi izler: kodu değiştirdiğinizde, yazmayı bıraktıktan kısa bir süre sonra güncel olur. Dosyayı kaydetmeniz gerekmez.

`#if` yönergesinin projenin geçerli yapılandırmasında dışarıda bıraktığı kod listede yer almaz. Yalnızca üst düzey deyimler içeren bir dosyada gösterilecek tür yoktur. `Form1.Designer.cs` gibi birbirine ait dosyalar, ana dosyalarının altında, türlerin üstünde kalır.

Bunu Apple silicon işlemcili macOS'ta, 6.0.0'ın bir test sürümünde sınıflar, kayıtlar, numaralandırmalar ve arabirimlerle, IDE'nin otomasyonu aracılığıyla denedim. OpenDevelop geliştiricileri Windows'ta denedi. Derlenmiş bir bütünleştirilmiş kod için [Bir türü veya üyeyi bulma](assemblies.md#find-a-type) bölümüne bakın.

## Dosyaları silme {#delete}

**Projeler** panelinde bir dosyaya veya klasöre sağ tıklayın ve **Sil** komutunu seçin. OpenDevelop ilk seferde silinen dosyaların nereye gideceğini de sorar: **Geri Dönüşüm Kutusuna Taşı** veya **Kalıcı Olarak Sil**. **İptal** hiçbir şeyi silmez ve soru bir sonraki sefer yeniden sorulur. macOS'ta ve Linux'ta geri dönüşüm kutusu Çöp Sepeti'dir.

OpenDevelop yanıtınızı saklar. Değiştirmek için **Araçlar > Seçenekler > Genel > Yükle/Kaydet** sayfasındaki **Dosyaları silerken Geri Dönüşüm Kutusu'nu kullan** seçeneğini kullanın. Geri dönüşüm kutusu bir dosyayı kabul etmezse dosya olduğu yerde kalır.

Klasör Görünümü'nde **Yeniden Adlandır** ve **Sil** komutları dosyalar için çalışır. Bir klasörün menüsünde bu komutlar yoktur.

Delete tuşu, seçtikleriniz için aynısını yapar; aynı anda birkaç dosya için de. Mac'te bu, üzerinde “delete” yazan tuştur. Bir klasör, son dosyası silindiğinde panelde kalır.

Panelin araç çubuğundaki **Tüm Dosyaları Göster** düğmesi, projeye ait olmayan dosyaları da gösterir. Birini eklemek için ona sağ tıklayın ve **Projeye Dahil Et** komutunu seçin. Düğmeyi ve bir klasörün son dosyasında Delete tuşunun komutunu, macOS'ta 6.0.0'ın bir test sürümünde IDE'nin otomasyonu aracılığıyla denedim. Tuşun kendisini, birkaç dosyayı ve **Projeye Dahil Et** komutunu denemedim.

Menüdeki **Sil** komutunu Apple silicon işlemcili macOS'ta denedim; Windows'ta veya Linux'ta denemedim.

## Eksik bir dosyayı kaldırma {#missing-files}

Bir proje, artık diskte olmayan bir dosyanın adını içerebilir. Bu dosyayı projeden çıkarmak için **Projeler** panelinde ona sağ tıklayın ve **Kaldır** veya **Projeden Kaldır** komutunu seçin. **Kaldır** komutunu macOS'ta denedim.

## Başvurular ve paketler {#references-and-packages}

**Proje > Başvuru Ekle** komutu, seçili projeye başka bir proje veya bütünleştirilmiş kod ekler. **Proje > Paketleri Yönet** komutu NuGet paketlerini yükler; [Derleme](building.md#packages) sayfasına bakın.

## Başlangıç projesi {#the-startup-project}

Çalıştırma ve hata ayıklama, **başlangıç projesini** başlatır. Değiştirmek için bir projeye sağ tıklayın ve **Başlangıç Projesi Olarak Ata** komutunu seçin. Bir çözümde birden çok program varsa çözüme sağ tıklayın ve **Başlangıç Projelerini Yapılandır** komutunu seçin.

**Projeler** panelinde ne seçili olursa olsun F5 (hata ayıklama) ve Ctrl+F5 (hata ayıklayıcı olmadan çalıştırma) her zaman başlangıç projesini başlatır.

Windows'ta Ctrl+F5, siz bir tuşa basana kadar konsol programının penceresini açık tutar. Bunu denemedim. macOS ve Linux'ta, **Araçlar > Seçenekler > Hata Ayıklama** sayfasında **Konsol programlarını girdilerini alan Terminal penceresinde çalıştır** seçeneğini kapatmadığınız sürece program **Terminal** panelinde çalışır.

F5 yalnızca ilk projede değil, **Başlat** olarak ayarlanmış her projede hata ayıklar. **Durdur** hepsini sonlandırır, **Yeniden Başlat** ise hepsini yeniden derleyip başlatır. [Birkaç programda hata ayıklama](debugging.md#debug-several-programs) bölümüne bakın. Bir çalıştırmada yalnızca bir web sayfasında ve bir Android uygulamasında hata ayıklanır; diğer sayfalar normal tarayıcınızda açılır, başka bir Android uygulaması da hata ayıklayıcı olmadan çalışır. Hata Ayıkla çıktısı, hata ayıklanmayan sayfayı belirtir.

6.0.0'ın test sürümleriyle, Apple silicon işlemcili macOS'ta iki konsol projesiyle F5 tuşunu ve **Durdur** komutunu; Windows'ta bir dosya veya çözüm seçiliyken F5 ve Ctrl+F5 tuşlarını denedim. **Yeniden Başlat** komutunu, web sayfalarını veya Android uygulamalarını denemedim.

Aynı menüdeki **Projeyi Çalıştır** ve **Projeyi Hata Ayıklayıcı Olmadan Çalıştır** komutları, başlangıç projesi hangisi olursa olsun tek bir projeyi başlatır.

## Dockerfile ve Containerfile {#dockerfile-and-containerfile}

`Dockerfile` veya `Containerfile` adlı bir dosya, projenin dosyalarından biridir. `README` ve `Makefile` gibi uzantısı olmayan diğer dosyalar değildir.

Bir konsol projesinin klasörüne IDE'nin dışında yazdığım bir `Dockerfile` kendiliğinden göründü.

## Paylaşılan projeler {#shared-projects}

Paylaşılan proje (`.shproj`), diğer projelerin kendi dosyaları gibi derlediği kaynak dosyalarını içerir. Kendi çıktısı yoktur. OpenDevelop bu projeyi yükler: proje, dosyalarıyla birlikte **Projeler** panelinde görünür ve `.projitems` dosyasını içeri aktaran bir proje bu dosyaları derler. Bunu macOS'ta bir konsol projesiyle denedim; dosyalar IDE'de oluşturulmadı, elle yazıldı.

## Proje dosyasını düzenleme {#edit-the-project-file}

Bir projenin `.csproj` dosyasını düzenleyicide değiştirmek için projeye sağ tıklayın ve **Proje Dosyasını Düzenle** komutunu seçin. **Proje > Proje Seçenekleri** komutu projenin ayarlarını bir pencerede gösterir; [Bir projenin seçenekleri](building.md#project-options) bölümüne bakın. Seçili öğenin özelliklerini görmek için **Özellikler** komutunu seçin.

`Directory.Build.props`, `Directory.Build.targets` veya `Directory.Packages.props` gibi bir projenin içeri aktardığı bir dosyayı değiştirdiğinizde, 6.0.1'den başlayarak değişiklik yeniden başlatmaya gerek kalmadan geçerli olur. Bu, bu adlardan birini taşıyan yeni bir dosya için de, Git'in veya başka bir düzenleyicinin yaptığı bir değişiklik için de geçerlidir. OpenDevelop bu dosyalara, penceresine döndüğünüzde, birini kaydettiğinizde ve IDE'deki bir Git komutundan sonra bakar. Dışarıdan yapılan değişiklikler için **Araçlar > Seçenekler > Genel > Yükle/Kaydet** altındaki **Dosyalardaki harici değişiklikleri algıla** seçeneğinin, varsayılan olarak olduğu gibi, açık olması gerekir.

## Dosyaları diskte bulma {#find-the-files-on-disk}

Şu komutlar için bir projeye veya dosyaya sağ tıklayın:

- **Klasörü Explorer'da Aç** klasörü dosya yöneticinizde gösterir. 6.0.1'den itibaren macOS'ta adı **Klasörü Finder'da Aç**, Linux'ta ise **Klasörü Dosya Yöneticisinde Aç** olur.
- **Çıktı Klasörünü Aç** derlemenin programı nereye yazdığını gösterir.
- **Terminalde Aç** o klasörde bir terminal başlatır.

İlk iki komut sisteminizin dosya yöneticisini kullanır. Bunları macOS'ta ve Linux'ta denemedim.

## Yeniden adlandırma {#rename}

**Projeler** panelinde bir dosyaya, klasöre, projeye veya çözüm klasörüne sağ tıklayın ve **Yeniden Adlandır** komutunu seçin. F2, seçili öğe için aynısını yapar; çözümü de yeniden adlandırabilirsiniz. O zaman çözümün ayar dosyası da yeni adı alır.

Yeni adı ağacın satırında yazarsınız:

- Geçerli ad seçilidir; bir dosyada yalnızca ilk noktadan önceki bölüm seçilidir.
- Enter yeni adı kabul eder, başka bir yere tıklamak da öyle. Escape eski adı korur.
- Kullanılamayacak bir ad, siz yazarken işaretlenir ve nedeni altında gösterilir. O durumda Enter hiçbir şey yapmaz. Satırdan ayrılırsanız eski ad kalır ve durum çubuğu nedenini belirtir.

Orada yazmayı henüz denemedim.

Düzenleyicide açık olan bir dosya, kaydetmediğiniz değişikliklerle birlikte yeni adıyla açık kalır. Başka bir dosyanın zaten taşıdığı bir yeni ad hiçbir şeyi değiştirmez.

Yalnızca dosya yeni adı alır. Bir sınıfı, onu kullanan bütün dosyalarda yeniden adlandırmak için [düzenleyici](editor.md#rename) sayfasına bakın.

6.0.0'ın test sürümleriyle, Apple silicon işlemcili macOS'ta IDE'nin otomasyonu aracılığıyla bir çözümü, bir dosyayı, kaydedilmemiş değişiklikleri olan açık bir dosyayı ve bir klasörü yeniden adlandırdım. Linux'u denemedim.
