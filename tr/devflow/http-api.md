# HTTP API

Her ajan `/api/v1` altında aynı isteklere yanıt verir. Tablolar ajanın README dosyasından ve yol listesinden alınmıştır. Bir isteğin bu sayfalar için ne zaman çalıştırıldığı bir sütunda veya cümlede belirtilir. Örneklerde [DevFlow'u uygulamanıza ekleyin](add-to-your-app.md) sayfasındaki 9500 numaralı bağlantı noktası kullanılır. Gövdeler, `Content-Type: application/json` üst bilgisiyle gönderilen JSON'dur.

## İnceleme {#look}

| İstek | Yanıt |
|---|---|
| `GET /agent/status` (çalıştırıldı) | Çerçeve, sürüm, bağlantı noktası ve ajanın neler yapabildiği. |
| `GET /ui/tree` (çalıştırıldı) | Ağaç biçiminde pencereler ve denetimleri. Her düğümde `id`, `type`, `text`, `isVisible`, `isEnabled` ve `bounds` bulunur. |
| `GET /ui/elements/{id}` | Tek bir denetim. |
| `GET /ui/screenshot` (OpenDevelop'ta çalıştırıldı) | Bir görüntü. `?id=<id>` ile o kimliğe sahip pencere veya denetimin görüntüsüdür. |
| `GET /ui/query-selector`, `GET /ui/hit-test`, `POST /ui/assert` | CSS tarzı bir seçiciyle denetimleri arar, bir noktadaki denetimi bulur ve bir koşulu denetler. |
| `GET /network/requests` | Uygulamanın `DevFlowHttp.CreateClient()` ile yaptığı HTTP istekleri. |

Menüler ve açılır listeler gibi açık açılır pencereler, ağaçta `PopupRoot` türünde ayrı üst düzey düğümlerdir. Bir pencerenin ekran görüntüsü bunları içermez; açılır pencereyi kendi `id` değeriyle isteyin.

## Eylem yapma {#act}

| İstek | Gövde |
|---|---|
| `POST /ui/actions/tap` | `{"elementId":"<id>"}` |
| `POST /ui/actions/fill` | `{"elementId":"<id>","text":"..."}` |
| `POST /ui/actions/clear`, `focus` | `{"elementId":"<id>"}` |
| `POST /ui/actions/key` | `{"elementId":"<id>","key":"Down"}` veya `"text"` |
| `POST /ui/actions/scroll` | `{"id":"<id>","deltaX":0,"deltaY":600}` |
| `POST /ui/actions/click`, `drag`, `move`, `press`, `drag-move`, `release` | Ekran koordinatlarında işaretçi girişi. `drag` tek istekte bütün bir hareketi yapar; `press`, `drag-move` ve `release` onu parçalara ayırır. |
| `POST /ui/actions/keydown`, `keyup` | Bir tuşu basılı tutar ve bırakır. |
| `POST /ui/actions/batch` | Tek istekte birkaç eylem. |

`elementId`, adı olan bir denetimin adı da olabilir, örneğin `NameBox`. Belgeler için OpenDevelop'a karşı çalıştırılanlar: `elementId` ile `tap` ve `fill`, bir de `id` ile bir pencerenin ekran görüntüsü. Çalıştırılmayanlar: `clear`, `focus`, `key`, `scroll`, işaretçi eylemleri, `batch`, sorgular ve `assert` ile ağ listesi. Bunların gövdeleri ajanın README dosyasındadır.

## Özel eylemler {#custom-actions}

| İstek | Ne yapar |
|---|---|
| `GET /invoke/actions` | Uygulamanın `[DevFlowAction]` ile işaretlediği eylemleri parametreleriyle listeler. |
| `POST /invoke/actions/{name}` | Bir eylemi çağırır. Gövde `{"args":[...]}`. Yanıtta `success`, `returnValue` ve `returnType` bulunur. |

## Kira {#lease}

Bir ajan, dokunma veya özel bir eylem çağrısı gibi uygulamayı değiştiren her isteği, çağıran **kirayı** (lease) elinde tutana kadar reddeder. Okuma istekleri için kira gerekmez. Kira olmadan yanıt, `"reason":"lease"` ve "Another DevFlow session is driving this app" metniyle birlikte 409 durumudur.

Kirayı seçtiğiniz bir adla alın ve aynı adı her değiştirme isteğinin `X-DevFlow-Lease` üst bilgisinde gönderin:

```bash
curl -X POST -H 'Content-Type: application/json' \
  -d '{"action":"claim","leaseId":"my-script","holderKind":"script","label":"my test"}' \
  http://localhost:9500/api/v1/agent/lease

curl -X POST -H 'Content-Type: application/json' -H 'X-DevFlow-Lease: my-script' \
  -d '{"args":["New title"]}' http://localhost:9500/api/v1/invoke/actions/tip.rename
```

Kira alma yanıtı `"youHold": true` ve `"expiresInMs": 10000` içerir. On saniye boyunca istek gelmezse kira bırakılır; bu nedenle uzun bir aradan önce `{"action":"heartbeat","leaseId":"my-script"}` gerekir. Kirayı `{"action":"release",...}` ile geri verin. `{"action":"status"}` kimin elinde tuttuğunu bildirir. İkinci bir çağıran, kirayı ilkinden ancak `"force": true` ile alabilir.

Kirayı kimse tutmadığında yanıt metni yanıltıcıdır: aynı metin, siz kira almadığınızda da görünür. Kendi uygulamanız bu denetimi `AgentOptions.RequireMutationLease = false` ile kapatabilir.

Kira, iki çağıranın, örneğin iki betiğin, aynı uygulamayı aynı anda kullanmasını önler.
