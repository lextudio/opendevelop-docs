# Configuración

Declare una opción de configuración y OpenDevelop almacenará su valor y la mostrará en la página de su extensión en **Herramientas > Opciones**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Los argumentos son el id, el nombre que ven los usuarios y el valor predeterminado. Empiece el id con el nombre de su extensión y no lo cambie más adelante: el valor almacenado pertenece al id.

## Tipos de opciones de configuración {#kinds-of-settings}

| Método | Valor |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Un número, con un mínimo y un máximo opcionales |
| `Setting.Enum` | Una de varias entradas con nombre |
| `Setting.FormattedString` | Texto con un formato conocido, como una ruta, una fecha o un URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | Una lista |

`Setting.FormattedString` con `SettingStringFormat.Secret()` oculta el texto en la página de opciones. El valor se almacena como cualquier otra opción y **no está cifrado**, así que no lo use para contraseñas ni tokens.

## Leer y escribir {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` devuelve el valor predeterminado si el usuario no ha elegido ninguno. Para escribir varias opciones juntas, use `WriteAsync`. Para recibir avisos de los cambios, use `SubscribeAsync` y libere el resultado cuando haya terminado.

## Organizar la página {#arrange-the-page}

Establezca `Description` para explicar una opción y `ParentCategory` para agrupar opciones bajo un encabezado. `EnabledWhen` y `VisibleWhen` hacen que una opción dependa de otra.

## Restablecer los valores predeterminados {#reset-to-defaults}

Una página cuyos valores conserva la propia extensión (un `ExternalSettingsProvider`) puede ofrecer **Restablecer los valores predeterminados**. Asigne `DefaultValue` a cada opción que tenga un valor predeterminado:

```csharp
setting.DefaultValue = "Hello";
```

El botón pone los valores predeterminados en la página, y se almacenan cuando el usuario elige **Aceptar**. Una opción sin valor predeterminado se queda como está. El valor se lee una vez, cuando se compila la extensión, así que no debe depender de la computadora.

`DefaultValue` forma parte de la versión 1.3 de la API de extensiones. Una extensión compilada con él necesita OpenDevelop 6.0.1 o posterior.

Hay más miembros en la [referencia](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
