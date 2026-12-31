# Eklentiler nasıl çalışır

API'nin büyük bölümünü beş fikir açıklar.

## 1. Katkılar kaydedilmez, bildirilir {#1-contributions-are-declared-not-registered}

Bir eklenti, `[Contribution]` ile işaretlenmiş sınıflardan ve statik özelliklerden oluşur: komutlar, araç pencereleri, ayarlar vb. Tam olarak bir sınıf `Extension` sınıfından türer ve eklentiyi bir bütün olarak tanımlar:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

İlk argüman eklentinin kimliğidir. OpenDevelop güncelleştirmeleri onunla tanıdığı için her sürümde aynı tutun.

Derleme, yapılandırmaları okur ve `.addin` bildirimine yazar. Bu sayede OpenDevelop kodunuzu yüklemeden menü öğelerinizi gösterebilir. Bunun bir sonucu vardır: yapılandırma derleme sırasında değerlendirilir, bu yüzden yalnızca çalışma zamanında bilinen hiçbir şeye bağlı olmamalıdır.

## 2. Bir eklenti kendi işleminde çalışır {#2-an-extension-runs-in-its-own-process}

Varsayılan olarak OpenDevelop, eklentinizi katkılarından biri ilk kez kullanıldığında ayrı bir işlemde başlatır. Eklenti çökerse IDE çalışmaya devam eder.

`ExtensionConfiguration` içinde `RequiresInProcessHosting = true` değerini, yalnızca proje türü veya tasarımcı görünümü gibi sadece IDE işleminde çalışan bir şeye gereksiniminiz varsa ayarlayın. O zaman bu korumadan vazgeçersiniz.

API iki durumda da aynıdır.

## 3. Her şey zaman uyumsuzdur {#3-everything-is-asynchronous}

IDE'ye yapılan her çağrı bir `Task` döndürür ve son parametre olarak bir `CancellationToken` alır. Kodunuz arka plan iş parçacığında çalışır, IDE'nin kullanıcı arabirimi iş parçacığında asla çalışmaz.

- Size verilen belirteci aktarın.
- `.Result` veya `.Wait()` ile engellemeyin.

## 4. Anlık görüntüler alırsınız ve değişiklikleri toplu yaparsınız {#4-you-get-snapshots-and-you-change-things-in-batches}

API size IDE'nin canlı bir nesnesini asla vermez. Bir belgenin veya projenin belirli bir andaki değişmeyen kopyası olan bir *anlık görüntü* okursunuz. Bir şeyi değiştirmek için anlık görüntüye başvuran bir *toplu iş* gönderirsiniz:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Anlık görüntüyü aldıktan sonra kullanıcı bir şey yazdıysa toplu iş bütünüyle başarısız olur ve hiçbir şeyi değiştirmez. `response.Succeeded` değerini denetleyin, yeni bir anlık görüntü alın ve anlamlıysa yeniden deneyin.

## 5. Kısıtlamalar veridir {#5-constraints-are-data}

`EnabledWhen` ve `VisibleWhen`, bir komutun ne zaman kullanılabilir olduğuna karar verir. Bunlar sizin kodunuz değil, IDE'nin kendisinin değerlendirdiği tanımlardır; bu yüzden eklentinizin yüklenmiş olması gerekmez:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Kısıtlamaları `&`, `|` ve `!` ile birleştirin. `ClientContextKey`, sınayabileceğiniz değerleri listeler.

## API'nin alanları {#the-areas-of-the-api}

Bir katkının içinde `Extensibility` şu alanlara götürür:

| Alan | Ne için kullanılır |
|---|---|
| `Shell()` | İstemler, iletişim kutuları, dosya seçiciler, ilerleme, pano, araç pencereleri |
| `Documents()` | Dosyaları açma, kaydetme ve kapatma ile belge olayları |
| `Editor()` | Açık düzenleyicilerin metni, seçimi ve seçenekleri ile düzenlemeler |
| `Workspaces()` | [Çözüm ve projeleri](projects.md) |
| `Views()` | Çıktı panelinin kanalları |
| `Languages()` | Tanılamalar ve dil sunucuları |
| `Settings()` | Ayarları okuma ve yazma |
| `Configuration()` | Eklentinizin kendisi için sakladığı veriler |

## Kendi hizmetleriniz {#your-own-services}

Hizmetleri kaydetmek için `Extension` sınıfında `InitializeServices` yöntemini geçersiz kılın. Katkılar onları oluşturucuları aracılığıyla alır:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Sürümler {#versions}

API'nin OpenDevelop sürümünden bağımsız, kendi sürümü vardır: *sözleşme sürümü*. Yeni bir alt sürüm API'ye yalnızca ekleme yapar. Yeni bir ana sürüm API'nin bölümlerini kaldırabilir veya değiştirebilir. Bir eklenti, aynı ana sürüme ve en az derlendiği alt sürüme sahip her OpenDevelop'ta çalışır. Aksi durumda OpenDevelop onu devre dışı bırakır ve kullanıcıya nedenini söyler. Bu yüzden desteklemek istediğiniz en eski OpenDevelop'a karşı derleyin.

Bu güvence şunları kapsamaz:

- aşağıdaki [deneysel API](#experimental-api)
- `HostContribution` öğesinin adlandırdığı sınıf gibi IDE'nin kendi sınıfları. Bunlar `RequiresInProcessHosting` kullanan eklentiler içindir ve her OpenDevelop sürümünde değişebilir.
- metin olarak yazdığınız adlar: `CommandPlacement.AtPath` yolları ve `Icons.16x16.FindIcon` gibi resim kaynakları. Mümkün olan yerde `CommandPlacement.KnownPlacements` ve `ImageMoniker.KnownValues` kullanın.

### Deneysel API {#experimental-api}

Bazı türler ve üyeler uyumluluk güvencesi taşımaz. Bunları kullandığınızda derleyici bir hata bildirir ve [API başvurusu](../../extensibility/reference/README.md) bunları **Deneysel** işaretiyle listeler:

| Hata | Neyi işaretler |
|---|---|
| `ODEXT001` | Görsel tasarımcılar ekleyen `OpenDevelop.Extensibility.Designers`. Biçimi hâlâ değiştiği için yalnızca OpenDevelop'un kendi tasarımcıları kullanır. |
| `ODEXT002` | IDE'nin kendisinin uyguladığı ve çağırdığı `OpenDevelop.Extensibility.Hosting` ve birkaç başka üye. Eklentilerin bunlara gereksinimi yoktur. |
| `ODEXT003` | VisualStudio.Extensibility'de benzeri olmayan, OpenDevelop'a özgü API. Biçimi henüz kesinleşmedi. |

Bunlar, alt sürümler dahil her sürümde değişebilir veya kaybolabilir. Bir tasarımcı yayımlamak istiyorsanız lütfen [bir sorun kaydı açın](https://github.com/lextudio/OpenDevelop/issues) ve neye gereksiniminiz olduğunu bize söyleyin.
