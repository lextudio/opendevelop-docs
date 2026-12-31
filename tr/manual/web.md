---
description: Ücretsiz OpenDevelop IDE'sini yüklemeden Chrome veya Edge'de kullanın. Neler çalışır, neler çalışmaz, tarayıcı dosyalarınızı nerede tutar ve onları nasıl kaybetmezsiniz.
---

# Tarayıcıda OpenDevelop

Web sürümü, bir web sayfasındaki IDE'dir: [ide.opendevelop.net](https://ide.opendevelop.net/). Yüklenecek hiçbir şey yoktur, .NET bile. Düzenleyici, derleyici ve programlarınız tarayıcıda, sizin bilgisayarınızda çalışır. Bir fikri denemek istediğinizde [yeni bir proje oluşturun](#make-a-project). Ayrıca [bir GitHub deposunu](#open-a-repository) adresiyle açabilirsiniz.

::: warning Bu bir önizlemedir
Bu bir geliştirme derlemesidir. En son sürümden daha yeni olabilir ve masaüstü sürümü kadar kararlı değildir. Önemli projeleri [bilgisayarınızdaki bir klasörde](#where-your-files-are) tutun veya GitHub'a gönderin. Günlük çalışma için [OpenDevelop'u yükleyin](installation.md).
:::

## Masaüstü sürümü ne zaman kullanılmalı {#desktop-version}

Web sürümü istediğiniz zaman yeni bir projede bir fikri denemek, bir depoya bakmak ve küçük programlar için iyidir. Şunları yapmak istediğinizde [masaüstü sürümünü yükleyin](installation.md):

- ASP.NET Core programları çalıştırmak veya birim testleri çalıştırmak
- program çalışırken Çalışırken Yeniden Yükleme ile kodu değiştirmek
- program yayımlamak
- **Sohbet** panelinde kodlama ajanlarıyla çalışmak veya eklenti yüklemek
- GitHub dışında bir Git sunucusu kullanmak

[Bu tablo](../features/mobile-and-web.md#at-a-glance) tüm sürümleri karşılaştırır ve [aşağıdaki listede](#what-does-not-work) ayrıntılar vardır.

## Açık kaynak, gizli sunucu yok {#open-source}

- **Kodu herkes alabilir.** OpenDevelop, web sürümü dahil MIT Lisansı ile açık kaynaklıdır: işte [kaynağı](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) ve işte [hazır site](https://github.com/lextudio/opendevelop-web). Okuyabilir, derleyebilir, değiştirebilir ve [kendi sunucunuza koyabilirsiniz](web-server.md). Sitenin deposunun geçmişi her güncellemenin hangi OpenDevelop commit'inden derlendiğini belirtir.
- **Bir program üzerindeki tüm çalışma, tek sayfada.** Bir proje oluşturun veya klonlayın, düzenleyin, pencerelerini tasarlayın, derleyin, çalıştırın ve hata ayıklayın ve değişikliklerinizi gönderin. [Aşağıdaki tablo](#project-types) hangi proje için nelerin çalıştığını söyler.
- **Her şey tarayıcının korumalı alanında çalışır.** IDE, derleyiciler ve programlarınız Chrome veya Edge'de WebAssembly'dir. Bize ait bir hesap yoktur.
- **Sunucu iki şey yapar.** Sitenin dosyalarını gönderir. Ve GitHub ile Git kullandığınızda Git'in isteklerini iletir, çünkü GitHub başka sitelerin sayfalarına yanıt vermez. Klonladığınız veya gönderdiğiniz şeyler o zaman onun üzerinden geçer, ancak onu saklayan bir kodu yoktur. [Gizlilik sayfası](../privacy.md#opendevelop-in-the-browser) Cloudflare'in neleri günlüğe yazabileceğini söyler. [Programını](https://github.com/lextudio/opendevelop-web/blob/master/server.js) da okuyabilirsiniz.

Sözümüze güvenmek zorunda değilsiniz. Tarayıcının geliştirici araçlarını açın ve **Network** sekmesine bakın. Sitenin kendisi dışında IDE, paket ararken veya geri yüklerken nuget.org'a ve eklediğiniz paket kaynaklarına bağlanır. Git'in istekleri `/github/` ile başlayan adreslerde siteye gider. Çalıştırdığınız bir program başka sunuculara kendisi bağlanabilir. [Gizlilik sayfasına](../privacy.md#opendevelop-in-the-browser) bakın.

## Gerekenler {#what-you-need}

- Grafik hızlandırması açık olan, bir bilgisayardaki güncel Chrome veya Edge. Firefox, Safari ve telefonlar çalışmaz.
- 1440 × 900 veya daha büyük bir ekran. Tasarımcılar için 1920 × 1080 daha iyidir. Bunlar sisteminizin ölçeklemesinden sonraki boyutlardır: %200'de 2880 × 1800 bir ekran 1440 × 900 sayılır. Kısa kenarı 500'ün altında olan bir ekranda sayfa başlamaz.
- İlk ziyaret için iyi bir bağlantı: pencere görünmeden önce yaklaşık 90 MB ve ilk projeyi açtığınızda .NET SDK, derleme ve C# hizmeti için yaklaşık 130 MB daha. Bu sayılar sitenin dosyalarından hesaplanmıştır. Tarayıcı dosyaları saklar; bu yüzden sonraki ziyaretler daha hızlı başlar.

Daha küçük bir ekranda tasarımcıya yer açın: **Çıktı** ve **Git Değişiklikleri** gibi paneller için [otomatik gizlemeyi](windows.md) açın veya onları kapatın.

Tarayıcı veya ekran OpenDevelop'u çalıştıramıyorsa sayfa büyük indirme başlamadan neyin eksik olduğunu söyler ve masaüstü sürümüne bağlantı verir.

## Yeni bir projede bir fikir deneyin {#make-a-project}

Bir şey denemek istediğinizde yeni bir proje oluşturun. Oturum açma, yükleme ve bilgisayarınızda klasör gerektirmez. Uygun şablonu seçin:

| Denemek istediğiniz | Şablon |
|---|---|
| Bir kod parçası, bir algoritma veya bir NuGet paketi | **Console App** |
| XAML'li bir pencere | **OpenAvalon WPF Application** |
| Denetimli bir form | **OpenAvalon Windows Forms App** |
| Birkaç programın paylaştığı kod | **Class Library** |

Her biri C#, Visual Basic ve F# için vardır. [Bu tablo](#project-types) hangisi için nelerin çalıştığını söyler.

Bir konsol programı için adımlar şunlardır. [Masaüstü sürümünün adımlarından](first-project.md) farklıdır.

1. **Dosya > Yeni > Çözüm** komutunu seçin, **Console App** seçin ve **İleri**'yi seçin. Liste kısaysa yalnızca daha önce kullandığınız şablonları içerir: **Tüm proje türleri**'ni seçin.
2. `HelloWorld` adını girin. Konumu tarayıcıdaki `/home/OpenDevelop Projects` olarak bırakın veya `/folders` altında bilgisayarınızdan bir klasör girin: [aşağıya](#open-a-folder-of-your-computer) bakın.
3. **Çözüm için dizin oluştur** seçili kalsın ve **Oluştur**'u seçin. Doğrudan `/home` veya `/folders` içinde duran bir proje derlenmez.
4. İlk projede sayfa .NET SDK'yı indirir ve **Loading the .NET SDK…** yazar. Proje **Projeler** panelinde olana kadar bekleyin. Ardından ana kaynak dosyası açılır.
5. Ctrl+F5 tuşlarına basın. Konsol penceresi olmadığından program derlenir ve **Terminal** panelinde çalışır.
6. Hata ayıklamak için F5'e basın. Hata ayıklayıcı tarayıcı için yapılmıştır ve masaüstü sürümündekinden [daha azını yapabilir](#what-does-not-work).

Chrome ve Edge, Ctrl+N, Ctrl+T ve Ctrl+W gibi bazı kısayolları kendilerine ayırır. Bu komutlar için menüleri kullanın.

WPF veya Windows Forms projesi de aynı biçimde başlar. F#'taki bir form dışında penceresi veya formu tasarımcıda açılır ve [program kendi sekmesinde çalışır](#run-a-wpf-program).

Bir paketi denemek için **Proje > Paketleri Yönet...** komutunu seçin. Projeyi saklamak için [diskinize kopyalayın veya gönderin](#where-your-files-are).

### C# öğreniyorsanız {#learn-csharp}

İlk programınızı, bunun için bir bilgisayar kurmadan yazıp çalıştırabilirsiniz. Visual Studio, Visual Studio Code, .NET SDK ve hesap gerekmez: sayfayı açın, bir **Console App** oluşturun ve Ctrl+F5'e basın. Tamamlama, hata işaretleri ve kesme noktalı bir hata ayıklayıcı baştan vardır. Bu, Chrome veya Edge varsa, program yükleyemeyeceğiniz bir bilgisayarda da yardımcı olur.

Visual Studio Code'un da bir web sürümü vardır, ancak okuma ve düzenleme için yapılmıştır. [Belgeleri](https://code.visualstudio.com/docs/setup/vscode-web) terminalin ve hata ayıklayıcının orada kullanılamadığını söyler ve kod çalıştırmak için masaüstü uygulamasını, GitHub Codespaces'i veya başka bir bilgisayara bir tüneli önerir. OpenDevelop programınızı, arkasında bir bilgisayar olmadan sayfanın kendisinde derler, çalıştırır ve hata ayıklar.

Başlamadan önce şunu bilin: ilk ziyaret [büyük bir indirmedir](#what-you-need) ve programlarınız, siz [başka yere kaydedene](#where-your-files-are) kadar yalnızca bu tarayıcıdadır.

## Bir örnek deneyin {#try-a-sample}

1. **Dosya > Aç > Proje/Çözüm** komutunu seçin. Pencere `samples` klasöründe başlar.
2. `Menu` klasörünü açın ve `Menu.csproj` dosyasını seçin. OpenDevelop klasöre güvenip güvenmediğinizi sorar; **Klasöre Güven**'i seçin.
3. Ctrl+F5 tuşlarına basın. Program derlenir ve adınızı sorduğu **Terminal** panelinde çalışır.
4. Hata ayıklamak için `Program.cs` içinde bir kesme noktası koyun ve F5'e basın. [Hata ayıklama](debugging.md) sayfasına bakın.

Diğer örnekler `FSharp`, `VisualBasic` ve `Mouse` örnekleridir.

## Bir GitHub deposu açma {#open-a-repository}

### IDE'den {#from-the-ide}

1. **Dosya > GitHub Deposu Aç** komutunu veya Başlangıç Sayfası'ndaki düğmeyi seçin.
2. [Oturum açın](#github-sign-in). Pencere ardından depolarınızı listeler.
3. Birini seçin veya **Depo** alanına `owner/name` ya da bir github.com adresi girin. Başka bir dal seçebilirsiniz.
4. **Klonla**'yı seçin. OpenDevelop depoyu alt modülleriyle birlikte klonlar ve açar.

### Adresle {#by-an-address}

Deponun sahibini ve adını `https://ide.opendevelop.net/open/` adresinden sonra yazın:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Bu adresi Chrome veya Edge'de açın. IDE yüklenirken sayfa sizden GitHub'da oturum açmanızı ister. **Oturum Aç**'ı seçin ve açılan pencerede **OpenDevelop Web** uygulamasına izin verin. [GitHub'da oturum açma](#github-sign-in) bölümüne bakın.
2. Depo alt modülleriyle klonlanır ve sayfa ilerlemeyi gösterir. **İptal** durdurur.
3. OpenDevelop klasöre güvenip güvenmediğinizi sorar. Ardından çözümü açar. Çözüm yoksa bir proje veya README açar.

Klon, tarayıcıda `/home/repos/<owner>/<repository>` içindedir. Aynı adresi yeniden açarsanız OpenDevelop, değişikliklerinizle birlikte o klonu açar ve yeniden indirmez. Yeni commit'leri almak için `git pull` kullanın.

### Kendi deponuza bağlantı verme {#link-to-your-repository}

README dosyanızda böyle bir adres olursa başkaları hiçbir şey yüklemeden projenizi açabilir. Şu satırı kopyalayın ve deponuzun sahibini ve adını yazın:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Ziyaretçilerin bir bilgisayarda Chrome veya Edge'e gereksinimi vardır ve herkese açık bir depo için bile GitHub'da oturum açmaları gerekir. Bağlantının yanında bunu belirtin.
- Bağlantıyı önce kendiniz açın ve projeyi orada derleyin. [Her proje çalışmaz](#project-types).

## Git kullanma {#git}

[Git Değişiklikleri ve Git Workbench](git.md) masaüstü sürümündeki gibi çalışır: hazırlayın (stage), commit edin, dosyaları karşılaştırın ve geçmişe orada bakın. **Terminal** panelinde `git` komutları da yazabilirsiniz. Sayfadaki [Git'in kendisidir](https://github.com/lextudio/web-git), 2.98 sürümü. İlk commit'inizden önce Git'e kim olduğunuzu söyleyin ve commit'lerin göstermesi gereken adı ve adresi kullanın:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Ardından deponun klasöründe:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Dallar, `merge`, `rebase`, `stash`, `tag`, `submodule` ve `--depth` ile klonlar da çalışır. Başka bir program gerektirenler çalışmaz: hook'lar, SSH, Git LFS, sayfalayıcı ve düzenleyici. Bu yüzden commit iletisini `-m` ile verin.

Siz ve başka biri commit yaptıysanız `git pull` nasıl birleştirileceğini sorar. `git pull --rebase` veya `git pull --no-rebase` kullanın.

Git'i yeni bir projede kullanmak için klasöründe `git init` yazın. Yeni projelerde `.gitignore` yoktur; bu yüzden ilk `git add .` komutundan önce `bin/`, `obj/` ve `.od/` satırlarıyla bir tane oluşturun.

- Yalnızca github.com depoları, HTTPS üzerinden çalışır. GitHub'ın bir SSH adresi HTTPS adresi olarak kullanılır.
- [Bilgisayarınızdaki bir klasörde](#open-a-folder-of-your-computer) Git yoktur, çünkü `.git` klasörü sayfanın dışında kalır. Orada bilgisayarınızın Git'ini kullanın.
- Deponun tamamı tarayıcının belleğine sığmalıdır ve tek bir gönderme en fazla yaklaşık 100 MB olabilir.
- Açılan bir depo yine de derlenmeyebilir. Bir Uno Platform projesinde paketlerin geri yüklenmesinde bellek yetmedi.

### GitHub'da oturum açma {#github-sign-in}

GitHub'a giden her şey oturum açmayı gerektirir: herkese açık bir depo için bile klonlama, `git pull` ve `git push`. Sayfa gerektiğinde bunu ister ve GitHub'ın kendi sayfasında oturum açarsınız. Kendiniz de oturum açabilirsiniz: menü satırının sağ ucundaki **Oturum Aç**'ı seçin. Bir tablo, oturum açmadan ve açınca nelerin çalıştığını gösterir. Sonrasında resminiz ve adınız, erişimi yönetme ve oturumu kapatma menüsüyle orada olur.

**OpenDevelop Web** bir GitHub App'tir ve site hesap ve parola tutmaz. Oturum yalnızca sayfanın belleğindedir. Sayfayı kapattığınızda veya yeniden yüklediğinizde ve en geç sekiz saat sonra sona erer.

| Yapmak istediğiniz | Gerekenler |
|---|---|
| Herkese açık bir depoyu klonlama | Oturum açma |
| Özel bir depoyu klonlama | Oturum açma ve o depo için yüklenmiş uygulama |
| Gönderme | Oturum açma, o depo için yüklenmiş uygulama ve ona yazma hakkı |

Uygulama bir depo için yüklü değilse adınızın altındaki menüden **Depo Erişimini Yönet**'i seçin. `git` hata iletisinde de adres vardır. GitHub, uygulamanın hangi depoları kullanabileceğini seçmenize izin verir. Başkasının deposunu değiştirmek için önce GitHub'da çatallayın (fork) ve çatalınızı açın.

Yeni projeler, bilgisayarınızın klasörleri, commit'ler, düzenleme, derleme, çalıştırma ve hata ayıklama için oturum açmanız gerekmez.

Geliştiriciler **Oturum Aç** ve **GitHub Deposu Aç** işlevlerini henüz GitHub'ın kendisiyle değil, GitHub yerine geçen bir programla sınadı.

## Hangi projeler çalışır {#project-types}

**Dosya > Yeni > Çözüm**, bu tablonun son ikisi dışındaki tüm türlerini sunar. Yeni bir konsol programı veya kitaplık .NET 11 içindir; yeni bir WPF programı ise başka bir **Framework** seçmedikçe .NET 10 içindir. İki tür de çalışır.

| Proje | Düzenleme | Derleme | Tasarım | Çalıştırma | Hata ayıklama |
|---|---|---|---|---|---|
| C#, Visual Basic veya F#'ta **Console App** | Evet | Evet | | Evet, **Terminal** panelinde | Evet |
| C#, Visual Basic veya F#'ta **Class Library** | Evet | Evet | | Onu kullanan bir programdan | Onu kullanan bir konsol programından |
| C# veya Visual Basic'te **OpenAvalon WPF Application** | Evet | Evet | Evet | Evet, [kendi sekmesinde](#run-a-wpf-program) | [Evet](#debug-a-wpf-program) |
| F#'ta **OpenAvalon WPF Application** | Evet | Evet | Denenmedi | Evet, [kendi sekmesinde](#run-a-wpf-program) | [Evet](#debug-a-wpf-program) |
| C# veya Visual Basic'te **OpenAvalon Windows Forms App** | Evet | Evet | [Evet](#design-a-form) | Evet, [kendi sekmesinde](#run-a-wpf-program) | [Evet](#debug-a-wpf-program) |
| F#'ta **OpenAvalon Windows Forms App** | Evet | Evet | Hayır, formu kodda yazın | Evet, [kendi sekmesinde](#run-a-wpf-program) | [Evet](#debug-a-wpf-program) |
| Test projeleri (xUnit, NUnit, MSTest) | Evet | Evet | | Hayır | Hayır |
| ASP.NET Core ve Node.js | Metin olarak | Hayır | | Hayır | Hayır |

Son iki türdeki mevcut projeleri açabilirsiniz, ancak çalıştırmak için [masaüstü sürümünü](installation.md) kullanın.

## Windows Forms formu tasarlama {#design-a-form}

Yeni bir Windows Forms projesi, formunu kaynağı altında olacak biçimde [tasarımcıda](designers.md#windows-forms-programs) açar. Denetimleri **Araç Kutusu** panelinden formun üzerine sürükleyin, **Özellikler** panelinde değiştirin ve tıklama işleyicisini yazmak için bir düğmeye çift tıklayın.

- **Yeni bir projeyi bir kez derleyin.** O zamana kadar formun altındaki bir satır `System.ComponentModel.Container` türünün bulunamadığını söyleyebilir. Derleme onu kaldırır.
- Kendi projenizin denetimleri de derlemeden sonra formda görünür.

## WPF veya Windows Forms programı çalıştırma {#run-a-wpf-program}

Ctrl+F5 tuşlarına basın veya **Hata Ayıkla > Hata Ayıklayıcı Olmadan Çalıştır** komutunu seçin. Program tarayıcının yeni bir sekmesinde açılır.

- Sekme açılmazsa tarayıcı onu engellemiştir. IDE sayfasında programın adıyla görünen **Show** bağlantısına tıklayın.
- Programın tüm pencereleri o tek sekmededir. Son penceresini veya sekmeyi kapattığınızda program sona erer.
- Program bu yolla sona erdiğinde değiştirdiği dosyalar IDE'ye geri gelir. IDE'den durdurursanız bu değişiklikler kaybolur.
- Arka plandaki bir sekme durur; bu yüzden hata ayıklamadığınız bir program, siz IDE'ye bakarken bekler.
- Pencereleri, projenizin adlandırdığı sürüm değil, sayfanın kendi OpenAvalon sürümü çizer.
- Windows Forms için sekme ekrandır: her formun içinde bir başlık çubuğu vardır ve formu orada taşıyabilir, boyutlandırabilir, ekranı kaplatabilir ve simge durumuna küçültebilirsiniz, ancak dışarı çıkaramazsınız. Sürükle ve bırak program içinde çalışır, başka pencerelerden veya pencerelere çalışmaz.

### WPF veya Windows Forms programında hata ayıklama {#debug-a-wpf-program}

F5'e basın. Program, IDE'nin yanına koyabileceğiniz kendi tarayıcı penceresinde açılır. Kesme noktaları, yerel değişkenler ve adımlar konsol programındaki gibi çalışır ve program durdurulmuşken programın penceresi girdi almaz. Shift+F5 programı sonlandırır ve penceresini kapatır.

**Hata Ayıkla > Duraklat**, böyle bir programı yalnızca penceresinde bir şey olduğunda, örneğin bir düğmeye tıkladığınızda durdurur.

WPF için bir F# projesinde XAML'deki bir hata yalnızca derleme çıktısındadır. **Hata Listesi** paneli yalnızca derlemenin başarısız olduğunu söyler.

## Bilgisayarınızdan bir klasör açma {#open-a-folder-of-your-computer}

1. **Dosya > Aç > Proje/Çözüm** komutunu ve ardından **Open a folder of this computer...** seçeneğini seçin. Klasörü sayfaya da bırakabilirsiniz.
2. Tarayıcı, sayfanın dosyaları görüp değiştirip değiştiremeyeceğini sorar. İzin verin.
3. Klasör artık kendi adıyla `/folders` içindedir. Projenizi orada açın.

Kaydettiğiniz diske gider ve başka programların orada değiştirdikleri sayfaya gelir. Bir dosya iki tarafta da değiştiyse OpenDevelop hangisinin tutulacağını sorar. On dosyadan fazlasını silerseniz diskte silmeden önce sorar.

- `bin`, `obj`, `.git` ve `node_modules` aktarılmaz. Bu yüzden böyle bir klasörde [Git yoktur](#git).
- Bir klasörde en fazla 20.000 dosya ve 1 GB olabilir. 100 MB'tan büyük dosyalar dışarıda bırakılır.
- Sonraki ziyarette tarayıcı izni yeniden isteyebilir.

## Dosyalarınız nerede {#where-your-files-are}

| Dosyalar | Nerede | Ne zaman gider |
|---|---|---|
| Açtığınız bilgisayar klasörü | Diskinizde | Başka herhangi bir programdaki gibi |
| Diğer her şey: yeni projeler, depo klonları, paketler, ayarlar | Bu tarayıcıda, bu bilgisayarda, bu adres için | Tarayıcının `ide.opendevelop.net` verilerini sildiğinizde veya gizli bir pencereyi kapattığınızda |

**Sitenin verilerini temizlemek, göndermediğiniz tüm commit'lerle birlikte projelerinizi ve klonlarınızı siler.** Bize ait bir sunucuda hiçbir şey saklanmaz; bu yüzden kimse onları geri getiremez ve başka bir tarayıcı veya bilgisayar onları göstermez. Commit'lerinizi `git push` ile gönderin veya projeyi zamanında diskinize kopyalayın. Bir projeyi tarayıcıdan diskinize taşımak için bilgisayarınızdan bir klasör açın ve projeyi **Terminal** panelinde kopyalayın, örneğin `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects` ile.

Tek sekme kullanın. İkincisi OpenDevelop'un başka bir sekmede açık olduğunu söyler ve değişikliklerinizi saklamaz.

## Neler çalışır {#what-works}

- C# ve Visual Basic'i tamamlama ve hata işaretleriyle düzenleyin. F#'ta yalnızca renklendirme vardır.
- C#, Visual Basic ve F#'ta koşullu kesme noktaları, adımlar, çağrı yığını, değişkenler ve özel durumlarla konsol programlarını derleyin, çalıştırın ve hata ayıklayın.
- [OpenAvalon](../ui-framework/use-openavalon.md) kullanan projelerin WPF pencerelerini tasarlayın ve C#, Visual Basic ve F#'ta [bu programları çalıştırın ve hata ayıklayın](#run-a-wpf-program). Tasarımcı F# projeleriyle denenmedi.
- C# ve Visual Basic'te [Windows Forms formlarını tasarlayın](#design-a-form) ve OpenAvalon kullanan projelerde C#, Visual Basic ve F#'ta [programları çalıştırın ve hata ayıklayın](#run-a-wpf-program).
- [Bir GitHub deposunu klonlayın](#open-a-repository) ve IDE'de ve **Terminal** panelinde [Git kullanın](#git).
- NuGet paketlerini nuget.org'dan geri yükleyin. Başka bir paket kaynağı yalnızca web sayfalarının okumasına izin veriyorsa (CORS) çalışır.
- Bütünleştirilmiş kodların içine [kaynak koda dönüştürücüyle](assemblies.md) bakın. Kodu almak için bütünleştirilmiş kodun **Source** klasörüne sağ tıklayın ve **Download Source (.zip)** seçeneğini seçin. Dosyada tüm C# dosyaları vardır, ancak proje dosyası ve kaynaklar yoktur; bu yüzden olduğu gibi derleyemezsiniz.
- **Terminal** panelini, aralarında `dotnet build` ve `dotnet run` bulunan küçük bir komut kümesiyle kullanın. Diğerlerini görmek için `help` yazın.

## Masaüstü sürümünde olup bunda olmayanlar {#what-does-not-work}

- **Programınız:** ASP.NET Core programları çalışmaz. Bir program başkalarını başlatamaz veya ağ yuvaları açamaz. `dotnet publish` yoktur: bir programı yayımlamak için masaüstü sürümünü kullanın. Projesi olmayan C# dosyaları çalışmaz.
- **Hata ayıklayıcı:** Çalışırken Yeniden Yükleme, ekleme, bellek dökümleri, **Sonraki Deyimi Ayarla**, izlemelerde lambda ve .NET'in kendisi gibi sembolü olmayan koda adımlama yoktur.
- **Testler:** **Birim Testleri** paneli onları çalıştırmaz.
- **Git:** tek sunucu [GitHub'dır](#git) ve hook, SSH ve Git LFS yoktur.
- **Araçlar:** Sohbet, C# ve F# Interactive, Android ve iOS araçları veya diğer diller için dil sunucuları yoktur. Eklenti yükleyemezsiniz.
- **SDK:** sayfanın tek bir .NET 11 SDK'sı vardır. Başka birini seçemezsiniz.

## Sistem isteyen proje dosyaları {#msbuild}

Bir projede işletim sistemi için koşullar ve başka programlar başlatan adımlar olabilir. Web sürümünde MSBuild şunu görür:

| İfade | Değer |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, `'Linux'` veya `'OSX'` ile de | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Dizin ayırıcısı `/` karakteridir. Burada `$(NETCoreSdkRuntimeIdentifier)` değerine güvenmeyin: değeri tarayıcı hakkında bir şey söylemez ve değişebilir.

Bu yüzden `'$(OS)' != 'Windows_NT'` gibi bir koşul doğrudur, ancak kabuk ve sistem komutu yoktur. Bir `Exec` görevi veya Git ya da npm gibi bir program başlatan başka bir görev, `sh` çalıştırılamadığını söyleyen MSB6003 hatasıyla başarısız olur. `ContinueOnError="true"` ile bir uyarıdır ve derleme devam eder.

Böyle bir adımı yalnızca web sürümünde dışarıda bırakmak için tarayıcıyı sorun:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

Masaüstünde adım eskisi gibi çalışır. Yukarıdaki değerleri, bu koşulu ve hatayı 26 Aralık 2026'da herkese açık sitede .NET SDK 11.0.101 ile, koşulu ayrıca adımın çalıştığı macOS'ta denetledim.

## Yalnızca güvendiğiniz kodu çalıştırın {#only-run-code-that-you-trust}

Bir program yalnızca açık çözümün dosyalarını alır. Ancak IDE ile aynı adreste çalışır ve içindeki, tarayıcının kendi işlevlerini kullanan kod, tarayıcının o adres için tuttuğu her şeyi okuyup değiştirebilir: oradaki diğer projelerinizi ve ayarları. Bu yüzden başkasının projesini masaüstündeki gibi çalıştırmadan önce inceleyin. [OpenDevelop neden bir klasöre güvenip güvenmediğinizi sorar](workspace-trust.md) sayfasına bakın.

## Durursa {#if-it-stops}

- OpenDevelop bir hata yüzünden durduğunda sayfa kendiliğinden yeniden başlar. Bu üç dakika içinde iki kez olursa **Start again** ve **Start with nothing open** seçeneklerini sunar.
- Kaydedilmiş dosyalar korunur. Kaydetmediğiniz metin, sekmeyi kapattıktan sonra da geri gelir. Geri getirilemeyen metin, adında saat olan `/home/unsaved-` adlı bir klasördedir.
- Sitenin yeni bir sürümü olduğunda sayfa bunu söyler. **Load it now** dosyalarınızı korur.

## Kendi sunucunuzu kullanma {#use-your-own-server}

[Web sürümünü kendi sunucunuza koyabilirsiniz](web-server.md), örneğin ne zaman değişeceğine kendiniz karar vermek için.

## Lisanslar ve gizlilik {#licenses-and-privacy}

Sayfanın gönderdiği her şeyin [lisanslarına](https://ide.opendevelop.net/licenses/) bakın. Git'in kendine ait bir lisansı, GPL 2, vardır ve [kaynağı da herkese açıktır](https://github.com/lextudio/web-git). Ayrıca [gizlilik sayfasına](../privacy.md#opendevelop-in-the-browser) bakın.

## Neler denendi {#what-was-tried}

23 Aralık 2026'da macOS'ta Chrome'da bir geliştirme derlemesini denedim: örnek, üç dilde derleme, çalıştırma ve kesme noktaları, bilgisayardan bir klasör, kaynak koda dönüştürücü, bir paket güncellemesi, yeniden yüklemeden sonra kaydedilmiş dosyalar ve ikinci sekme. 26 Aralık 2026'da herkese açık siteyi macOS'ta, başka bir programın parçası olan Chromium tabanlı bir tarayıcıda denedim: kesme noktası ve adımlarla C# örneği, yeni bir konsol projesi, **Terminal** panelinde komutlar ve C#'ta yeni bir WPF projesi. Penceresini XAML'de değiştirdim, değişikliği tasarımcıda gördüm, programı çalıştırdım ve bir düğmenin tıklama işleyicisinde kesme noktasıyla hata ayıkladım. Dosyalar yeniden yüklemeden sonra hâlâ oradaydı. O tarayıcı bilgisayarın klasörlerini açamıyor ve programın sekmesini kendiliğinden açmadı; bu yüzden bu ikisini herkese açık sitede denemedim.

Geliştiriciler ayrıca herkese açık sitede, Chromium tabanlı başka bir tarayıcı olan Ardia'da bir C# WPF programını çalıştırıp hata ayıkladı. F#'ta, yayımlanmadan önce hazır sitede böyle bir programı çalıştırıp hata ayıkladılar. Visual Basic'te bir WPF programında hata ayıklamadılar. Bu sayfanın geri kalanı web sürümünün kaynağından ve otomatik testleri WPF tasarımcısını ve bir WPF programının çalıştırılmasını da kapsayan geliştiricilerinden gelir. Edge, Windows ve Linux denenmedi. 27 Aralık 2026'da herkese açık sitede aynı tarayıcıda sonraki sürümü denedim: adresiyle açılan herkese açık bir depo, o sırada oturum açma gerektirmeyen `git status`, `git log` ve `git pull`, `dotnet build` ve `dotnet run` ve C#'ta derlenip formunu gösteren yeni bir Windows Forms projesi. O günün ilerleyen saatlerinde GitHub'da oturum açma etkinleştirildi ve sayfanın bunu istediğini gördüm. Oturum açmadım.

O günün akşamında herkese açık sitede Windows Forms tasarımcılı ve Git'in kendisini içeren sürümü denedim: C#'ta ve Visual Basic'te birer yeni Windows Forms projesi, **Araç Kutusu** panelinden sürüklenen bir düğmeyle ve Visual Basic'te tıklama işleyicisiyle. Tarayıcıdaki yeni bir depoda **Terminal** panelinde commit'ler, bir etiket, `git stash` ve `git rebase`, **Git Değişiklikleri**'nde bir commit ve **Git Workbench** denedim. `git push`, alt modüller, bir formdaki resimler, formda projenin denetimleri, bir Windows Forms programında hata ayıklama, kaynak koda dönüştürülmüş kodun indirilmesi veya eksiksiz bir oturum açmayı denemedim: bu kısımlar kaynağı ve geliştiricilerin testlerini izler. Oturum açmayı ve göndermeyi yalnızca benzetilmiş bir GitHub ile denediler.

Ekran boyutları, geliştiricilerin 28 Aralık 2026'daki bir testinden gelir: herkese açık sitede Ardia'da tüm panelleri açık yeni bir WPF projesi. Windows Forms tasarımcısı ve tek başına bir C# dosyası farklı boyutlarda sınanmadı.
