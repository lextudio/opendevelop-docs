using OpenDevelop.Extensibility;
using OpenDevelop.Extensibility.Settings;

namespace HelloCommand;

/// <summary>The extension's settings. OpenDevelop shows them on the extension's page in Tools > Options.</summary>
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
