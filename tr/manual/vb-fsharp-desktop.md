# WPF ve Windows Forms ile Visual Basic ve F#

Bir WPF veya Windows Forms programı Visual Basic veya F# ile de yazılabilir ve [OpenAvalon](../ui-framework/openavalon.md) ile Windows, macOS ve Linux'ta çalışır. Bu sayfa her dilde nelerin çalıştığını anlatır. F# hakkında diğer her şey için [F# projeleri](fsharp.md) sayfasına bakın.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [İlk WPF programınız](walkthroughs/first-wpf-program.md), [İlk Windows Forms programınız](walkthroughs/first-windows-forms-program.md), [Visual Basic öğrenin](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Şablonlar {#templates}

| Şablon | Kısa ad | Diller |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| Microsoft'un WPF'si için .NET SDK'nın WPF Application ve WPF kitaplıkları | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Microsoft'un Windows Forms'u için .NET SDK'nın Windows Forms App ve kitaplıkları | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

İlk ikisini bulmak için **Dosya > Yeni > Çözüm** komutunu seçin ve arama kutusuna `openavalon` yazın. .NET SDK'nın kendisinde ikisi için de F# şablonu yoktur.

.NET SDK şablonundan oluşturulan bir Visual Basic projesi tek bir değişiklik gerektirir, proje dosyasının ilk satırı:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Bununla ilgili daha fazlası [Program taşıma](../ui-framework/migrating.md) sayfasındadır.

## Tasarımcı {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Olaylar dahil çalışır | Olaylar dahil çalışır |
| F# | Olaylar dahil çalışır | Kullanılamaz. Formu kodda yazın |

Bir Visual Basic penceresinde XAML'ye yeni bir düğme eklendi ve olay adımı oraya `Click="okButton_Click"` ifadesini, `MainWindow.xaml.vb` dosyasına da bu yöntemi yazdı:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Bir Visual Basic formunda tasarımcı düğmeyi, metnini ve olayını `Form1.Designer.vb` dosyasına, boş yöntemi de `Form1.vb` dosyasına yazdı. Adımlar [Görsel tasarımcılar](designers.md#edit-a-window-or-a-form) sayfasındadır.

## F# penceresinde olaylar {#events-in-an-f-window}

F#'ta kısmi sınıf yoktur. Derleme `MainWindow` sınıfının tamamını `MainWindow.xaml` dosyasından üretir; bu yüzden olay yöntemleri ondan türeyen bir sınıfa yazılır:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Programı `MainWindow` ile değil bu sınıfla başlatın. `x:Name` olan her öğe pencerenin bir alanıdır; bu yüzden kodda da olay ekleyebilirsiniz: `window.okButton.Click.Add(fun _ -> ...)`.

Tasarımcının olay adımı yöntemi pencereden türeyen sınıfa ekler ve XAML'ye `Click="okButton_Click"` yazar. Tek bir **Geri Al** ikisini de geri alır. Yeni yöntem henüz hiçbir şey yapmaz:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

**OpenAvalon WPF Application** şablonunda bu sınıf vardır. `MainWindow.fs` içindeki `MainWindowCode` sınıfıdır ve `Program.fs` programı onunla başlatır. Daha önce oluşturduğunuz bir projede böyle bir sınıf yoktur. Tasarımcı o zaman XAML'yi olduğu gibi bırakır ve bir ileti eklenecek satırı gösterir. Sınıfı yazın, programı onunla başlatın ve olayı yeniden seçin.

Ayrıca olay listesine [yöntemin adını yazabilirsiniz](designers.md#event-names). Tasarımcı o zaman aynı biçimde o adla bir yöntem ekler.

Yöntem olmadan program yine derlenir, ancak başlarken "Method 'MainWindow.okButton_Click' not found" ile durur. OpenAvalon 12.0.0-preview.225'ten itibaren derleme sizi uyarır. `LWXSG1004` uyarısı XAML'deki satırı, yöntemi ve ona gereksinimi olan sınıfı adlandırır. Yeni şablondan oluşturulan bir projede gördüm ve yöntemi ekleyince kayboldu. 6.0.0'ın bir test sürümünde macOS'ta tasarımcı yöntemi `MainWindowCode` sınıfına da ekledi ve program derlenip başladı.

## OpenAvalon ile derleme {#building-with-librewpf-and-librewinforms}

Bu projeler Apple silicon işlemcili macOS'ta .NET 11 ve `OpenAvalon.Sdk` 12.0.0-preview.242 ile derlenir. 12.0.0-preview.220 ile onları ayrıca başlattım ve on iki saniye çalışmayı sürdürdüler:

| Proje | Dil |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| İlk satırı değiştirilmiş `wpf` | Visual Basic |
| İlk satırı değiştirilmiş `winforms` | Visual Basic |

F# penceresinin tasarımcısını ve olaylarını 6.0.0'ın test sürümlerinde IDE'nin otomasyonu aracılığıyla denedim. Windows'u, Linux'u veya yalnızca Windows'ta çalışan Microsoft WPF ya da Microsoft Windows Forms kullanan projeleri denemedim.
