# Kullanıcı arabirimi çerçevesi

OpenAvalon, tanıdık bir WPF programlama modelini masaüstü, mobil ve tarayıcı hedeflerine getirir. OpenDevelop'un kendisi, WPF tabanlı IDE'sini Windows, macOS ve Linux'ta çalıştırmak için OpenAvalon kullanır. OpenAvalon paketleri önizleme sürümleridir; bir yayın planlamadan önce uygulamanızı her hedefte sınayın.

Her platformda neler sunduğu için [OpenAvalon'u keşfedin](/tr/openavalon/).

## Buradan başlayın {#start-here}

1. [İlk OpenAvalon programınız](first-program.md): küçük bir program oluşturun ve sisteminizde çalıştırın.
2. [WPF veya Windows Forms programını taşıma](migrating.md): mevcut bir projeyi adım adım değiştirin.
3. [OpenAvalon](openavalon.md): XAML derlemesi, mobil ve tarayıcı ana bilgisayarları, erişilebilirlik ve yazdırma dahil neler sunduğu.
4. [OpenAvalon paketlerini kullanma](use-openavalon.md): paket kaynağını ekleyin ve XAML kaynak üretecini açın.

## Nelerden oluşur {#what-it-is-made-of}

OpenAvalon, WPF programlarını ve Windows Forms programlarını Windows, macOS ve Linux'ta, WPF programlarını ise iOS, Android ve tarayıcıda, WebAssembly içinde çalıştırır. Bir program WPF, Windows Forms veya ikisini birden kullanabilir. Altlarındaki grafik altyapısı Metal, Vulkan veya Direct3D 12 ile, tarayıcıda ise WebGPU ile çizer. Parçaları normalde kendiniz seçmezsiniz: `OpenAvalon.Sdk` onları getirir.

OpenAvalon'un bakımını, OpenDevelop gibi LeXtudio yapar. Kendi kodu [MIT Lisansı](https://github.com/lextudio/openavalon/blob/main/LICENSE) kullanır; [üçüncü taraf bildirimleri](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) içerdiği projeleri ve lisanslarını listeler.

## Nereden geliyor {#where-it-comes-from}

OpenAvalon, Wiesław Šoltés'in üç açık kaynak projesinin kodunu bir araya getirir: LibreWPF, LibreWinForms ve ProGPU. MIT lisanslıdırlar ve onlar için minnettarız. LeXtudio kendi tasarım çalışmalarını ve yamalarını ekler, bu projelerdeki yeni çalışmaları alır, değişikliklerini onlara geri sunar ve birbirine uyan paketler yayınlar.

## Microsoft'un WPF ve Windows Forms'u ile karşılaştırma {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Sistemler | Windows | Windows, macOS ve Linux |
| Durum | Desteklenen ürün | Önizleme |
| .NET SDK'nın parçası | Evet | Hayır, proje dosyası `OpenAvalon.Sdk` paketini adlandırır |
| Yazdırma ve erişilebilirlik | Evet | Dağıtıma ve platforma göre değişir; [OpenAvalon](openavalon.md) sayfasına bakın |

OpenDevelop ikisiyle de çalışır. Yeni bir proje için, program önce Windows için olsa da `OpenAvalon.Sdk` ile başlamayı düşünün: OpenDevelop ile en iyi o çalışır. Proje şablonları dahildir, tasarım görünümü Windows, macOS ve Linux'ta çalışır ve program sonradan diğer sistemlerde çalışabilir. Nasıl başlanacağını [İlk OpenAvalon programınız](first-program.md) gösterir.

Önizleme yerine desteklenen bir ürüne gereksiniminiz varsa Microsoft'un sürümünü seçin. Onu kullanan bir projenin tasarım görünümü yalnızca Windows'ta kullanılabilir.

## Yardım alma {#getting-help}

İster IDE ister OpenAvalon hakkında olsun, sorular, fikirler ve hata bildirimleri [OpenDevelop'taki GitHub issue'ları](https://github.com/lextudio/OpenDevelop/issues) olarak memnuniyetle karşılanır. Paket sürümünü, işletim sistemini ve mimariyi ve sorunu yeniden üreten küçük bir programı ekleyin.
