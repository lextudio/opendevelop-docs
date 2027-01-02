# Aspire

[Aspire](https://aspire.dev/), tek bir C# projesi olan **AppHost** üzerinden bir dizi hizmeti başlatır. Aspire eklentisi bu tür uygulamaları oluşturur ve kendi `aspire` komut satırı aracınızla OpenDevelop'tan çalıştırır.

> **Yeni ve önizleme.** Eklenti, [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) deposunun `v6.0.2` yayınının bir parçasıdır ve OpenDevelop 6.0.0 ve sonrasıyla çalışır. [Ek eklentiler](extra-addins.md) sayfasında anlatıldığı gibi **Eklenti Yöneticisi**'nden yükleyin.

## Gereksinimler {#what-you-need}

- **Aspire CLI**. [Nasıl yükleneceğine](https://aspire.dev/get-started/install-cli/) bakın. Ben 17.0.2 sürümünü kullandım.
- .NET SDK.
- Docker veya Podman yalnızca Redis önbelleği gibi kapsayıcılarda çalışan kaynaklar için.

OpenDevelop `aspire` komutunu sırasıyla **Araçlar > Seçenekler > Araçlar > Aspire** yolunda, ardından `OD_ASPIRE` değişkeninde, sonra `PATH` içinde ve olağan yükleme klasörlerinde arar. CLI, **Araçlar > Seçenekler > .NET SDK** altında seçtiğiniz .NET SDK'sını kullanır. Güvenmediğiniz bir klasörde **Add Aspire Support**, **Çalıştır** ve **Add an Integration** çalışmaz.

## Aspire ile başlama {#start-with-aspire}

**Yeni bir uygulama.** **Dosya > New Aspire App...** komutunu veya Aspire penceresindeki aynı düğmeyi seçin. Bir klasör ve ad verin. OpenDevelop Aspire başlangıç çözümünü (bir AppHost, hizmet varsayılanları, bir web ön ucu ve bir API) oluşturur, açar ve AppHost'u başlangıç projesi yapar. İlk kez yapıldığında şablonlar da indirilir.

**Var olan bir çözüm.** Çözümün veya bir web projesinin bağlam menüsünden **Add Aspire Support...** komutunu seçin ve Aspire'ın başlatacağı projeleri belirleyin. Çözüme yeni bir AppHost projesi eklenir ve başlangıç projesi olur. Çözümde zaten bir AppHost varsa projeler ona eklenir. Hizmet projeleriniz değiştirilmez. Bir hizmeti diğerine bağlamak için AppHost kaynağında `WithReference` öğesini kendiniz kullanın.

## F5 ile çalıştırma {#run-with-f5}

Başlangıç projesi AppHost iken **F5**, AppHost'u ve .NET hizmetlerini `aspire` komutu olmadan IDE'den başlatır. Kapsayıcılar ve diğer programlar yine Aspire tarafından başlatılır.

- Hata ayıklayıcı, kesme noktası olan veya kesme noktası olan bir kitaplığı kullanan her hizmete programın başlangıcından itibaren eklenir. AppHost'ta kesme noktası varsa AppHost'ta da hata ayıklar. Hiç kesme noktası yoksa hiçbir şeyde hata ayıklanmaz ve Aspire penceresi bunu söyler.
- Yalnızca tek bir projede hata ayıklamak için Aspire penceresinde ona sağ tıklayın ve **Debug This Project on F5** komutunu seçin.
- Birden fazla programda hata ayıklanıyorsa [Birkaç programda hata ayıklama](debugging.md#debug-several-programs) bölümüne bakın.
- **Ctrl+F5** her şeyi hata ayıklayıcı olmadan çalıştırır. **Shift+F5** AppHost'u ve bütün hizmetleri durdurur.
- Çözüm dışındaki bir hizmet veya tek bir C# dosyası çalışır, ancak hata ayıklanmaz.
- Tarayıcı kendiliğinden açılmaz. Aspire penceresinde **Open the Aspire Dashboard** komutunu kullanın.
- AppHost'un çıktısı Çıktı panelinde **Aspire** kategorisindedir. AppHost'ta hata ayıklarsanız Hata Ayıklama çıktısında da panonun oturum açma belirteciyle birlikte bulunur. O çıktıyı paylaşmadan önce belirteci silin.

## Aspire penceresi {#the-aspire-window}

**Araçlar > Aspire...** ile açın. Araç çubuğunun altındaki satır CLI sürümünü, AppHost'u ve çalışıp çalışmadığını gösterir.

| Düğme veya menü öğesi | Ne yapar |
|---|---|
| **Çalıştır** | Terminalde `aspire run` çalıştırır. Ardından liste kaynakları durumları, sağlıkları ve uç noktalarıyla gösterir. |
| **Durdur** | AppHost'u ve kaynaklarını durdurur. |
| **Attach the Debugger** | Seçili .NET projesine eklenir. Kesme noktaları programın başlangıcından değil, o andan itibaren çalışır. |
| **Follow the Selected Resource's Logs** | Günlükleri içeren bir Terminal sekmesi açar. |
| **Add an Integration** | Terminalde `aspire add` çalıştırır. |
| **Check Environment** | `aspire doctor` çalıştırır ve sonucu bir iletide gösterir. |
| **Open the Aspire Dashboard** | Panoyu tarayıcınızda açar. |

Bir kaynağın bağlam menüsü onu tarayıcıda da açabilir ve başlatabilir, durdurabilir, yeniden başlatabilir veya yeniden derleyebilir.

## HTTPS geliştirme sertifikası {#the-https-development-certificate}

**Çalıştır**, bilgisayarınızın neye güvendiğini asla değiştirmez. Terminal, HTTPS geliştirme sertifikasına güvenilmediğini söylüyorsa ve ona güvenmek istiyorsanız bunu kendiniz çalıştırın. Sisteminiz parolanızı ister.

```bash
aspire certs trust
```

## Gizli bilgiler {#secrets}

`aspire describe` komutu, gizli bilgiler dahil her kaynağın bütün ortamını yazdırır. Çıktısını bir hata bildirimine kopyalamadan önce okuyun.

## Neler denendi {#what-was-tried}

Apple silicon işlemcili macOS'ta, 6.0.0'ın bir test sürümü ve Aspire CLI 17.0.2 ile, kapsayıcı çalışma zamanı olmadan, IDE'nin otomasyonu aracılığıyla. Denetimler `tests/check-aspire.py` içindedir.

- İki web projeli bir çözümde **Add Aspire Support**, **Çalıştır**, hata ayıklayıcıyı ekleyip bir kesme noktasında durma ve **Durdur**.
- **Dosya > New Aspire App**, fareyle tıklanarak değil komut olarak çalıştırıldı.
- **Follow Logs** ve **Add an Integration** Terminal sekmelerini açtı. Günlükleri okumadım veya bir tümleştirme eklemedim.

Sonraki bir test sürümünde, iki hizmetin her birinde bir kesme noktasıyla F5 de denendi: ikisinde de hata ayıklandı, kendi satırlarında durdular ve **Durdur** onları sonlandırdı. [F5 ile çalıştırma](#run-with-f5) bölümünün geri kalanı denenmedi.

Denenmeyenler: yeni uygulama düğmesi, tek bir projenin menüsü, pano ve uç nokta düğmeleri, **Check Environment** sonucu, tek tek kaynakları başlatma ve durdurma, seçenekler sayfası, kapsayıcılardaki kaynaklar, Windows ve Linux.
