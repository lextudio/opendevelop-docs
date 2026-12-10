using OpenDevelop.Extensibility;

namespace InsertGuid;

/// <summary>Describes the extension to OpenDevelop. Each extension assembly has exactly one such class.</summary>
[Contribution]
public sealed class InsertGuidExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.InsertGuid", new Version(1, 0), "OpenDevelop", "Insert GUID Sample", "Edits the active document."),
	};
}
