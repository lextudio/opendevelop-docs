using OpenDevelop.Extensibility;

namespace HelloCommand;

/// <summary>Describes the extension to OpenDevelop. Each extension assembly has exactly one such class.</summary>
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample", "A command with a setting."),
	};
}
