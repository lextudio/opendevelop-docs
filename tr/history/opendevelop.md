# OpenDevelop, 2026'dan bu yana

## Yeniden başlangıç {#the-restart}

LeXtudio, SharpDevelop'u 3 Temmuz 2026'da çatalladı. Lex Li'nin aynı gün yaptığı ilk commit, ilk projeleri .NET 11'e taşıdı ve Windows Forms'u kaldırmaya başladı. Çatal bütün git geçmişini korur; bu yüzden SharpDevelop ekibinin çalışması içinde hâlâ görülebilir.

Sürüm numaraları da devam eder: OpenDevelop'un ilk yayını, SharpDevelop 5.1'den sonra 5.2 idi.

OpenDevelop, MonoDevelop'u değil SharpDevelop'u sürdürür. MonoDevelop kolu dotdevelop'ta ayrı olarak devam eder; [MonoDevelop, ayrı bir kol](sharpdevelop.md#monodevelop-a-separate-line) bölümüne bakın.

O kolu canlı tutmanın zorlukları 2026'daki yeniden başlangıçtan önce başlamıştı. Microsoft, herkese açık MonoDevelop deposunun geliştirilmesini Ocak 2020'de sona erdirdi ve topluluk onu dotdevelop olarak sürdürdü. Microsoft daha sonra 2023'te Visual Studio for Mac'in emekliye ayrılacağını duyurdu; destek 2024'te sona erdi ([Microsoft duyurusu](https://devblogs.microsoft.com/visualstudio/visual-studio-for-mac-retirement-announcement/)). Bunlar ayrı olaylardı, ancak bu araç ailesine bel bağlayan geliştiricileri giderek daralan bir yolla karşı karşıya bıraktı. Lex Li, SharpDevelop kod tabanına dönmeden önce dotdevelop üzerinde çalıştı. Onun [GTK modernizasyonu][gtk3] yarım kaldı ve Mono bağımlılığı da MSBuild'i güncellemeyi zorlaştırdı. Hata ayıklayıcı başka bir kısıttı: Microsoft, vsdbg lisansını belirli ürünlerle sınırlamıştı; bu yüzden 2019'da Samsung'un açık kaynaklı netcoredbg'sini MonoDevelop'a bağladı ([kendi anlatımı](https://docs.lextudio.com/blog/samsung-net-core-debugger-and-monodevelop-80a6ea4bcab3); [lisans açıklaması](https://github.com/dotnet/vscode-csharp/wiki/Microsoft-.NET-Core-Debugger-licensing-and-Microsoft-Visual-Studio-Code/92597c4403226d34c6ce92f887e090baf4411991)).

## UnoDevelop ve Project Roma {#unodevelop-and-project-roma}

LeXtudio'nun daha önceki iki denemesi WPF yerine [Uno Platform](https://platform.uno) kullandı. Başladıklarında macOS ve Linux için açık kaynaklı bir WPF yoktu:

- [Project Roma][roma], ILSpy ve Uno Platform üzerine kurulu, Windows ve macOS için bir bütünleştirilmiş kod tarayıcısı ve kaynak koda dönüştürücüydü. 13 Ağustos 2026'da arşivlendi ve yerini OpenDevelop'un aldığı belirtildi. Simgesi artık [OpenDecompile](../tools/opendecompile.md) simgesidir.
- [UnoDevelop][unodevelop], Temmuz 2026'da başlatılan, SharpDevelop'un Uno Platform'a taşınmasıydı. MonoDevelop'tan (T4 ve NuGet eklentileri) ve XAML Studio'dan MIT lisanslı kod da kullandı. 30 Ağustos 2026'da arşivlendi.

Wiesław Šoltés, LibreWPF'i 4 Temmuz 2026'da duyurdu ([duyuru][librewpf-announce]). Bununla SharpDevelop'un WPF kullanıcı arabirimi kalabildiği için OpenDevelop, SharpDevelop'u LibreWPF'e taşıdı ve birkaç hafta boyunca iki proje yan yana yürüdü. UnoDevelop'un [eşitleme defterinde][unosync] "Kullanıcı arabirimi içermeyen hizmetleri ve sözleşmeleri önce OpenDevelop'a taşı, sonra UnoDevelop'a geri bağla" kuralı vardır. Microsoft.Testing.Platform ile birim testlerini bulan ve çalıştıran hizmetler OpenDevelop'a böyle geldi ve kullanıcı arabirimi olmayan diğer hizmetler de aynı yolla paylaşıldı. UnoDevelop sona erdiğinde bu çalışma OpenDevelop'ta kaldı.

## Platformlar arası hale gelme {#becoming-cross-platform}

SharpDevelop bir Windows programıydı, çünkü WPF yalnızca orada çalışır. OpenDevelop, WPF ve Windows Forms'u bu sistemlere getiren [LibreWPF](https://github.com/wieslawsoltes/LibreWPF) ve [LibreWinForms](https://github.com/wieslawsoltes/LibreWinForms) ile macOS ve Linux'ta çalışır; [Kullanıcı arabirimi çerçevesi](../ui-framework/README.md) sayfasına bakın.

LibreWPF ve LibreWinForms, Wiesław Šoltés'in projeleridir. LibreWPF; yerleşim, denetimler, bağlama ve XAML gibi WPF'nin yönetilen kısmını korur ve yalnızca Windows'a özgü oluşturmayı, WebGPU ile çizen [ProGPU][progpu] ile değiştirir ([LibreWPF README][librewpf-arch]). İlk sürümlerde bir IDE'nin hemen karşılaştığı pek çok hata vardı. Temmuz 2026'da Lex Li, diğerlerinin yanında, macOS'ta açılmayan alt menüleri ([#1][lw1]), eksik simgeleri ([#12][lw12]), yerleştirme pencerelerini ([#26][lw26]) ve pencere odağını ([#43][lw43]) bildirdi. LeXtudio bu tür hataları kendi dalında düzeltti ve üst kaynağa düzeltmeler önerdi; Wiesław Šoltés, örneğin 12 Ağustos 2026'da ProGPU'da bir çizgi ölçekleme düzeltmesini ([#86][pg86]) ve 11 Ekim 2026'da LibreWPF'te macOS için Çince, Japonca ve Korece yazı tipi yedeklemesini ([#262][lw262]) birleştirdi. Ağustos 2026'da Lex Li, LeXtudio'da [OpenAvalon][openavalon]'u başlattı. OpenAvalon; LibreWPF, LibreWinForms ve ProGPU kaynaklarını eşgüdümler ve OpenDevelop'un kullandığı, sürümleri uyumlu bir OpenAvalon paket kümesi yayımlar. OpenAvalon dalındaki değişiklikler üst kaynak LibreWPF'in parçası değildir.

Diğer bölümlerin yerini .NET dünyasının bugün kullandığı araçlar aldı:

- C# ve Visual Basic'i anlamak için NRefactory yerine Roslyn;
- eski test çalıştırıcıları yerine Microsoft.Testing.Platform;
- eski hata ayıklayıcı yerine Debug Adapter Protocol üzerinden SharpDbg;
- kendi işlemlerinde çalışan tasarımcılar; böylece birindeki bir hata IDE'yi durdurmaz.

Microsoft Roslyn'i açık kaynak yaptıktan sonra MonoDevelop da NRefactory'den Roslyn'e geçmişti (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, bölüm 16; Çince).

[SharpDbg][sharpdbg], Matt Parker'ın tamamen C# ile yazdığı, Windows, macOS ve Linux için açık kaynaklı bir .NET hata ayıklayıcısıdır. Aralık 2025'te kendi IDE'si SharpIDE için başlatıldı ve değişkenleri `DebuggerDisplay` ile `DebuggerTypeProxy` kullanarak gösterir. OpenDevelop, LeXtudio'nun kendi değişikliklerini içeren [çatalını](https://github.com/lextudio/sharpdbg) kullanır. LeXtudio'nun, hata ayıklanacak programı başlatan ilk değişikliği 25 Ocak 2026'da SharpDbg'ye birleştirildi ([#6][sd6]); Matt Parker sonraki birkaç değişikliği ana dalda kendisi gerçekleştirdi ([bir örnek][sd65]).

SharpIDE ve özgün SharpDbg ayrı projeler olarak kalır. LeXtudio'nun SharpDbg çatalı, mobil hata ayıklama ve karma yönetilen/yerel hata ayıklama dahil OpenDevelop için özellikler ekledi. Bakımcıları kendi önceliklerini seçer; [üst kaynak deposu](https://github.com/MattParkerDev/sharpdbg) ile [çatalın](https://github.com/lextudio/sharpdbg) geçmişleri ayrıdır.

Kaynak koda dönüştürücü, SharpDevelop ekibinin bir parçası olarak başlayan ILSpy ekibinin çalışması olan ILSpy motorudur.

Bazı bölümler, bir zamanlar SharpDevelop'tan yola çıkan MonoDevelop projesinden geldi. README, OpenDevelop'un üzerine kurulduğu projeler arasında MonoDevelop'u ve Visual Studio for Mac'i sayar ([README][readme]); [üçüncü taraf bildirimleri][notices] de her paketi lisansıyla birlikte belirtir. Xamarin'in Visual Studio for Mac'e de getirdiği Visual Studio düzenleyici API'si (*.NET 传奇*, cilt 1, bölüm 16), Microsoft'un MIT lisanslı kaynaklarından derlenir; neyin hâlâ eksik olduğunu bir [teknik not][editor-gap] listeler. Yerleştirme pencereleri, Adolfo Marinucci'nin oluşturduğu [AvalonDock][avalondock]'u, ayrı olarak bakımı yapılan bir çatalda kullanır.

## Daha geniş bir açık platform {#a-broader-open-platform}

WPF çalışma alanını korumak yalnızca başlangıçtı. OpenAvalon artık bir `OpenAvalon.Sdk` ve eşleşen önizleme paketleri yayımlıyor ve isteğe bağlı bir XAML kaynak üreteci ekliyor. Örnekleri arasında bir macOS ARM64 Native AOT uygulaması vardır. Proje hem sonuçları hem de bu AOT alt kümesinin dışında kalan özellikleri kayda geçirir ([OpenAvalon README][openavalon]).

OpenDevelop, T4 bileşenleri gibi MonoDevelop çalışmalarını yeniden kullanır ve açık Microsoft projeleri üzerine kuruludur: Roslyn, Visual Studio düzenleyici API'si ve [CPS shim'leriyle .NET proje sistemi](https://github.com/lextudio/cps-shims). Hata ayıklayıcıları Debug Adapter Protocol ile bağlar. İsteğe bağlı [HTML dil sunucusu](../manual/html-intellisense.md) VS Code ailesinden gelir ve ayrıca yüklenir. Bunlar kendi yazarları, sürümleri ve lisansları olan ayrı projelerdir; Visual Studio'nun tamamının açık kaynak olduğu iddia edilmiyor. SharpDevelop çalışma alanıyla birlikte bunlar, projeye yalnızca eski IDE'yi taşımaktan çok daha geniş bir temel verdi ([üçüncü taraf bildirimleri][notices]; [düzenleyici API'si çalışması][editor-gap]).

Çalışma masaüstünün ötesine geçti. Aralık 2026'da belgelendiği üzere OpenDevelop'un bir [Chromium tarayıcı önizlemesi](../features/mobile-and-web.md) vardır; IDE'nin iPad ve Android tabletler için derlemeleri ise geliştirme aşamasındadır. Bu, masaüstü IDE'sini iOS ve Android *için* uygulama derleyip hatalarını ayıklamakta kullanmaktan ayrıdır ([mobil geliştirme](../features/mobile.md)). Geliştirme ayrıca C# ve XAML Çalışırken Yeniden Yükleme ile [karma yönetilen/yerel hata ayıklama](../manual/debugging.md#native-code) getirdi; ikincisi Windows x64 için belgelenmiştir ve bu kipte Çalışırken Yeniden Yükleme'yi devre dışı bırakır. Çalışırken Yeniden Yükleme, hedefe ve yapılandırmaya bağlıdır; tarayıcı önizlemesi onu desteklemez. Tablet ve tarayıcı yollarının, bağlantılı sayfalarda kayıtlı kendi yayın ve sınama sınırları vardır.

Lex Li ayrıca LibreWPF çatalının bakımını yaparak ve yayınları OpenDevelop ile birlikte eşgüdümleyerek OpenAvalon'un gelişimine öncülük ediyor. Bu, IDE'yi ve kullanıcı arabirimi temelini birlikte değiştirmeyi mümkün kılıyor. Onun için bu bir açıklık tercihidir: geliştiriciler, araçlarının dayandığı katmanları inceleyebilmeli, uyarlayabilmeli ve bakımını yapabilmelidir. Ona göre bu, OpenDevelop ekosistemine Avalonia'nın ticari ekosistemine bel bağlamaktan daha fazla özgürlük ve esneklik kazandırır. Avalonia'nın kendisi MIT lisanslıdır, ekosistemi ise ticari araçlar içerir; tek tek ürünlerin kendi lisansları vardır. OpenDevelop'un yanıtı, açık bir IDE'yi, hata ayıklayıcıyı ve kullanıcı arabirimi temelini bir araya getirirken bunların süregelen bakımının sorumluluğunu da üstlenmektir.

Bu birleşim, .NET ekosistemindeki uzun süredir var olan bir boşluğu ele alır. OpenDevelop'tan önce de açık kaynaklı bileşenler vardı: Samsung'un [netcoredbg](https://github.com/Samsung/netcoredbg)'si bir .NET hata ayıklayıcısı sunuyordu, MonoDevelop ve dotdevelop gibi projeler de IDE kolunu ileri taşıdı. Ancak incelenebilir bir hata ayıklayıcı ve kullanıcı arabirimi temeli olan eksiksiz, modern, platformlar arası bir .NET IDE'si derleyip sürdürmek zor olmaya devam etti; Microsoft'un hata ayıklayıcısı ise yukarıda söylendiği gibi yalnızca belirli ürünler içindir. SharpDbg ve OpenDevelop bu önceki çalışmanın üzerine kurulur ve boşluğu birlikte doldurmaya yardım eder: biri bağımsız olarak gelişebilen bir hata ayıklayıcı sağlar, diğeri onu düzenleyici, proje sistemi ve tasarımcıların yanında bir IDE'ye getirir.

Netcoredbg'nin hızı da bir kaygı haline geldi. Lex Li'nin değerlendirmesine göre gelişimi yavaşlamıştı; 2026'nın sonlarında varsayılan dalların geçmişine bakıldığında, listelenen son netcoredbg commit'i 19 Haziran, SharpDbg'ninki ise 15 Aralık tarihliydi ([netcoredbg](https://github.com/Samsung/netcoredbg/commits/master/); [SharpDbg](https://github.com/MattParkerDev/sharpdbg/commits/main/)). Bu tarihler o noktadaki herkese açık commit'leri anlatır; farkın nedenlerini veya iki projeden birinin sona erdiği ilanını değil. LeXtudio'nun SharpDbg çatalı OpenDevelop'u desteklemek için ayrı olarak devam etti.

Bu açıklık pratik bir gereksinime yanıt verir. Bir IDE'ye bağımlı olan bir ekibin, onu çalıştırmanın bir yolundan fazlasına gereksinimi vardır: bir platform değiştiğinde veya bir kusur işini engellediğinde, sorunu anlayıp aracı kullanılabilir tutmak için bir yola gereksinim duyar. OpenDevelop ve açık temelleriyle geliştiriciler kodu inceleyebilir, bir düzeltme önerebilir veya geçerli lisanslar altında kendi değişikliklerini sürdürebilir. İş yine de insan ve sınama gerektirir ve bir üst kaynak bakımcısı her katkıyı kabul etmek zorunda değildir. Ama harekete geçebilme olanağı aracın değerinin bir parçasıdır, ek bir özellik değil.

Visual Studio, Rider ve C# Dev Kit'in kendi ürün koşulları vardır; C# Dev Kit, açık kaynaklı VS Code kaynağından ve Microsoft'un C# uzantısından ayrıdır ([C# Dev Kit SSS](https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq)). OpenDevelop, açık biçimde bakımı yapılabilen, açık bir hata ayıklayıcı ve kullanıcı arabirimi temeliyle desteklenen bir .NET IDE'si masaüstü, mobil ve tarayıcı geliştirmede hâlâ bir gereksinim olduğu için vardır.

## Yayınlar {#releases}

| Sürüm | Tarih | Başlıca değişiklikler |
|---|---|---|
| 5.2 | 13 Ağustos 2026 | macOS ve Linux, Roslyn, yeni test platformu, ILSpy tümleştirmesi |
| 5.3 | 21 Ağustos 2026 | HTML, CSS, JavaScript ve TypeScript; kendi işlemlerinde çalışan tasarımcılar; Visual Studio düzenleyici API'si |
| 5.4 | 28 Ağustos 2026 | Eklentiler için bir SDK; MewUI ve GTK 4 için tasarımcılar |
| 5.5 | 2 Eylül 2026 | Deneysel Windows derlemeleri |
| 5.6 | 17 Ekim 2026 | Tasarımcı iyileştirmeleri, WPF için daha iyi bir XAML ayrıştırıcısı |
| 5.7 | 30 Ekim 2026 | Tümleşik terminal; x64 ve ARM64 için Linux paketleri |
| 5.8 | 12 Kasım 2026 | Başlatma profilleri, Android ve iOS uygulamalarında hata ayıklama, Cihaz Yöneticisi, yeni bir NuGet penceresi |
| 5.9 | 15 Kasım 2026 | .NET 11 üzerinde çalışır; sonraki güncelleştirmeler Razor, `.editorconfig` ve OpenMono yazı tiplerini ekledi |
| 6.0 | Aralık 2026 | Yeni bir [eklenti API'si](../extensibility/README.md); SharpDevelop'tan devralınan eklenti API'si kullanım dışı |

[Yayınlar sayfasında](https://github.com/lextudio/OpenDevelop/releases) her yayının notları vardır.

6.0, OpenDevelop'un ILSpy'ı kullanma biçimini değiştirdi: bir bütünleştirilmiş kod **Projeler** panelinde salt okunur bir proje olarak açılır ve kaynak koda dönüştürülmüş kodda kesme noktaları koyabilirsiniz (bir yayın adayının [sürüm notları][rc10]). Bu notlar sınırlarını da listeler. .NET 11 çalışma zamanı gerekir ve bir .NET 10 projesi için seçeneklerde bir .NET 10 SDK'sı seçilmiş olmalıdır. Linux'ta "birçok sorun olabilir". Kaynak koda dönüştürülmüş bir .NET Standard bütünleştirilmiş kodundan kaydedilen projenin derlenmeden önce elle değiştirilmesi gerekebilir. **Projeler** paneli bütünleştirilmiş kodun ad alanlarını, türlerini ve üyelerini listeler ([Kaynağı olmadan bir bütünleştirilmiş kodu okuma](../manual/assemblies.md)). README, OpenDevelop'un "henüz Visual Studio veya Rider'ın tam bir alternatifi olmadığını" belirtir ([README][readme]).

## İnsanlar ve araçlar {#people-and-tools}

OpenDevelop'u LeXtudio'da Lex Li başlattı, ancak üzerinde çalıştığı şeylerin çoğu başkalarının çalışmasıdır: SharpDevelop ekibi, MonoDevelop ve Visual Studio for Mac geliştiricileri, ILSpy ekibi, LibreWPF, LibreWinForms ve ProGPU için Wiesław Šoltés, SharpDbg için Matt Parker ve Roslyn ekibi. Her projenin kendi lisansı ve kendi bakımcıları vardır.

Çalışmada yapay zekâ kodlama araçları kullanılır. Geliştirme, Claude for Open Source programı aracılığıyla Anthropic tarafından desteklenir ([README][readme]) ve bazı commit'ler Claude'u ortak yazar olarak belirtir; örneğin AvalonDock'un döndürülmüş otomatik gizlenen sekmelerinin tıklamalara yanıt vermesini sağlayan bir ProGPU düzeltmesi ([commit][pg-claude]). Böyle bir satır, bir aracın yardım ettiğini gösterir; her satırı kimin yazdığını göstermez. Araçlar, tanıdık olmayan kodu okumayı ve değişiklikleri denemeyi hızlandırır; yönü insanlar belirler, sonucu insanlar inceler ve sınar.

[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[roma]: https://github.com/lextudio/project-roma
[unodevelop]: https://github.com/lextudio/UnoDevelop
[unosync]: https://github.com/lextudio/UnoDevelop/blob/main/docs/opendevelop-sync.md
[librewpf-announce]: https://x.com/wieslawsoltes/status/2073524516890763292
[progpu]: https://github.com/wieslawsoltes/ProGPU
[librewpf-arch]: https://github.com/wieslawsoltes/LibreWPF/tree/3ca935d5
[lw1]: https://github.com/wieslawsoltes/LibreWPF/issues/1
[lw12]: https://github.com/wieslawsoltes/LibreWPF/issues/12
[lw26]: https://github.com/wieslawsoltes/LibreWPF/issues/26
[lw43]: https://github.com/wieslawsoltes/LibreWPF/issues/43
[pg86]: https://github.com/wieslawsoltes/ProGPU/pull/86
[lw262]: https://github.com/wieslawsoltes/LibreWPF/pull/262
[openavalon]: https://github.com/lextudio/openavalon
[sharpdbg]: https://github.com/MattParkerDev/sharpdbg
[sd6]: https://github.com/MattParkerDev/sharpdbg/pull/6
[sd65]: https://github.com/MattParkerDev/sharpdbg/pull/65
[readme]: https://github.com/lextudio/OpenDevelop
[notices]: https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md
[editor-gap]: https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/vs-editor-api-gap.md
[avalondock]: https://github.com/Dirkster99/AvalonDock
[rc10]: https://github.com/lextudio/OpenDevelop/releases/tag/v6.0.0-rc10
[pg-claude]: https://github.com/wieslawsoltes/ProGPU/commit/e18f2586c0487d6455e8a63b4663f0827b815e57
