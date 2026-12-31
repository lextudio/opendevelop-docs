# Utvidbarhet

Dokumentasjon og eksempler for `OpenDevelop.Extensibility`, API-et for å skrive tillegg til [OpenDevelop](https://github.com/lextudio/OpenDevelop).

API-et er asynkront tvers igjennom, og som standard kjører en utvidelse i sin egen prosess, så den verken kan krasje eller fryse IDE-en. Utformingen følger Microsofts modell VisualStudio.Extensibility, men det er et eget API: [For deg som kommer fra Visual Studio](from-visual-studio.md) forklarer forskjellene.

API-et er tilgjengelig fra OpenDevelop 6.0.0. Den versjonen avvikler også AddIn-tre-API-et arvet fra SharpDevelop (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` og andre). Hvis du har et slikt tillegg, les [Flytte fra AddIn-tre-API-et](from-addin-tree.md).

## Veiledninger {#guides}

### Opplæring {#tutorial}

- [Kom i gang](getting-started.md): opprett, kjør og feilsøk din første utvidelse.

### Hvordan-veiledninger {#how-to-guides}

- [Kommandoer](commands.md): menyer, verktøylinjer, hurtigtaster og kontekst.
- [Løsningen og prosjektene i den](projects.md): les og endre løsningen, bygg og kjør.
- [Redigeringsprogrammet og dokumenter](editor.md): les og endre tekst.
- [Verktøyvinduer og dialogbokser](tool-windows.md): vis ditt eget brukergrensesnitt.
- [Innstillinger](settings.md): alternativer som OpenDevelop lagrer og viser for deg.
- [Pakke og publisere](publishing.md): gi ut en `.odaddin`-pakke.
- [Flytte fra AddIn-tre-API-et](from-addin-tree.md): flytt et eksisterende SharpDevelop- eller OpenDevelop-tillegg.
- [For deg som kommer fra Visual Studio](from-visual-studio.md): navn og forskjeller.

### Forklaring {#explanation}

- [Slik virker utvidelser](concepts.md): bidrag, prosesser, øyeblikksbilder og betingelser.

### Referanse {#reference}

[API-referansen](../../extensibility/reference/README.md) lister opp alle offentlige typer. Den dekker også områder som ikke har noen veiledning ennå, for eksempel språkservere, visualiseringer i feilsøkeren, marger i redigeringsprogrammet, kodelinser, egne redigeringsprogrammer og prosjektspørringer.

## Eksempler {#samples}

| Eksempel | Viser |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | En kommando på Verktøy-menyen, en ledetekst og en innstilling |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Redigering av det aktive dokumentet, en hurtigtast og en betingelse for aktivering |
| [WordCount](../../extensibility/samples/WordCount) | Et verktøyvindu med en datakontekst og en knapp |

Bygg dem mot en installert OpenDevelop med .NET 11 SDK:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Hvis OpenDevelop ikke ligger på standardplasseringen, setter du først `OPENDEVELOP_APP_PATH` til den kjørbare filen.
