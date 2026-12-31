# Definições

Declare uma definição e o OpenDevelop armazena o respetivo valor e mostra-o na página da sua extensão em **Ferramentas > Opções**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Os argumentos são o id, o nome que os utilizadores veem e o valor predefinido. Comece o id com o nome da sua extensão e não o altere mais tarde: o valor armazenado pertence ao id.

## Tipos de definições {#kinds-of-settings}

| Método | Valor |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Um número, com mínimo e máximo opcionais |
| `Setting.Enum` | Uma de várias entradas com nome |
| `Setting.FormattedString` | Texto num formato conhecido, como um caminho, uma data ou um URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Uma lista |

`Setting.FormattedString` com `SettingStringFormat.Secret()` oculta o texto na página de opções. O valor é armazenado como qualquer outra definição e **não é encriptado**, por isso não o utilize para palavras-passe nem tokens.

## Ler e escrever {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` devolve o valor predefinido se o utilizador não tiver escolhido um valor. Para escrever várias definições em conjunto, utilize `WriteAsync`. Para ser informado das alterações, utilize `SubscribeAsync` e liberte o resultado quando terminar.

## Organizar a página {#arrange-the-page}

Defina `Description` para explicar uma definição e `ParentCategory` para agrupar definições sob um cabeçalho. `EnabledWhen` e `VisibleWhen` fazem uma definição depender de outra.

## Repor predefinições {#reset-to-defaults}

Uma página cujos valores a sua extensão guarda ela própria (um `ExternalSettingsProvider`) pode oferecer **Repor predefinições**. Atribua `DefaultValue` a cada definição que tenha um valor predefinido:

```csharp
setting.DefaultValue = "Hello";
```

O botão coloca os valores predefinidos na página, e são armazenados quando o utilizador escolhe **OK**. Uma definição sem valor predefinido fica como está. O valor é lido uma vez, quando a extensão é compilada, por isso não pode depender do computador.

`DefaultValue` faz parte da versão 1.3 da API de extensões. Uma extensão compilada com ele precisa do OpenDevelop 6.0.1 ou posterior.

Há mais membros na [referência](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
