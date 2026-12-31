# DevFlow'u uygulamanıza ekleyin

Bu sayfa, ajanı bir [OpenAvalon](../ui-framework/openavalon.md) programına ekler ve onu çağırır. Program, [Bir programı taşıma](../ui-framework/migrating.md) sayfasındaki TipCalculator örneğidir. Diğer kullanıcı arabirimi çerçeveleri için adımlar paket ve tek bir kod satırı bakımından farklıdır; bu sayfanın sonuna bakın.

## Paketi ekleyin {#add-the-package}

Projenin klasöründe:

```bash
dotnet add package LeXtudio.DevFlow.Agent.Wpf.OpenAvalon
```

Bu sayfa için komut 0.4.1 sürümünü ekledi.

## Ajanı başlatın {#start-the-agent}

Uygulama başlarken ajanı kaydedin. `App.xaml.cs` dosyasında:

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Wpf;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

public partial class App : Application
{
    protected override void OnStartup(StartupEventArgs e)
    {
        base.OnStartup(e);
        this.AddWpfDevFlowAgent(new AgentOptions { Port = 9500 });
    }
}
```

`AgentOptions`, ajan paketinin üst kaynak DevFlow projesinden aldığı `Microsoft.Maui.DevFlow.Agent.Core` ad alanında bulunur. Seçenek verilmezse ajan, ajanın kaynak kodundaki varsayılan olan 9223 numaralı bağlantı noktasını dinler. Sunucunun yayın derlemesinde bulunmasını istemiyorsanız kaydı yalnızca hata ayıklama derlemesine ait kodda tutun.

## Çalıştırın ve sorun {#run-it-and-ask}

Programı derleyip çalıştırın, ardından başka bir kabukta:

```bash
curl http://localhost:9500/api/v1/agent/status
```

Yanıt; çerçeveyi, sürümü, bağlantı noktasını ve yetenekleri bildiren bir JSON belgesidir. Bu program için `"framework": "wpf"`, `"port": 9500` ve `"running": true` değerlerini verdi.

```bash
curl http://localhost:9500/api/v1/ui/tree
```

Ağaç, pencereleri ve onların altında `id`, `type`, metin ve sınır bilgileriyle denetimleri listeler. Örnek için `MainWindow` penceresini `TextBlock`, `TextBox` ve `Button` denetimleriyle gösterdi. Sonraki isteklerde bir denetimin `id` değerini kullanın.

## Kendi eylemlerinizi sunun {#offer-your-own-actions}

**Eylem**, `[DevFlowAction]` ile işaretlediğiniz statik bir yöntemdir. Ajan onu bulur ve listeler. Çağrının kullanıcı arabirimi iş parçacığında çalışması için eylemi `[DevFlowUIThread]` taşıyan bir sınıfa koyun:

```csharp
using System.Windows;
using LeXtudio.DevFlow.Agent.Core;
using Microsoft.Maui.DevFlow.Agent.Core;

namespace TipCalculator;

[DevFlowUIThread]
public static class TipActions
{
    [DevFlowAction("tip.title", Description = "Returns the title of the main window")]
    public static string Title() => Application.Current.MainWindow.Title;

    [DevFlowAction("tip.rename", Description = "Sets the title of the main window")]
    public static string Rename(string title)
    {
        Application.Current.MainWindow.Title = title;
        return Application.Current.MainWindow.Title;
    }
}
```

`GET /api/v1/invoke/actions`, eylemleri türleriyle ve her parametrenin zorunlu olup olmadığıyla birlikte listeler. `{"args":["New title"]}` gövdesiyle `POST /api/v1/invoke/actions/tip.rename` bunlardan birini çağırır. Her eylem çağrısı için önce bir kira gerekir; [HTTP API](http-api.md#lease) sayfasına bakın.

## Ekran görüntüsü alın {#what-did-not-work}

```bash
curl -o window.png http://localhost:9500/api/v1/ui/screenshot
```

Yanıt, ana pencerenin başlık çubuğuyla birlikte bir PNG görüntüsüdür.

## Diğer kullanıcı arabirimi çerçeveleri {#other-ui-frameworks}

OpenAvalon kullanan bir Windows Forms programı `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` paketini kullanır. Ajan, `Program.cs` dosyasının `Main` yönteminde uygulama bağlamıyla birlikte başlar:

```csharp
using LeXtudio.DevFlow.Agent.WinForms;
using Microsoft.Maui.DevFlow.Agent.Core;

ApplicationConfiguration.Initialize();
var context = new ApplicationContext(new MainForm());
context.AddWinFormsDevFlowAgent(new AgentOptions { Port = 9501 });
Application.Run(context);
```

Her paketin README dosyasında kendi çerçevesine ait çağrı yer alır; Uno, MewUI ve Jalium paketlerinin de benzer bir çağrısı vardır.

Bu sayfayı Apple silicon işlemcili macOS'ta ve .NET 11 ile 0.4.1 sürümünde denedim: WPF programıyla her adımı, Windows Forms için Notes örneğiyle de durumu, ağacı ve ekran görüntüsünü. Windows'u, Linux'u ve diğer çerçeveleri denemedim.
