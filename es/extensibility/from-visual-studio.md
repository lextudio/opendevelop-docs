# Si viene de Visual Studio

`OpenDevelop.Extensibility` sigue el diseño del SDK [VisualStudio.Extensibility](https://learn.microsoft.com/visualstudio/extensibility/visualstudio.extensibility/) de Microsoft. Si conoce ese SDK, reconocerá la mayoría de los nombres. Aun así, es una implementación independiente: no hay compatibilidad binaria ni de código fuente, y una extensión de Visual Studio tiene que portarse y volver a compilarse.

Las extensiones basadas en el antiguo VSSDK (`AsyncPackage`, archivos `.vsct`, componentes de editor MEF) no tienen aquí un equivalente directo.

## Nombres {#names}

| VisualStudio.Extensibility | OpenDevelop.Extensibility |
|---|---|
| `[VisualStudioContribution]` | `[Contribution]` |
| `VisualStudioExtensibility` | `OpenDevelopExtensibility` |
| `Extension`, `ExtensionConfiguration`, `ExtensionMetadata` | Iguales |
| `Command`, `CommandConfiguration`, `ToggleCommand` | Iguales |
| `CommandShortcutConfiguration` | `CommandShortcut` |
| `MenuConfiguration`, `ToolbarConfiguration`, `MenuChild` | Iguales; las barras de herramientas también usan `MenuChild` |
| `GroupPlacement` | `SeparatorBefore` y `Order`, o `MenuChild.Group` |
| `ActivationConstraint`, `ClientContextKey` | Iguales, con más claves |
| `IEditBatch`, `ITextDocumentEditor` | `EditBatch` |
| `TextPosition` | Un desplazamiento `int` |
| `Selection` | Un `TextRange` |
| `ITextViewTaggerProvider<T>`, `TextViewTagger<T>` | `TextViewTaggerProvider` |
| `ToolWindow`, `RemoteUserControl`, `NotifyPropertyChangedObject`, `AsyncCommand` | Iguales |
| `LanguageServerProvider` | Igual |
| `DebuggerVisualizerProvider` | Igual |

## Diferencias {#differences}

- **Edición:** un lote toma directamente la instantánea: `batch.Replace(view.Document, range, text)`. No existe `AsEditable(batch)`.
- **XAML:** el XAML se pasa a `RemoteUserControl` como una cadena. No se busca mediante un recurso incrustado con el nombre de la clase.
- **Manifiesto:** no hay `.vsixmanifest`. La compilación crea el archivo `.addin` a partir de su código.
- **Paquete:** un archivo `.odaddin` en lugar de un `.vsix`, publicado en GitHub Releases en lugar del Marketplace.
- **Plataformas:** OpenDevelop también se ejecuta en macOS y Linux. Evite las API exclusivas de Windows o limite la extensión con `InstallationTargetOperatingSystems` en su `ExtensionMetadata`.
- **Servicios de lenguaje:** no todo lo que pertenece al propio Visual Studio, como las áreas de trabajo de Roslyn, está disponible.
