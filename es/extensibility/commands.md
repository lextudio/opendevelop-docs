# Comandos

Un comando es algo que el usuario puede ejecutar desde un menú, una barra de herramientas o el teclado. Derive de `Command`, marque la clase con `[Contribution]` y descríbala en `CommandConfiguration`.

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

El código completo está en el ejemplo [InsertGuid](../../extensibility/samples/InsertGuid).

## Dónde aparece un comando {#where-a-command-appears}

`CommandPlacement.KnownPlacements` enumera los menús, menús contextuales y barras de herramientas del IDE. Un comando puede tener varias ubicaciones.

| Para | Use |
|---|---|
| Ordenar sus comandos dentro de un menú | `Order`, y `SeparatorBefore` para una línea encima |
| Poner un comando junto a uno de los elementos del IDE | `InsertBefore` o `InsertAfter`, con el id de ese elemento |
| Usar un orden distinto solo en una ubicación | `placement.WithPriority(...)` o `placement.WithInsertPosition(...)` |
| Crear un submenú | `CommandPlacement.Submenu(...)`, o un `MenuConfiguration` con sus elementos secundarios |

## Su aspecto {#how-it-looks}

- `Icon` acepta uno de los `ImageMoniker.KnownValues` o el nombre de un recurso de imagen del IDE.
- `IconSettings` elige entre el icono solo y el icono con texto.
- `TooltipText` es la información sobre herramientas.

## Métodos abreviados {#shortcuts}

Un `CommandShortcut` es una tecla con modificadores, o dos seguidas para una combinación como `Ctrl+K, Ctrl+C`. Las teclas tienen los nombres de la enumeración `Key` de WPF: `G`, `F8`, `D1`, `OemPlus`. Los métodos abreviados son solo valores predeterminados. Los usuarios los cambian en **Herramientas > Opciones > General > Teclado**.

Establezca la `ActivationConstraint` de un método abreviado cuando la tecla deba ejecutar el comando solo en algunos lugares. Mientras no se cumpla la restricción, otros comandos pueden usar la tecla. Un método abreviado que el usuario haya elegido siempre funciona.

## Cuándo está disponible {#when-it-is-available}

Use `EnabledWhen` y `VisibleWhen` para las condiciones que el IDE puede evaluar por sí mismo; [Cómo funcionan las extensiones](concepts.md#5-constraints-are-data) las describe. Si solo su código conoce la respuesta, llame a `SetEnabledState` o `SetVisibilityState`. Ambos sustituyen la restricción hasta que pase `null`.

Establezca `DisableDuringExecution` para ignorar el comando mientras aún se está ejecutando.

## Lo que el usuario estaba viendo {#what-the-user-was-looking-at}

El `IClientContext` describe el momento en que el usuario ejecutó el comando:

| Llamada | Resultado |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | El documento activo |
| `context.GetSelectedPathAsync(...)` | El elemento en el que se hizo clic, como un archivo del Explorador de soluciones |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | El texto, la selección y el cursor del editor activo |

Todos devuelven `null` si no existe tal cosa, así que compruébelo.

## Otros tipos de comandos {#other-kinds-of-commands}

- **Casilla:** derive de `ToggleCommand` y establezca `IsChecked`.
- **En cada inicio:** establezca `RunAtStartup`. Hace que el IDE inicie su proceso cada vez, así que úselo con moderación.
- **Una lista que solo se conoce en tiempo de ejecución:** consulte `DynamicCommandAnchor`.

La [referencia](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) tiene los detalles.
