# Genişletilebilirlik

[OpenDevelop](https://github.com/lextudio/OpenDevelop) için eklenti yazmaya yarayan `OpenDevelop.Extensibility` API'sinin belgeleri ve örnekleri.

API baştan sona zaman uyumsuzdur ve varsayılan olarak bir eklenti kendi işleminde çalışır; bu yüzden IDE'yi çökertemez veya donduramaz. Tasarımı Microsoft'un VisualStudio.Extensibility modelini izler, ancak ayrı bir API'dir: farkları [Visual Studio'dan gelenler için](from-visual-studio.md) sayfası açıklar.

API, OpenDevelop 6.0.0'dan itibaren kullanılabilir. Bu sürüm SharpDevelop'tan devralınan AddIn ağacı API'sini (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` ve diğerleri) de kullanım dışı bırakır. Böyle bir eklentiniz varsa [AddIn ağacı API'sinden geçiş](from-addin-tree.md) sayfasını okuyun.

## Kılavuzlar {#guides}

### Öğretici {#tutorial}

- [Başlarken](getting-started.md): ilk eklentinizi oluşturun, çalıştırın ve hatalarını ayıklayın.

### Nasıl yapılır kılavuzları {#how-to-guides}

- [Komutlar](commands.md): menüler, araç çubukları, kısayollar ve bağlam.
- [Çözüm ve projeleri](projects.md): çözümü okuyun ve değiştirin, derleyin ve çalıştırın.
- [Düzenleyici ve belgeler](editor.md): metni okuyun ve değiştirin.
- [Araç pencereleri ve iletişim kutuları](tool-windows.md): kendi kullanıcı arabiriminizi gösterin.
- [Ayarlar](settings.md): OpenDevelop'un sizin için sakladığı ve gösterdiği seçenekler.
- [Paketleme ve yayımlama](publishing.md): bir `.odaddin` paketi yayınlayın.
- [AddIn ağacı API'sinden geçiş](from-addin-tree.md): var olan bir SharpDevelop veya OpenDevelop eklentisini taşıyın.
- [Visual Studio'dan gelenler için](from-visual-studio.md): adlar ve farklar.

### Açıklama {#explanation}

- [Eklentiler nasıl çalışır](concepts.md): katkılar, işlemler, anlık görüntüler ve kısıtlamalar.

### Başvuru {#reference}

[API başvurusu](../../extensibility/reference/README.md) her genel türü listeler. Dil sunucuları, hata ayıklayıcı görselleştiricileri, düzenleyici kenar boşlukları, kod mercekleri, özel düzenleyiciler ve proje sorguları gibi henüz kılavuzu olmayan alanları da kapsar.

## Örnekler {#samples}

| Örnek | Gösterdiği |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Araçlar menüsünde bir komut, bir istem ve bir ayar |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Etkin belgeyi düzenleme, bir kısayol ve etkinleştirme kısıtlaması |
| [WordCount](../../extensibility/samples/WordCount) | Veri bağlamı ve düğmesi olan bir araç penceresi |

Onları .NET 11 SDK ile yüklü bir OpenDevelop'a karşı derleyin:

```bash
dotnet build extensibility/samples/Samples.slnx
```

OpenDevelop varsayılan konumunda değilse önce `OPENDEVELOP_APP_PATH` değerini yürütülebilir dosyasına ayarlayın.
