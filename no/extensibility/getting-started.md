# Kom i gang

Denne veiledningen oppretter en utvidelse med én kommando, kjører den og viser hvor du går videre.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Skriv et enkelt tillegg](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Før du begynner {#before-you-start}

Du trenger:

- OpenDevelop 6.0.0 eller nyere, som inneholder API-et og byggeverktøyene til det;
- .NET 11 SDK.

Du trenger ikke kildekoden til OpenDevelop.

## Opprette prosjektet {#create-the-project}

I OpenDevelop velger du **Fil > Ny > Løsning** og velger malen **OpenDevelop Extension**. Den oppretter tre filer:

| Fil | Formål |
|---|---|
| Prosjektfilen | Angir `OpenDevelopUseExtensibility`, og finner den installerte OpenDevelop som det bygges mot |
| `ExtensionEntryPoint.cs` | Gir navn til utvidelsen, versjonen og utgiveren |
| `HelloCommand.cs` | En kommando på **Verktøy**-menyen |

Du kan også starte fra en kopi av eksemplet [HelloCommand](../../extensibility/samples/HelloCommand). Eksemplene har de felles prosjektinnstillingene i [Directory.Build.props](../../extensibility/samples/Directory.Build.props), så kopier den filen også.

## Se på kommandoen {#look-at-the-command}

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

- `[Contribution]` forteller byggingen at denne klassen tilføyer noe til IDE-en.
- `CommandConfiguration` sier hva kommandoen heter og hvor den vises.
- `ExecuteCommandAsync` kjører når brukeren velger kommandoen.
- `Extensibility` er veien til alle deler av API-et. `Shell()` er ett av områdene.

Du trenger ikke skrive noe manifest. Byggingen oppretter `.addin`-filen fra `[Contribution]`-klassene dine.

## Kjøre og feilsøke den {#run-and-debug-it}

Trykk på **F5** i OpenDevelop. En OpenDevelop nummer to starter med utvidelsen din lastet inn og en egen konfigurasjon, så de vanlige innstillingene dine påvirkes ikke. Velg **Verktøy > Say Hello**; kommandoen i malen har et lignende navn.

Uten IDE-en bygger du prosjektet og starter OpenDevelop med utdatamappen:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Bruk banen til din egen OpenDevelop på Windows og Linux.

## Hvis noe ikke virker {#if-something-does-not-work}

| Symptom | Årsak |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop ligger ikke på standardplasseringen. Sett `OPENDEVELOP_APP_PATH` til den kjørbare filen. |
| Byggingen finner OpenDevelop, men ikke `OpenDevelop.Extensibility` | Den OpenDevelop-versjonen er for gammel. Installer 6.0.0 eller nyere. |
| Kommandoen mangler på menyen | Klassen har ikke noe `[Contribution]`-attributt, eller konfigurasjonen har ingen plassering. |

## Neste {#next}

Les [Slik virker utvidelser](concepts.md), og deretter veiledningen for den delen du trenger.
