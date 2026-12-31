# Utökningsbarhet

Dokumentation och exempel för `OpenDevelop.Extensibility`, API:et för att skriva tillägg till [OpenDevelop](https://github.com/lextudio/OpenDevelop).

API:et är asynkront rakt igenom, och som standard körs ett tillägg i en egen process, så det kan inte krascha eller frysa utvecklingsmiljön. Utformningen följer Microsofts modell VisualStudio.Extensibility, men det är ett separat API: [Komma från Visual Studio](from-visual-studio.md) förklarar skillnaderna.

API:et finns från och med OpenDevelop 6.0.0. Den versionen markerar också AddIn-trädets API, ärvt från SharpDevelop (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` med flera), som föråldrat. Om du har ett sådant tillägg läser du [Flytta från AddIn-trädets API](from-addin-tree.md).

## Guider {#guides}

### Självstudie {#tutorial}

- [Kom igång](getting-started.md): skapa, kör och felsök ditt första tillägg.

### Instruktionsguider {#how-to-guides}

- [Kommandon](commands.md): menyer, verktygsfält, kortkommandon och sammanhang.
- [Lösningen och dess projekt](projects.md): läs och ändra lösningen, bygg och kör.
- [Redigerare och dokument](editor.md): läs och ändra text.
- [Verktygsfönster och dialogrutor](tool-windows.md): visa ditt eget användargränssnitt.
- [Inställningar](settings.md): alternativ som OpenDevelop lagrar och visar åt dig.
- [Paketering och publicering](publishing.md): ge ut ett `.odaddin`-paket.
- [Flytta från AddIn-trädets API](from-addin-tree.md): portera ett befintligt SharpDevelop- eller OpenDevelop-tillägg.
- [Komma från Visual Studio](from-visual-studio.md): namn och skillnader.

### Förklaring {#explanation}

- [Så fungerar tillägg](concepts.md): bidrag, processer, ögonblicksbilder och villkor.

### Referens {#reference}

[API-referensen](../../extensibility/reference/README.md) listar alla publika typer. Den täcker även områden som ännu inte har någon guide, till exempel språkservrar, felsökningsvisualiserare, redigerarmarginaler, CodeLens, anpassade redigerare och projektfrågor.

## Exempel {#samples}

| Exempel | Visar |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Ett kommando på menyn Verktyg, en fråga och en inställning |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Redigering av det aktiva dokumentet, ett kortkommando och ett aktiveringsvillkor |
| [WordCount](../../extensibility/samples/WordCount) | Ett verktygsfönster med en datakontext och en knapp |

Bygg dem mot en installerad OpenDevelop med .NET 11 SDK:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Om OpenDevelop inte finns på standardplatsen anger du först dess körbara fil i `OPENDEVELOP_APP_PATH`.
