# Editor y documentos

Use `Editor()` para el texto de los archivos que están abiertos en un editor, y `Documents()` para los archivos en su conjunto.

## Leer el editor activo {#read-the-active-editor}

```csharp
EditorExtensibility editor = Extensibility.Editor();
TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
if (view is null)
	return;
```

La instantánea contiene el `Document`, la `Selection` y el `CaretOffset`. El texto no cambia, aunque el usuario siga escribiendo.

Las posiciones son desplazamientos desde el principio del texto. Un `TextRange` es un desplazamiento inicial y una longitud.

| Para obtener | Use |
|---|---|
| El texto completo | `view.Document.Text` |
| El texto seleccionado | `view.Selection.GetText(view.Document)` |
| Las líneas, numeradas desde 0 | `view.Document.Lines` |
| La línea en un desplazamiento | `view.Document.GetLineFromPosition(offset)` |

## Cambiar texto {#change-text}

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);

if (!response.Succeeded)
	await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
```

- Un lote puede contener cualquier número de llamadas a `Insert`, `Replace` y `Delete`, también para varios documentos.
- Todos los desplazamientos se refieren a la instantánea. No los ajuste por las ediciones anteriores del mismo lote.
- Las ediciones de un documento no deben solaparse.
- Para cada documento, todo el lote es un solo paso de deshacer.
- Si un documento cambió después de tomarse su instantánea, no se aplica nada y `Succeeded` es false.

## Reaccionar a los cambios {#react-to-changes}

Escriba una contribución que implemente `ITextViewOpenClosedListener`, `ITextViewChangedListener` o ambas. Indique para qué archivos es con `ITextViewExtensionConfigurationProvider`:

```csharp
[Contribution]
public sealed class MarkdownListener : ExtensionPart, ITextViewChangedListener, ITextViewExtensionConfigurationProvider
{
	public TextViewExtensionConfiguration TextViewExtensionConfiguration => new() {
		AppliesTo = [DocumentFilter.FromGlobPattern("**/*.md")],
	};

	public Task TextViewChangedAsync(TextViewChangedArgs args, CancellationToken cancellationToken)
		=> Task.CompletedTask; // args.After is the new snapshot.
}
```

## Trabajar con archivos {#work-with-files}

```csharp
await Extensibility.Documents().OpenDocumentAsync(path, cancellationToken);
string text = await Extensibility.Documents().GetDocumentTextAsync(path, cancellationToken);
```

`GetDocumentTextAsync` devuelve el texto del editor, incluidos los cambios sin guardar, si el archivo está abierto. De lo contrario, lee el archivo del disco.

Hay más miembros en la referencia de [Editor](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md) y [Documents](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md).
