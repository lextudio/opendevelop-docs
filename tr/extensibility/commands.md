# Komutlar

Komut, kullanıcının bir menüden, araç çubuğundan veya klavyeden çalıştırabildiği bir şeydir. `Command` sınıfından türetin, sınıfı `[Contribution]` ile işaretleyin ve `CommandConfiguration` içinde tanımlayın.

```csharp
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	// ...
}
```

Kodun tamamı [InsertGuid](../../extensibility/samples/InsertGuid) örneğindedir.

## Bir komutun göründüğü yer {#where-a-command-appears}

`CommandPlacement.KnownPlacements`, IDE'nin menülerini, bağlam menülerini ve araç çubuklarını listeler. Bir komutun birkaç yerleşimi olabilir.

| Amaç | Kullanın |
|---|---|
| Komutlarınızı bir menü içinde sıralamak | `Order` ve üstte bir çizgi için `SeparatorBefore` |
| Bir komutu IDE'nin öğelerinden birinin yanına koymak | O öğenin kimliğiyle `InsertBefore` veya `InsertAfter` |
| Yalnızca bir yerleşimde farklı bir sıra kullanmak | `placement.WithPriority(...)` veya `placement.WithInsertPosition(...)` |
| Alt menü oluşturmak | `CommandPlacement.Submenu(...)` veya alt öğeleriyle bir `MenuConfiguration` |

## Nasıl görünür {#how-it-looks}

- `Icon`, `ImageMoniker.KnownValues` değerlerinden birini veya IDE'nin bir resim kaynağının adını alır.
- `IconSettings`, yalnızca simge ile metinli simge arasında seçim yapar.
- `TooltipText` araç ipucudur.

## Kısayollar {#shortcuts}

`CommandShortcut`, değiştirici tuşlarla birlikte tek bir tuş veya `Ctrl+K, Ctrl+C` gibi bir akor için art arda iki tuştur. Tuşların adları WPF'nin `Key` numaralandırmasındaki gibidir: `G`, `F8`, `D1`, `OemPlus`. Kısayollar yalnızca varsayılanlardır. Kullanıcılar onları **Araçlar > Seçenekler > Genel > Klavye** altında değiştirir.

Tuş komutu yalnızca bazı yerlerde çalıştırmalıysa kısayolun `ActivationConstraint` değerini ayarlayın. Kısıtlama sağlanmadığında diğer komutlar tuşu kullanabilir. Kullanıcının seçtiği bir kısayol her zaman çalışır.

## Ne zaman kullanılabilir {#when-it-is-available}

IDE'nin kendi başına değerlendirebildiği koşullar için `EnabledWhen` ve `VisibleWhen` kullanın; [Eklentiler nasıl çalışır](concepts.md#5-constraints-are-data) sayfası bunları anlatır. Yanıtı yalnızca kodunuz biliyorsa `SetEnabledState` veya `SetVisibilityState` çağırın. Her ikisi de siz `null` geçirene kadar kısıtlamayı geçersiz kılar.

Komut henüz çalışırken yok sayılması için `DisableDuringExecution` değerini ayarlayın.

## Kullanıcının baktığı şey {#what-the-user-was-looking-at}

`IClientContext`, kullanıcının komutu çalıştırdığı anı tanımlar:

| Çağrı | Sonuç |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Etkin belge |
| `context.GetSelectedPathAsync(...)` | Tıklanan öğe, örneğin Çözüm Gezgini'ndeki bir dosya |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Etkin düzenleyicinin metni, seçimi ve imleci |

Böyle bir şey yoksa hepsi `null` döndürür; bu yüzden bunu denetleyin.

## Diğer komut türleri {#other-kinds-of-commands}

- **Onay kutusu:** `ToggleCommand` sınıfından türetin ve `IsChecked` değerini ayarlayın.
- **Her başlatmada:** `RunAtStartup` değerini ayarlayın. Bu, IDE'nin her seferinde işleminizi başlatmasına neden olur; bu yüzden idareli kullanın.
- **Yalnızca çalışma zamanında bilinen bir liste:** `DynamicCommandAnchor` öğesine bakın.

Ayrıntılar [başvuru](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) sayfasındadır.
