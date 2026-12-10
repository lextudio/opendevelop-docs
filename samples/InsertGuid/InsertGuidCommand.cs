using OpenDevelop.Extensibility;
using OpenDevelop.Extensibility.Commands;
using OpenDevelop.Extensibility.Editor;
using OpenDevelop.Extensibility.Shell;

namespace InsertGuid;

/// <summary>Replaces the selection, or inserts at the caret, with a new GUID.</summary>
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		// Evaluated by OpenDevelop without loading this extension.
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		EditorExtensibility editor = Extensibility.Editor();
		TextViewSnapshot? view = await editor.GetActiveTextViewAsync(context, cancellationToken);
		if (view is null)
			return;

		string guid = Guid.NewGuid().ToString();
		EditResponse response = await editor.EditAsync(
			batch => batch.Replace(view.Document, view.Selection, guid),
			cancellationToken);

		// The document changed after the snapshot was taken, so nothing was edited.
		if (!response.Succeeded)
			await Extensibility.Shell().ShowPromptAsync(response.Message, PromptOptions.ErrorConfirm, cancellationToken);
	}
}
