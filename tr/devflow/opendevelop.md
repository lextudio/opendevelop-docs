# OpenDevelop'u otomatikleştirme

OpenDevelop bir DevFlow ajanı barındırır. Bir betik IDE'yi başlatabilir, bir proje açabilir, derleyebilir ve sonucu okuyabilir. OpenDevelop belgeleri, ekran görüntülerini almak ve el kitabında adı geçen her menü komutunun ve kısayolun var olduğunu denetlemek için bunu kullanır. Betikler [belge deposunun](https://github.com/lextudio/opendevelop-docs) `tests` klasöründedir.

## IDE'yi bir betik için başlatma {#start-the-ide-for-a-script}

Programı şu ayarlarla başlatın:

| Ayar | Neden |
|---|---|
| Ortam değişkeni `DEVFLOW_AGENT_PORT=<port>` | Ajanın bağlantı noktası. Varsayılan 9299'dur. |
| Ortam değişkeni `OD_TEST_MODE=1` | Açılış ekranını ve ilk çalıştırma sorularını atlar. |
| Argüman `-configdir:<folder>` | Ayarlar için yeni bir klasör; böylece kendi ayarlarınız ne okunur ne de değiştirilir. |
| Argüman `-addindir:<folder>` | Bir klasörden bir eklenti daha yükler. İsteğe bağlıdır. |

Boş bir bağlantı noktası seçin, ajan `GET /api/v1/agent/status` isteğine yanıt verene kadar bekleyin ve birkaç saniye daha bekleyin: başlatma sırasında gelen bir istek IDE'yi engelleyebilir.

## IDE'nin eylemleri {#actions-of-the-ide}

IDE 500'den fazla özel eylem sunar. `GET /api/v1/invoke/actions` bunları listeler. Adları `od.` ile başlar. Bu sayfalarda kullanılanlardan bazıları:

| Eylem | Ne yapar |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Yeni Proje penceresini açar, doldurur ve gönderir. |
| `od.open-solution`, `od.open-file` | Bir çözüm ve bir dosya açar. |
| `od.build-solution` | Derler ve hataları döndürür. |
| `od.run-project`, `od.run-output` | Başlangıç projesini çalıştırır ve konsol çıktısını okur. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Hata ayıklar. |
| `od.menu.describe-path` | `/SharpDevelop/Workbench/MainMenu/Build` gibi bir AddIn ağacı yolunun altındaki menü öğelerini listeler. |
| `od.unit-test.tree`, `od.unit-test.run` | Birim Testleri paneli. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Görsel tasarımcıları kullanır. |

Bir eylem, `POST /api/v1/invoke/actions/<name>` ve `{"args":[...]}` gövdesiyle çağrılır. Yanıtta `success` ve `returnValue` değerlerini denetleyin; sessizlik başarı anlamına gelmez.

IDE'nin pencere ve denetim ağacı `GET /api/v1/ui/tree` adresindedir. Sınırları pencerenin içeriğine görelidir. Menüler ve diğer açılır pencereler `PopupRoot` türünde ayrı düğümlerdir. `GET /api/v1/ui/screenshot?id=<id>`, bir pencerenin görüntüsünü kimliğine göre alır. macOS'ta yalnızca programın kendi pencerelerini gösterir ve kilitli bir ekran boş görüntü verir.

## IDE'de kira {#the-lease-in-the-ide}

IDE, diğer ajanlar gibi kira ister: elinizde tuttuğunuz bir kira olmadan gönderilen değiştirme isteği, kirayı başka kimse tutmasa bile "Another DevFlow session is driving this app" yanıtını alır. [HTTP API](http-api.md#lease) sayfasına bakın. IDE bu denetimi yalnızca `OD_TEST_MODE=1` ile başlatıldığında kapatır; belge betikleri de bunu kullandığından hiç kira almazlar. Bu değişken yoksa önce kirayı alın.
