using OpenDevelop.Extensibility;

namespace WordCount;

/// <summary>Describes the extension to OpenDevelop. Each extension assembly has exactly one such class.</summary>
[Contribution]
public sealed class WordCountExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.WordCount", new Version(1, 0), "OpenDevelop", "Word Count Sample", "A tool window."),
	};
}
