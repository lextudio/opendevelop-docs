using OpenDevelop.Extensibility;
using OpenDevelop.Extensibility.ToolWindows;

namespace WordCount;

/// <summary>A tool window. OpenDevelop renders the XAML in its own process and binds it to the data context.</summary>
[Contribution]
public sealed class WordCountToolWindow : ToolWindow
{
	public override ToolWindowConfiguration ToolWindowConfiguration => new("Word Count") {
		Placement = ToolWindowPlacement.Bottom,
		// Shown by the command, not as part of the default layout.
		AllowAutoCreation = false,
	};

	public override Task<RemoteUserControl> GetContentAsync(CancellationToken cancellationToken)
		=> Task.FromResult(new RemoteUserControl(WordCountData.Shared, Xaml));

	const string Xaml = """
		<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
		            xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml" Margin="8">
		  <TextBlock x:Name="SummaryText" Text="{Binding Summary}" />
		  <Button x:Name="ClearButton" Content="Clear" Command="{Binding Clear}" Margin="0,8,0,0" HorizontalAlignment="Left" />
		</StackPanel>
		""";
}
