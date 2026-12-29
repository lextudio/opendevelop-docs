# Extensibility

Documentation and samples for `OpenDevelop.Extensibility`, the API for writing add-ins for
[OpenDevelop](https://github.com/lextudio/OpenDevelop).

The API is asynchronous throughout, and by default an extension runs in its own process, so it cannot crash or freeze the
IDE. Its design follows Microsoft's VisualStudio.Extensibility model, but it is a separate API:
[Coming from Visual Studio](from-visual-studio.md) explains the differences.

The API is available from OpenDevelop 6.0.0. That version also deprecates the AddIn-tree API inherited from SharpDevelop
(`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` and others). If you have such an add-in, read
[Moving from the AddIn-tree API](from-addin-tree.md).

## Guides {#guides}

### Tutorial {#tutorial}

- [Getting started](getting-started.md): create, run and debug your first extension.

### How-to guides {#how-to-guides}

- [Commands](commands.md): menus, toolbars, shortcuts and context.
- [The solution and its projects](projects.md): read and change the solution, build and run.
- [Editor and documents](editor.md): read and change text.
- [Tool windows and dialogs](tool-windows.md): show your own user interface.
- [Settings](settings.md): options that OpenDevelop stores and shows for you.
- [Packaging and publishing](publishing.md): release an `.odaddin` package.
- [Moving from the AddIn-tree API](from-addin-tree.md): port an existing SharpDevelop or OpenDevelop add-in.
- [Coming from Visual Studio](from-visual-studio.md): names and differences.

### Explanation {#explanation}

- [How extensions work](concepts.md): contributions, processes, snapshots and constraints.

### Reference {#reference}

The [API reference](reference/README.md) lists every public type. It also covers areas that have no guide yet, such as
language servers, debugger visualizers, editor margins, code lenses, custom editors and project queries.

## Samples {#samples}

| Sample | Shows |
|---|---|
| [HelloCommand](samples/HelloCommand) | A command in the Tools menu, a prompt and a setting |
| [InsertGuid](samples/InsertGuid) | Editing the active document, a shortcut and an enabling constraint |
| [WordCount](samples/WordCount) | A tool window with a data context and a button |

Build them against an installed OpenDevelop with the .NET 11 SDK:

```bash
dotnet build extensibility/samples/Samples.slnx
```

If OpenDevelop is not in its default location, set `OPENDEVELOP_APP_PATH` to its executable first.
