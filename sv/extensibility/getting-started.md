# Kom igång

Den här guiden skapar ett tillägg med ett kommando, kör det och visar vart du går härnäst.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Skriv ett enkelt tillägg](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Innan du börjar {#before-you-start}

Du behöver:

- OpenDevelop 6.0.0 eller senare, som innehåller API:et och byggverktygen för det;
- .NET 11 SDK.

Du behöver inte OpenDevelops källkod.

## Skapa projektet {#create-the-project}

I OpenDevelop väljer du **Arkiv > Nytt > Lösning** och markerar mallen **OpenDevelop Extension**. Den skapar tre filer:

| Fil | Syfte |
|---|---|
| Projektfilen | Anger `OpenDevelopUseExtensibility` och hittar den installerade OpenDevelop att bygga mot |
| `ExtensionEntryPoint.cs` | Namnger tillägget, dess version och dess utgivare |
| `HelloCommand.cs` | Ett kommando på menyn **Verktyg** |

Du kan också utgå från en kopia av exemplet [HelloCommand](../../extensibility/samples/HelloCommand). Exemplen har sina gemensamma projektinställningar i [Directory.Build.props](../../extensibility/samples/Directory.Build.props), så kopiera även den filen.

## Titta på kommandot {#look-at-the-command}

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

- `[Contribution]` talar om för bygget att den här klassen lägger till något i utvecklingsmiljön.
- `CommandConfiguration` anger vad kommandot heter och var det visas.
- `ExecuteCommandAsync` körs när användaren väljer kommandot.
- `Extensibility` är vägen till alla delar av API:et. `Shell()` är ett av dess områden.

Det finns inget manifest att skriva. Bygget skapar `.addin`-filen från dina `[Contribution]`-klasser.

## Kör och felsök det {#run-and-debug-it}

Tryck på **F5** i OpenDevelop. En andra OpenDevelop startar med ditt tillägg inläst och med en egen konfiguration, så dina vanliga inställningar påverkas inte. Välj **Verktyg > Say Hello**; mallens kommando har ett liknande namn.

Utan utvecklingsmiljön bygger du projektet och startar OpenDevelop med utdatamappen:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Använd sökvägen till din egen OpenDevelop på Windows och Linux.

## Om något inte fungerar {#if-something-does-not-work}

| Symptom | Orsak |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop finns inte på standardplatsen. Ange dess körbara fil i `OPENDEVELOP_APP_PATH`. |
| Bygget hittar OpenDevelop, men inte `OpenDevelop.Extensibility` | Den OpenDevelop är för gammal. Installera 6.0.0 eller senare. |
| Kommandot saknas på menyn | Klassen har inget `[Contribution]`-attribut, eller så har dess konfiguration ingen placering. |

## Härnäst {#next}

Läs [Så fungerar tillägg](concepts.md) och sedan guiden för den del som du behöver.
