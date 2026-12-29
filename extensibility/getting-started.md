# Getting started

This guide creates an extension with one command, runs it and shows where to go next.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Write a simple add-in](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Before you start {#before-you-start}

You need:

- OpenDevelop 6.0.0 or later, which contains the API and the build tools for it;
- the .NET 11 SDK.

You do not need the OpenDevelop source code.

## Create the project {#create-the-project}

In OpenDevelop, choose **File > New > Solution** and pick the **OpenDevelop Extension** template. It creates three files:

| File | Purpose |
|---|---|
| The project file | Sets `OpenDevelopUseExtensibility`, and finds the installed OpenDevelop to build against |
| `ExtensionEntryPoint.cs` | Names the extension, its version and its publisher |
| `HelloCommand.cs` | A command in the **Tools** menu |

You can also start from a copy of the [HelloCommand](samples/HelloCommand) sample. The samples keep their shared project
settings in [Directory.Build.props](samples/Directory.Build.props), so copy that file too.

## Look at the command {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` tells the build that this class adds something to the IDE.
- `CommandConfiguration` says what the command is called and where it appears.
- `ExecuteCommandAsync` runs when the user chooses the command.
- `Extensibility` is the way to every part of the API. `Shell()` is one of its areas.

There is no manifest to write. The build creates the `.addin` file from your `[Contribution]` classes.

## Run and debug it {#run-and-debug-it}

Press **F5** in OpenDevelop. A second OpenDevelop starts with your extension loaded and a configuration of its own, so your
normal settings are not affected. Choose **Tools > Say Hello**; the template's command has a similar name.

Without the IDE, build the project and start OpenDevelop with the output folder:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Use the path of your own OpenDevelop on Windows and Linux.

## If something does not work {#if-something-does-not-work}

| Symptom | Cause |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop is not in the default location. Set `OPENDEVELOP_APP_PATH` to its executable. |
| The build finds OpenDevelop, but not `OpenDevelop.Extensibility` | That OpenDevelop is too old. Install 6.0.0 or later. |
| The command is missing from the menu | The class has no `[Contribution]` attribute, or its configuration has no placement. |

## Next {#next}

Read [How extensions work](concepts.md), then the guide for the part you need.
