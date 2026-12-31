# DevFlow

DevFlow, bir programın veya betiğin çalışan bir masaüstü uygulamasını incelemesini ve kullanmasını sağlar: denetim ağacını okumak, ekran görüntüsü almak, tıklamak, yazmak ve uygulamanın bu amaçla sunduğu işlevleri çağırmak. OpenDevelop kendini test etmek için bunu kullanır; aynısını sizin uygulamanız için de yapabilir.

## Nasıl çalışır {#how-it-works}

Bir DevFlow **ajanı** içeren uygulama, yerel makinede küçük bir web sunucusu başlatır. Sunucu HTTP isteklerine JSON ile yanıt verir. HTTP isteği gönderebilen her şey onu kullanabilir: bir kabuk betiği, bir test veya bir yapay zekâ kodlama yardımcısı. Sunucu `localhost` üzerinde dinler; başka bilgisayarlardan erişilebilmesi amaçlanmamıştır.

Parçalar şunlardır:

| Parça | Ne yapar |
|---|---|
| Ajan | Uygulamanıza eklediğiniz bir NuGet paketi. Web sunucusunu barındırır ve kullanıcı arabirimi çerçevenizi tanır. |
| HTTP API | Bir ajanın yanıtladığı istekler. [HTTP API](http-api.md) sayfasına bakın. |
| Özel eylemler | Kendi kodunuzda, bir çağıranın adıyla çağırabilmesi için işaretlediğiniz işlevler. |
| Sürücü | HTTP API için bir .NET istemci kitaplığı. |
| Komut satırı araçları | API'yi saran bir `devflow` komutu. Her kullanıcı arabirimi çerçevesinin kendi aracı vardır. |
| Denetçi ve aracı hizmet | Çalışan bir uygulamanın tarayıcı görünümü ve bir makinedeki ajanları bulan bir arka plan hizmeti. |

Sayfalar, her istek için onun bu sayfalar için çalıştırılıp çalıştırılmadığını belirtir. Komut satırı araçları, denetçi ve aracı hizmet hiç denenmedi.

## Ajanlar {#the-agents}

Her kullanıcı arabirimi çerçevesi için bir ajan paketi vardır. Kaynak kodları [ui-labs deposundadır](https://github.com/lextudio/ui-labs).

| Paket | Hedef |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform ve WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

Hepsi aynı isteklere yanıt verir; bu yüzden biriyle çalışan bir betik diğerleriyle de çalışır.

## Sırada ne var {#where-to-go-next}

- [DevFlow'u uygulamanıza ekleyin](add-to-your-app.md): paket, üç satır kod ve ilk istek.
- [HTTP API](http-api.md): her istek ve bir çağıranın herhangi bir şeyi değiştirmeden önce gereksindiği kira.
- [OpenDevelop'u otomatikleştirme](opendevelop.md): IDE'yi bir betik için başlatın ve sunduğu eylemleri kullanın.
