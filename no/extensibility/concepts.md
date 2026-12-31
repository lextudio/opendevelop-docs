# Slik virker utvidelser

Fem ideer forklarer det meste av API-et.

## 1. Bidrag deklareres, de registreres ikke {#1-contributions-are-declared-not-registered}

En utvidelse består av klasser og statiske egenskaper merket `[Contribution]`: kommandoer, verktøyvinduer, innstillinger og så videre. Nøyaktig én klasse arver fra `Extension` og beskriver utvidelsen som helhet:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Det første argumentet er identiteten til utvidelsen. Hold den lik i alle versjoner, for OpenDevelop bruker den til å kjenne igjen oppdateringer.

Byggingen leser konfigurasjonene og skriver dem til `.addin`-manifestet. OpenDevelop kan derfor vise menyelementene dine uten å laste inn koden din. Det har én konsekvens: En konfigurasjon evalueres ved byggetidspunktet, så den kan ikke avhenge av noe som bare er kjent ved kjøretid.

## 2. En utvidelse kjører i sin egen prosess {#2-an-extension-runs-in-its-own-process}

Som standard starter OpenDevelop utvidelsen din i en egen prosess når et av bidragene brukes første gang. Hvis utvidelsen krasjer, fortsetter IDE-en å kjøre.

Sett `RequiresInProcessHosting = true` i `ExtensionConfiguration` bare hvis du trenger noe som kun virker i IDE-prosessen, for eksempel en prosjekttype eller en designervisning. Da gir du opp denne beskyttelsen.

API-et er det samme i begge tilfeller.

## 3. Alt er asynkront {#3-everything-is-asynchronous}

Hvert kall til IDE-en returnerer en `Task` og tar en `CancellationToken` som siste parameter. Koden din kjører på en bakgrunnstråd og aldri på UI-tråden i IDE-en.

- Send videre tokenet du fikk.
- Ikke blokker med `.Result` eller `.Wait()`.

## 4. Du får øyeblikksbilder, og du endrer ting i satser {#4-you-get-snapshots-and-you-change-things-in-batches}

API-et gir deg aldri et levende objekt fra IDE-en. Du leser et *øyeblikksbilde*, en uforanderlig kopi av et dokument eller et prosjekt på ett tidspunkt. For å endre noe sender du en *sats* som viser til øyeblikksbildet:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Hvis brukeren skrev noe etter at du tok øyeblikksbildet, mislykkes hele satsen og endrer ingenting. Kontroller `response.Succeeded`, ta et nytt øyeblikksbilde og prøv igjen hvis det gir mening.

## 5. Betingelser er data {#5-constraints-are-data}

`EnabledWhen` og `VisibleWhen` avgjør når en kommando er tilgjengelig. De er beskrivelser som IDE-en evaluerer selv, ikke kode av deg, så utvidelsen din trenger ikke å være lastet inn:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Kombiner betingelser med `&`, `|` og `!`. `ClientContextKey` lister opp verdiene du kan teste.

## Områdene i API-et {#the-areas-of-the-api}

Inne i et bidrag fører `Extensibility` til disse områdene:

| Område | Bruk det til |
|---|---|
| `Shell()` | Ledetekster, dialogbokser, filvelgere, fremdrift, utklippstavlen, verktøyvinduer |
| `Documents()` | Åpne, lagre og lukke filer, og dokumenthendelser |
| `Editor()` | Teksten, merkingen og alternativene i åpne redigeringsprogrammer, og redigeringer |
| `Workspaces()` | [Løsningen og prosjektene i den](projects.md) |
| `Views()` | Kanaler i panelet Utdata |
| `Languages()` | Diagnostikk og språkservere |
| `Settings()` | Lese og skrive innstillinger |
| `Configuration()` | Data som utvidelsen din lagrer for seg selv |

## Dine egne tjenester {#your-own-services}

Overstyr `InitializeServices` i `Extension`-klassen for å registrere tjenester. Bidragene får dem gjennom konstruktørene sine:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versjoner {#versions}

API-et har sin egen versjon, *kontraktversjonen*, som er uavhengig av OpenDevelop-versjonen. En ny underversjon legger bare til i API-et. En ny hovedversjon kan fjerne eller endre deler av det. En utvidelse kjører på alle OpenDevelop-versjoner med samme hovedversjon og minst den underversjonen den ble bygget med. Ellers deaktiverer OpenDevelop den og forteller brukeren hvorfor. Bygg derfor mot den eldste OpenDevelop-versjonen du vil støtte.

Dette løftet omfatter ikke:

- [det eksperimentelle API-et](#experimental-api) nedenfor
- IDE-ens egne klasser, for eksempel den som en `HostContribution` navngir. De er for utvidelser med `RequiresInProcessHosting`, og kan endres i hver OpenDevelop-versjon.
- navn som du skriver som tekst: banene til `CommandPlacement.AtPath`, og bilderessurser som `Icons.16x16.FindIcon`. Bruk `CommandPlacement.KnownPlacements` og `ImageMoniker.KnownValues` der du kan.

### Eksperimentelt API {#experimental-api}

Noen typer og medlemmer har ikke noe kompatibilitetsløfte. Kompilatoren rapporterer en feil når du bruker dem, og [API-referansen](../../extensibility/reference/README.md) lister dem opp med merket **Experimental**:

| Feil | Hva den merker |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, som legger til visuelle designere. Bare OpenDevelops egne designere bruker det, fordi formen fortsatt endres. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` og noen få andre medlemmer, som IDE-en selv implementerer og kaller. Utvidelser trenger dem ikke. |
| `ODEXT003` | API som er OpenDevelops eget, og som VisualStudio.Extensibility ikke har noe tilsvarende til. Formen er ikke fastsatt ennå. |

De kan endres eller forsvinne i hver versjon, også underversjoner. Hvis du vil levere en designer, kan du [åpne en sak](https://github.com/lextudio/OpenDevelop/issues) og fortelle oss hva du trenger.
