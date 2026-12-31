# Aan de slag

Deze handleiding maakt een extensie met één opdracht, voert deze uit en laat zien waar u verder kunt.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Schrijf een eenvoudige invoegtoepassing](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Voordat u begint {#before-you-start}

U hebt nodig:

- OpenDevelop 6.0.0 of later, dat de API en de bouwhulpprogramma’s ervoor bevat;
- de .NET 11 SDK.

U hebt de broncode van OpenDevelop niet nodig.

## Het project maken {#create-the-project}

Kies in OpenDevelop **Bestand > Nieuw > Oplossing** en kies het sjabloon **OpenDevelop Extension**. Dit maakt drie bestanden:

| Bestand | Doel |
|---|---|
| Het projectbestand | Stelt `OpenDevelopUseExtensibility` in en zoekt de geïnstalleerde OpenDevelop om tegen te bouwen |
| `ExtensionEntryPoint.cs` | Geeft de extensie, de versie en de uitgever een naam |
| `HelloCommand.cs` | Een opdracht in het menu **Extra** |

U kunt ook beginnen met een kopie van het voorbeeld [HelloCommand](../../extensibility/samples/HelloCommand). De voorbeelden bewaren hun gedeelde projectinstellingen in [Directory.Build.props](../../extensibility/samples/Directory.Build.props), dus kopieer dat bestand ook.

## De opdracht bekijken {#look-at-the-command}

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

- `[Contribution]` vertelt de build dat deze klasse iets aan de IDE toevoegt.
- `CommandConfiguration` geeft aan hoe de opdracht heet en waar deze verschijnt.
- `ExecuteCommandAsync` wordt uitgevoerd wanneer de gebruiker de opdracht kiest.
- `Extensibility` is de toegang tot elk deel van de API. `Shell()` is een van de onderdelen.

U hoeft geen manifest te schrijven. De build maakt het `.addin`-bestand uit uw `[Contribution]`-klassen.

## Uitvoeren en debuggen {#run-and-debug-it}

Druk in OpenDevelop op **F5**. Er start een tweede OpenDevelop met uw extensie geladen en een eigen configuratie, zodat uw normale instellingen niet worden beïnvloed. Kies **Extra > Say Hello**; de opdracht van het sjabloon heeft een vergelijkbare naam.

Zonder de IDE: bouw het project en start OpenDevelop met de uitvoermap:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Gebruik op Windows en Linux het pad van uw eigen OpenDevelop.

## Als iets niet werkt {#if-something-does-not-work}

| Verschijnsel | Oorzaak |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop staat niet op de standaardlocatie. Stel `OPENDEVELOP_APP_PATH` in op het uitvoerbare bestand. |
| De build vindt OpenDevelop, maar niet `OpenDevelop.Extensibility` | Die OpenDevelop is te oud. Installeer 6.0.0 of later. |
| De opdracht ontbreekt in het menu | De klasse heeft geen kenmerk `[Contribution]`, of de configuratie heeft geen plaatsing. |

## Volgende stap {#next}

Lees [Hoe extensies werken](concepts.md) en daarna de handleiding voor het onderdeel dat u nodig hebt.
