# Moving from the AddIn-tree API

Until version 5.9.8, OpenDevelop add-ins used the API inherited from SharpDevelop: a hand-written `.addin` file that places
classes such as `AbstractMenuCommand` in the AddIn tree. OpenDevelop 6.0.0 replaces it with `OpenDevelop.Extensibility` and
deprecates it.

Deprecated means that these classes still exist in 6.0.0, and that the compiler reports warning `OD0001` where you use them. Do
not start a new add-in with them, and plan to move existing ones.

Some other old types are gone. 6.0.0 removed 49 public types of the `ICSharpCode.SharpDevelop` assembly that neither OpenDevelop nor
its own add-ins used, such as an unused NuGet engine and parts of the old class model. An add-in that uses one of them no longer
compiles against 6.0.0. They have no direct replacement; look for the task in the table below.

## What replaces what {#what-replaces-what}

| AddIn-tree API | OpenDevelop.Extensibility |
|---|---|
| A hand-written `.addin` file | `[Contribution]` classes; the build creates the file |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` and `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) with `ClientContextKey` |
| `IDoozer` | No direct counterpart. `HostContribution` covers some extension points of the IDE, in-process only. |
| A command that starts with the IDE | `RunAtStartup` in the `CommandConfiguration` |
| A pad | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| An options panel | [Settings](settings.md), or `OptionsPage` for a page of your own |

The static service classes are deprecated too. `Extensibility` works in both hosting models. Code that runs in the IDE process
and has no `Extensibility` at hand can use the service objects of `SD`, which are not deprecated.

| Static class | In an extension part | In-process, without `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | A `Setting`, read through `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` and the other build commands | `Workspaces().BuildAsync`, `RebuildAsync` or `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` or `RunAsync` | `SD.Debugger` |

## Move in two steps {#move-in-two-steps}

You do not have to rewrite everything at once.

1. **Change the contributions first.** Replace the `.addin` file and the command classes, and set
   `RequiresInProcessHosting = true` in your `ExtensionConfiguration`. The extension then still runs in the IDE process, where
   your existing code can use the services of the IDE.
2. **Then leave the IDE process.** Replace the calls to IDE services with `Extensibility`, and remove
   `RequiresInProcessHosting`. Skip this step if you need something that only works in-process.

## What to watch for {#what-to-watch-for}

- **Threads:** `ExecuteCommandAsync` runs on a background thread. Old commands ran on the UI thread. In-process commands that
  work on the IDE's own objects can derive from `MainThreadCommand`.
- **User shortcuts:** a shortcut that a user has changed belongs to the full class name of the command. Keep that name to keep
  the shortcut.
- **Item ids:** if other add-ins place their items next to yours, keep the old id with `ItemId`.
- **Identity:** keep the identity of the old manifest as the first argument of `ExtensionMetadata`, so that users get an update
  and not a second add-in.
- **Older versions of the IDE:** the ported add-in does not run on 5.9.8 or earlier. Leave your last old release available for
  those users.
