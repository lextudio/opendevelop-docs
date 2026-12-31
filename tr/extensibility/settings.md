# Ayarlar

Bir ayar bildirin; OpenDevelop değerini saklar ve eklentinizin **Araçlar > Seçenekler** altındaki sayfasında gösterir.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Argümanlar kimlik, kullanıcıların gördüğü ad ve varsayılan değerdir. Kimliği eklentinizin adıyla başlatın ve sonradan değiştirmeyin: saklanan değer kimliğe aittir.

## Ayar türleri {#kinds-of-settings}

| Yöntem | Değer |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | İsteğe bağlı en küçük ve en büyük değerli bir sayı |
| `Setting.Enum` | Adlandırılmış birkaç girdiden biri |
| `Setting.FormattedString` | Yol, tarih veya URI gibi bilinen biçimde metin |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Bir liste |

`SettingStringFormat.Secret()` ile `Setting.FormattedString`, seçenekler sayfasındaki metni gizler. Değer diğer ayarlar gibi saklanır ve **şifrelenmez**; bu yüzden onu parolalar veya belirteçler için kullanmayın.

## Okuma ve yazma {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

Kullanıcı bir değer seçmediyse `ReadEffectiveValueAsync` varsayılanı döndürür. Birkaç ayarı birlikte yazmak için `WriteAsync` kullanın. Değişikliklerden haberdar olmak için `SubscribeAsync` kullanın ve işiniz bitince sonucu elden çıkarın.

## Sayfayı düzenleme {#arrange-the-page}

Bir ayarı açıklamak için `Description`, ayarları bir başlık altında toplamak için `ParentCategory` ayarlayın. `EnabledWhen` ve `VisibleWhen` bir ayarı başka bir ayara bağlar.

## Varsayılanlara sıfırlama {#reset-to-defaults}

Değerlerini eklentinizin kendisinin tuttuğu bir sayfa (bir `ExternalSettingsProvider`), **Varsayılanlara sıfırla** seçeneğini sunabilir. Varsayılanı olan her ayara `DefaultValue` atayın:

```csharp
setting.DefaultValue = "Hello";
```

Düğme varsayılanları sayfaya koyar; kullanıcı **Tamam** seçeneğini seçtiğinde saklanır. Varsayılanı olmayan bir ayar olduğu gibi kalır. Değer, eklenti derlenirken bir kez okunur; bu yüzden bilgisayara bağlı olmamalıdır.

`DefaultValue`, eklenti API'sinin 1.3 sürümünün bir parçasıdır. Onunla derlenen bir eklenti OpenDevelop 6.0.1 veya sonrasını gerektirir.

Diğer üyeler [başvuru](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md) sayfasındadır.
