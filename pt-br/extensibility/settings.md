# Configurações

Declare uma configuração, e o OpenDevelop armazena o valor dela e a mostra na página da sua extensão em **Ferramentas > Opções**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Os argumentos são o id, o nome que os usuários veem e o valor padrão. Comece o id com o nome da sua extensão e não o altere depois: o valor armazenado pertence ao id.

## Tipos de configuração {#kinds-of-settings}

| Método | Valor |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Um número, com mínimo e máximo opcionais |
| `Setting.Enum` | Uma de várias entradas nomeadas |
| `Setting.FormattedString` | Texto em um formato conhecido, como um caminho, uma data ou um URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Uma lista |

`Setting.FormattedString` com `SettingStringFormat.Secret()` oculta o texto na página de opções. O valor é armazenado como qualquer outra configuração e **não é criptografado**, portanto não o use para senhas ou tokens.

## Ler e gravar {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` retorna o padrão se o usuário não tiver escolhido um valor. Para gravar várias configurações juntas, use `WriteAsync`. Para ser avisado de alterações, use `SubscribeAsync` e descarte o resultado quando terminar.

## Organizar a página {#arrange-the-page}

Defina `Description` para explicar uma configuração e `ParentCategory` para agrupar configurações sob um título. `EnabledWhen` e `VisibleWhen` fazem uma configuração depender de outra.

## Restaurar padrões {#reset-to-defaults}

Uma página cujos valores a sua própria extensão mantém (um `ExternalSettingsProvider`) pode oferecer **Restaurar padrões**. Atribua `DefaultValue` a cada configuração que tem um padrão:

```csharp
setting.DefaultValue = "Hello";
```

O botão coloca os padrões na página, e eles são armazenados quando o usuário escolhe **OK**. Uma configuração sem padrão fica como está. O valor é lido uma vez, quando a extensão é compilada, portanto não deve depender do computador.

`DefaultValue` faz parte da versão 1.3 da API de extensões. Uma extensão compilada com ele precisa do OpenDevelop 6.0.1 ou mais recente.

Há mais membros na [referência](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
