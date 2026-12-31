# Pasar de la API del árbol de complementos

Hasta la versión 5.9.8, los complementos de OpenDevelop usaban la API heredada de SharpDevelop: un archivo `.addin` escrito a mano que coloca clases como `AbstractMenuCommand` en el árbol de complementos. OpenDevelop 6.0.0 la sustituye por `OpenDevelop.Extensibility` y la declara obsoleta.

Obsoleta significa que estas clases siguen existiendo en 6.0.0 y que el compilador emite la advertencia `OD0001` donde las usa. No empiece un complemento nuevo con ellas y planifique la migración de los existentes.

Algunos otros tipos antiguos han desaparecido. 6.0.0 quitó 49 tipos públicos del ensamblado `ICSharpCode.SharpDevelop` que no usaban ni OpenDevelop ni sus propios complementos, como un motor de NuGet sin usar y partes del antiguo modelo de clases. Un complemento que use uno de ellos ya no compila contra 6.0.0. No tienen un sustituto directo; busque la tarea en la tabla siguiente.

## Qué sustituye a qué {#what-replaces-what}

| API del árbol de complementos | OpenDevelop.Extensibility |
|---|---|
| Un archivo `.addin` escrito a mano | Clases `[Contribution]`; la compilación crea el archivo |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` y `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) con `ClientContextKey` |
| `IDoozer` | No tiene equivalente directo. `HostContribution` cubre algunos puntos de extensión del IDE, solo en proceso. |
| Un comando que se inicia con el IDE | `RunAtStartup` en la `CommandConfiguration` |
| Un panel | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Un panel de opciones | [Settings](settings.md), o `OptionsPage` para una página propia |

Las clases de servicios estáticas también son obsoletas. `Extensibility` funciona en ambos modelos de hospedaje. El código que se ejecuta en el proceso del IDE y no tiene `Extensibility` a mano puede usar los objetos de servicio de `SD`, que no son obsoletos.

| Clase estática | En una parte de extensión | En proceso, sin `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | Un `Setting`, leído mediante `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` y los demás comandos de compilación | `Workspaces().BuildAsync`, `RebuildAsync` o `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` o `RunAsync` | `SD.Debugger` |

## Migrar en dos pasos {#move-in-two-steps}

No tiene que reescribirlo todo de una vez.

1. **Cambie primero las contribuciones.** Sustituya el archivo `.addin` y las clases de comandos, y establezca `RequiresInProcessHosting = true` en su `ExtensionConfiguration`. La extensión sigue ejecutándose entonces en el proceso del IDE, donde su código existente puede usar los servicios del IDE.
2. **Después, salga del proceso del IDE.** Sustituya las llamadas a los servicios del IDE por `Extensibility` y quite `RequiresInProcessHosting`. Omita este paso si necesita algo que solo funciona en proceso.

## A qué prestar atención {#what-to-watch-for}

- **Subprocesos:** `ExecuteCommandAsync` se ejecuta en un subproceso en segundo plano. Los comandos antiguos se ejecutaban en el subproceso de la interfaz de usuario. Los comandos en proceso que trabajan con los propios objetos del IDE pueden derivar de `MainThreadCommand`.
- **Métodos abreviados del usuario:** un método abreviado que un usuario haya cambiado está ligado al nombre completo de la clase del comando. Conserve ese nombre para conservar el método abreviado.
- **Id de elementos:** si otros complementos colocan sus elementos junto a los suyos, conserve el id antiguo con `ItemId`.
- **Identidad:** conserve la identidad del manifiesto antiguo como primer argumento de `ExtensionMetadata`, para que los usuarios reciban una actualización y no un segundo complemento.
- **Versiones anteriores del IDE:** el complemento portado no se ejecuta en 5.9.8 ni en versiones anteriores. Deje disponible su última versión antigua para esos usuarios.
