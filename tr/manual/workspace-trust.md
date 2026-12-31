# OpenDevelop neden bir klasöre güvenip güvenmediğinizi sorar

Kendisi için yeni olan bir klasörden bir çözüm açtığınızda OpenDevelop o klasöre güvenip güvenmediğinizi sorar. Bu sayfa nedenini açıklar. Nasıl yanıtlanacağı [İlk projeniz](first-project.md#open-a-project-you-already-have) sayfasındadır.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Var olan bir projenizi açın](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Bir projeyi açmak kodunu çalıştırabilir {#opening-a-project-can-run-its-code}

Bir çözüm metinden fazlasıdır. Bir IDE'nin onunla yaptığı birkaç şey, çözümle birlikte gelen kodu yürütür:

| İş | Klasördeki kodu çalıştırmasının nedeni |
|---|---|
| Geri yükleme ve derleme | MSBuild, proje dosyalarının adlandırdığı hedefleri ve görevleri çalıştırır |
| Kod analizi | Roslyn çözümleyicileri ve kaynak üreteçleri IDE'ye yüklenir |
| Çalıştırma, hata ayıklama ve test | Program ve testleri başlatılır |
| Tasarımcılar | Tasarım görünümü projenin bütünleştirilmiş kodlarını yükler ve denetimlerinin oluşturucularını çalıştırır |
| Dil hizmetleri | Tamamlama ve hatalar başvuruları gerektirir; bu da dil ana bilgisayarlarını başlatır |
| Terminal | Klasörde bir kabuk başlar |

Bu yüzden bilinmeyen bir kaynaktan gelen bir klasör, bunlardan biri başlar başlamaz bilgisayarınızda her şeyi yapabilir.

## Kısıtlı Mod {#restricted-mode}

Klasöre güvenmiyorsanız OpenDevelop çözümü Kısıtlı Modda açar. Yukarıdaki işlerin hiçbiri çalışmaz: dosyaları yalnızca dilbilgisinin renkleriyle okuyup düzenleyebilirsiniz ve hiçbir şey derlenmez veya başlatılmaz. Terminal bunu durum çubuğunda söyler. **Paketleri Geri Yükle** ve **Hata Ayıklayıcı Olmadan Çalıştır** da güveni denetler.

Güven kararı klasörü ve altındaki her şeyi kapsar. OpenDevelop, çok fazla şeyi kapsayacağı için tüm bir sürücüye veya kullanıcı klasörünüze güvenmenize izin vermez.
