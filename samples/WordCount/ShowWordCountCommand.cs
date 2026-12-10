using OpenDevelop.Extensibility;
using OpenDevelop.Extensibility.Commands;
using OpenDevelop.Extensibility.Editor;
using OpenDevelop.Extensibility.Shell;
using OpenDevelop.Extensibility.ToolWindows;

namespace WordCount;

/// <summary>Counts the words of the active document and shows the result in the tool window.</summary>
[Contribution]
public sealed class ShowWordCountCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Count Words") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		TextViewSnapshot? view = await Extensibility.Editor().GetActiveTextViewAsync(context, cancellationToken);
		WordCountData.Shared.Update(view);
		await Extensibility.Shell().ShowToolWindowAsync<WordCountToolWindow>(activate: true, cancellationToken);
	}
}
