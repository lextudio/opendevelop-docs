# Uitbreidbaarheid

Documentatie en voorbeelden voor `OpenDevelop.Extensibility`, de API voor het schrijven van invoegtoepassingen voor [OpenDevelop](https://github.com/lextudio/OpenDevelop).

De API is volledig asynchroon en een extensie draait standaard in een eigen proces, zodat ze de IDE niet kan laten crashen of vastlopen. Het ontwerp volgt het model VisualStudio.Extensibility van Microsoft, maar het is een afzonderlijke API: [Overstappen van Visual Studio](from-visual-studio.md) legt de verschillen uit.

De API is beschikbaar vanaf OpenDevelop 6.0.0. Die versie markeert ook de van SharpDevelop geërfde AddIn-tree-API als verouderd (`AbstractMenuCommand`, `IConditionEvaluator`, `IDoozer` en andere). Als u zo’n invoegtoepassing hebt, lees dan [Overstappen van de AddIn-tree-API](from-addin-tree.md).

## Handleidingen {#guides}

### Zelfstudie {#tutorial}

- [Aan de slag](getting-started.md): uw eerste extensie maken, uitvoeren en debuggen.

### Instructies {#how-to-guides}

- [Opdrachten](commands.md): menu’s, werkbalken, sneltoetsen en context.
- [De oplossing en haar projecten](projects.md): de oplossing lezen en wijzigen, bouwen en uitvoeren.
- [Editor en documenten](editor.md): tekst lezen en wijzigen.
- [Hulpvensters en dialoogvensters](tool-windows.md): uw eigen gebruikersinterface tonen.
- [Instellingen](settings.md): opties die OpenDevelop voor u opslaat en toont.
- [Verpakken en publiceren](publishing.md): een `.odaddin`-pakket uitbrengen.
- [Overstappen van de AddIn-tree-API](from-addin-tree.md): een bestaande invoegtoepassing voor SharpDevelop of OpenDevelop overzetten.
- [Overstappen van Visual Studio](from-visual-studio.md): namen en verschillen.

### Uitleg {#explanation}

- [Hoe extensies werken](concepts.md): bijdragen, processen, momentopnamen en voorwaarden.

### Naslag {#reference}

De [API-naslag](../../extensibility/reference/README.md) bevat elk openbaar type. Ze behandelt ook onderdelen waarvoor nog geen handleiding bestaat, zoals taalservers, visualizers voor de debugger, editormarges, code lenses, aangepaste editors en projectquery’s.

## Voorbeelden {#samples}

| Voorbeeld | Laat zien |
|---|---|
| [HelloCommand](../../extensibility/samples/HelloCommand) | Een opdracht in het menu Extra, een prompt en een instelling |
| [InsertGuid](../../extensibility/samples/InsertGuid) | Het actieve document bewerken, een sneltoets en een voorwaarde voor inschakelen |
| [WordCount](../../extensibility/samples/WordCount) | Een hulpvenster met een gegevenscontext en een knop |

Bouw ze tegen een geïnstalleerde OpenDevelop met de .NET 11 SDK:

```bash
dotnet build extensibility/samples/Samples.slnx
```

Als OpenDevelop niet op de standaardlocatie staat, stelt u eerst `OPENDEVELOP_APP_PATH` in op het uitvoerbare bestand.
