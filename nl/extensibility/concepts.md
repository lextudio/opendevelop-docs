# Hoe extensies werken

Vijf ideeën verklaren het grootste deel van de API.

## 1. Bijdragen worden gedeclareerd, niet geregistreerd {#1-contributions-are-declared-not-registered}

Een extensie bestaat uit klassen en statische eigenschappen die met `[Contribution]` zijn gemarkeerd: opdrachten, hulpvensters, instellingen enzovoort. Precies één klasse is afgeleid van `Extension` en beschrijft de extensie als geheel:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Het eerste argument is de identiteit van de extensie. Houd deze in elke versie gelijk, want OpenDevelop gebruikt haar om updates te herkennen.

De build leest de configuraties en schrijft ze naar het `.addin`-manifest. OpenDevelop kan daardoor uw menu-items tonen zonder uw code te laden. Dit heeft één gevolg: een configuratie wordt tijdens het bouwen geëvalueerd en mag dus niet afhangen van iets wat pas tijdens het uitvoeren bekend is.

## 2. Een extensie draait in een eigen proces {#2-an-extension-runs-in-its-own-process}

Standaard start OpenDevelop uw extensie in een afzonderlijk proces, wanneer een van de bijdragen voor het eerst wordt gebruikt. Als de extensie crasht, blijft de IDE draaien.

Stel `RequiresInProcessHosting = true` in de `ExtensionConfiguration` alleen in als u iets nodig hebt dat alleen in het IDE-proces werkt, zoals een projecttype of een designerweergave. U geeft dan die bescherming op.

De API is in beide gevallen dezelfde.

## 3. Alles is asynchroon {#3-everything-is-asynchronous}

Elke aanroep van de IDE geeft een `Task` terug en heeft een `CancellationToken` als laatste parameter. Uw code wordt uitgevoerd op een achtergrondthread en nooit op de UI-thread van de IDE.

- Geef het token dat u hebt gekregen door.
- Blokkeer niet met `.Result` of `.Wait()`.

## 4. U krijgt momentopnamen en wijzigt dingen in batches {#4-you-get-snapshots-and-you-change-things-in-batches}

De API geeft u nooit een levend object van de IDE. U leest een *momentopname*, een onveranderlijke kopie van een document of project op één moment. Om iets te wijzigen verzendt u een *batch* die naar de momentopname verwijst:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Als de gebruiker iets heeft getypt nadat u de momentopname hebt genomen, mislukt de hele batch en verandert er niets. Controleer `response.Succeeded`, neem een nieuwe momentopname en probeer het opnieuw als dat zinvol is.

## 5. Voorwaarden zijn gegevens {#5-constraints-are-data}

`EnabledWhen` en `VisibleWhen` bepalen wanneer een opdracht beschikbaar is. Het zijn beschrijvingen die de IDE zelf evalueert, geen code van u, dus uw extensie hoeft niet te zijn geladen:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Combineer voorwaarden met `&`, `|` en `!`. `ClientContextKey` bevat de waarden die u kunt testen.

## De onderdelen van de API {#the-areas-of-the-api}

Binnen een bijdrage leidt `Extensibility` naar deze onderdelen:

| Onderdeel | Gebruik het voor |
|---|---|
| `Shell()` | Prompts, dialoogvensters, bestandskiezers, voortgang, het klembord, hulpvensters |
| `Documents()` | Bestanden openen, opslaan en sluiten, en documentgebeurtenissen |
| `Editor()` | De tekst, selectie en opties van geopende editors, en bewerkingen |
| `Workspaces()` | [De oplossing en haar projecten](projects.md) |
| `Views()` | Kanalen van het venster Uitvoer |
| `Languages()` | Diagnostische gegevens en taalservers |
| `Settings()` | Instellingen lezen en schrijven |
| `Configuration()` | Gegevens die uw extensie voor zichzelf opslaat |

## Uw eigen services {#your-own-services}

Overschrijf `InitializeServices` in de klasse `Extension` om services te registreren. Bijdragen ontvangen ze via hun constructors:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versies {#versions}

De API heeft een eigen versie, de *contractversie*, die los staat van de versie van OpenDevelop. Een nieuwe secundaire versie voegt alleen iets toe aan de API. Een nieuwe primaire versie kan onderdelen ervan verwijderen of wijzigen. Een extensie werkt op elke OpenDevelop met dezelfde primaire versie en minstens de secundaire versie waarmee ze is gebouwd. Anders schakelt OpenDevelop de extensie uit en vertelt de gebruiker waarom. Bouw dus tegen de oudste OpenDevelop die u wilt ondersteunen.

Deze belofte geldt niet voor:

- de [experimentele API](#experimental-api) hieronder
- de eigen klassen van de IDE, zoals de klasse die een `HostContribution` noemt. Ze zijn bedoeld voor extensies met `RequiresInProcessHosting` en kunnen in elke versie van OpenDevelop veranderen.
- namen die u als tekst schrijft: de paden van `CommandPlacement.AtPath` en afbeeldingsresources zoals `Icons.16x16.FindIcon`. Gebruik waar mogelijk `CommandPlacement.KnownPlacements` en `ImageMoniker.KnownValues`.

### Experimentele API {#experimental-api}

Sommige typen en leden hebben geen compatibiliteitsbelofte. De compiler meldt een fout wanneer u ze gebruikt, en de [API-naslag](../../extensibility/reference/README.md) vermeldt ze met de markering **Experimental**:

| Fout | Wat deze markeert |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, waarmee visuele designers worden toegevoegd. Alleen de eigen designers van OpenDevelop gebruiken het, omdat de vorm ervan nog verandert. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` en enkele andere leden, die de IDE zelf implementeert en aanroept. Extensies hebben ze niet nodig. |
| `ODEXT003` | Eigen API van OpenDevelop, waarvoor VisualStudio.Extensibility niets vergelijkbaars heeft. De vorm ervan staat nog niet vast. |

Ze kunnen in elke versie veranderen of verdwijnen, ook in secundaire versies. Als u een designer wilt uitbrengen, [open dan een issue](https://github.com/lextudio/OpenDevelop/issues) en vertel ons wat u nodig hebt.
