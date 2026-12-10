using OpenDevelop.Extensibility.Editor;
using OpenDevelop.Extensibility.ToolWindows;

namespace WordCount;

/// <summary>The data context of <see cref="WordCountToolWindow"/>. Property changes reach the window by themselves.</summary>
public sealed class WordCountData : NotifyPropertyChangedObject
{
	const string Empty = "Run Tools > Count Words with a document open.";

	/// <summary>One instance, because the command fills it and the tool window shows it.</summary>
	public static WordCountData Shared { get; } = new();

	string summary = Empty;

	WordCountData()
	{
		Clear = new AsyncCommand((_, _) => {
			Summary = Empty;
			return Task.CompletedTask;
		});
	}

	public string Summary {
		get => summary;
		private set => SetProperty(ref summary, value);
	}

	public AsyncCommand Clear { get; }

	public void Update(TextViewSnapshot? view)
	{
		if (view is null) {
			Summary = Empty;
			return;
		}
		int words = view.Document.Text.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries).Length;
		Summary = $"{Path.GetFileName(view.FilePath)}: {words} words, {view.Document.Lines.Count} lines";
	}
}
