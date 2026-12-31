# How extensions work

Five ideas explain most of the API.

## 1. Contributions are declared, not registered {#1-contributions-are-declared-not-registered}

An extension consists of classes and static properties marked `[Contribution]`: commands, tool windows, settings and so on.
Exactly one class derives from `Extension` and describes the extension as a whole:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

The first argument is the identity of the extension. Keep it the same in every version, because OpenDevelop uses it to
recognize updates.

The build reads the configurations and writes them to the `.addin` manifest. OpenDevelop can therefore show your menu items
without loading your code. This has one consequence: a configuration is evaluated at build time, so it must not depend on
anything that is only known at run time.

## 2. An extension runs in its own process {#2-an-extension-runs-in-its-own-process}

By default, OpenDevelop starts your extension in a separate process, when one of its contributions is first used. If the
extension crashes, the IDE keeps running.

Set `RequiresInProcessHosting = true` in the `ExtensionConfiguration` only if you need something that works in the IDE
process alone, such as a project type or a designer view. You then give up that protection.

The API is the same in both cases.

## 3. Everything is asynchronous {#3-everything-is-asynchronous}

Every call to the IDE returns a `Task` and takes a `CancellationToken` as its last parameter. Your code runs on a background
thread and never on the UI thread of the IDE.

- Pass on the token that you were given.
- Do not block with `.Result` or `.Wait()`.

## 4. You get snapshots, and you change things in batches {#4-you-get-snapshots-and-you-change-things-in-batches}

The API never gives you a live object of the IDE. You read a *snapshot*, an unchanging copy of a document or a project at
one moment. To change something, you send a *batch* that refers to the snapshot:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

If the user typed something after you took the snapshot, the batch fails as a whole and changes nothing. Check
`response.Succeeded`, take a new snapshot and try again if that makes sense.

## 5. Constraints are data {#5-constraints-are-data}

`EnabledWhen` and `VisibleWhen` decide when a command is available. They are descriptions that the IDE evaluates itself, not
code of yours, so your extension does not have to be loaded:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Combine constraints with `&`, `|` and `!`. `ClientContextKey` lists the values you can test.

## The areas of the API {#the-areas-of-the-api}

Inside a contribution, `Extensibility` leads to these areas:

| Area | Use it for |
|---|---|
| `Shell()` | Prompts, dialogs, file pickers, progress, the clipboard, tool windows |
| `Documents()` | Opening, saving and closing files, and document events |
| `Editor()` | The text, selection and options of open editors, and edits |
| `Workspaces()` | [The solution and its projects](projects.md) |
| `Views()` | Channels of the Output pad |
| `Languages()` | Diagnostics and language servers |
| `Settings()` | Reading and writing settings |
| `Configuration()` | Data that your extension stores for itself |

## Your own services {#your-own-services}

Override `InitializeServices` in the `Extension` class to register services. Contributions receive them through their
constructors:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versions {#versions}

The API has a version of its own, the *contract version*, which is independent of the OpenDevelop version. A new minor
version only adds to the API. A new major version may remove or change parts of it. An extension runs on every OpenDevelop
with the same major version and at least the minor version it was built with. Otherwise OpenDevelop disables it and tells
the user why. So build against the oldest OpenDevelop that you want to support.

This promise does not cover:

- the [experimental API](#experimental-api) below
- the IDE's own classes, such as the one that a `HostContribution` names. They are for extensions with
  `RequiresInProcessHosting`, and may change in every OpenDevelop version.
- names that you write as text: the paths of `CommandPlacement.AtPath`, and image resources such as `Icons.16x16.FindIcon`.
  Use `CommandPlacement.KnownPlacements` and `ImageMoniker.KnownValues` where you can.

### Experimental API {#experimental-api}

Some types and members carry no compatibility promise. The compiler reports an error when you use them,
and the [API reference](reference/README.md) lists them with the mark **Experimental**:

| Error | What it marks |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, which adds visual designers. Only OpenDevelop's own designers use it, because its shape still changes. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` and a few other members, which the IDE itself implements and calls. Extensions do not need them. |
| `ODEXT003` | API of OpenDevelop's own, for which VisualStudio.Extensibility has nothing like it. Its shape is not settled yet. |

They may change or disappear in every version, including minor ones. If you want to ship a designer, please
[open an issue](https://github.com/lextudio/OpenDevelop/issues) and tell us what you need.
