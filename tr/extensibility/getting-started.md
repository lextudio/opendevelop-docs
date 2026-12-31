# Başlarken

Bu kılavuz tek komutlu bir eklenti oluşturur, çalıştırır ve sonra nereye gidileceğini gösterir.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Basit bir eklenti yazın](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Başlamadan önce {#before-you-start}

Gerekenler:

- API'yi ve onun derleme araçlarını içeren OpenDevelop 6.0.0 veya sonrası;
- .NET 11 SDK.

OpenDevelop kaynak koduna gereksiniminiz yoktur.

## Projeyi oluşturun {#create-the-project}

OpenDevelop'ta **Dosya > Yeni > Çözüm** komutunu seçin ve **OpenDevelop Extension** şablonunu belirleyin. Üç dosya oluşturur:

| Dosya | Amaç |
|---|---|
| Proje dosyası | `OpenDevelopUseExtensibility` değerini ayarlar ve karşısında derleme yapılacak yüklü OpenDevelop'u bulur |
| `ExtensionEntryPoint.cs` | Eklentinin adını, sürümünü ve yayımcısını belirtir |
| `HelloCommand.cs` | **Araçlar** menüsünde bir komut |

[HelloCommand](../../extensibility/samples/HelloCommand) örneğinin bir kopyasından da başlayabilirsiniz. Örnekler paylaşılan proje ayarlarını [Directory.Build.props](../../extensibility/samples/Directory.Build.props) dosyasında tutar; bu yüzden o dosyayı da kopyalayın.

## Komuta bakın {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]`, bu sınıfın IDE'ye bir şey eklediğini derlemeye bildirir.
- `CommandConfiguration`, komutun adını ve nerede göründüğünü belirtir.
- `ExecuteCommandAsync`, kullanıcı komutu seçtiğinde çalışır.
- `Extensibility`, API'nin her bölümüne giden yoldur. `Shell()` onun alanlarından biridir.

Yazılacak bir bildirim yoktur. Derleme, `.addin` dosyasını `[Contribution]` sınıflarınızdan oluşturur.

## Çalıştırın ve hatalarını ayıklayın {#run-and-debug-it}

OpenDevelop'ta **F5** tuşuna basın. Eklentinizin yüklü olduğu ve kendine ait bir yapılandırması bulunan ikinci bir OpenDevelop başlar; böylece normal ayarlarınız etkilenmez. **Araçlar > Say Hello** komutunu seçin; şablonun komutunun adı buna benzer.

IDE olmadan projeyi derleyin ve OpenDevelop'u çıktı klasörüyle başlatın:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Windows ve Linux'ta kendi OpenDevelop'unuzun yolunu kullanın.

## Bir şey çalışmazsa {#if-something-does-not-work}

| Belirti | Neden |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop varsayılan konumda değil. `OPENDEVELOP_APP_PATH` değerini yürütülebilir dosyasına ayarlayın. |
| Derleme OpenDevelop'u buluyor ama `OpenDevelop.Extensibility` bulunamıyor | O OpenDevelop çok eski. 6.0.0 veya sonrasını yükleyin. |
| Komut menüde yok | Sınıfta `[Contribution]` özniteliği yok veya yapılandırmasında yerleşim yok. |

## Sırada ne var {#next}

[Eklentiler nasıl çalışır](concepts.md) sayfasını, ardından gereksindiğiniz bölümün kılavuzunu okuyun.
