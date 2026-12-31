# Så fungerar tillägg

Fem idéer förklarar det mesta av API:et.

## 1. Bidrag deklareras, de registreras inte {#1-contributions-are-declared-not-registered}

Ett tillägg består av klasser och statiska egenskaper markerade med `[Contribution]`: kommandon, verktygsfönster, inställningar och så vidare. Exakt en klass ärver från `Extension` och beskriver tillägget som helhet:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Det första argumentet är tilläggets identitet. Håll det oförändrat i varje version, eftersom OpenDevelop använder det för att känna igen uppdateringar.

Bygget läser konfigurationerna och skriver dem till manifestet `.addin`. OpenDevelop kan därför visa dina menyobjekt utan att läsa in din kod. Det får en konsekvens: en konfiguration utvärderas vid byggtillfället, så den får inte bero på något som är känt först vid körning.

## 2. Ett tillägg körs i en egen process {#2-an-extension-runs-in-its-own-process}

Som standard startar OpenDevelop ditt tillägg i en separat process, när ett av dess bidrag används första gången. Om tillägget kraschar fortsätter utvecklingsmiljön att köra.

Ange `RequiresInProcessHosting = true` i `ExtensionConfiguration` endast om du behöver något som bara fungerar i utvecklingsmiljöns process, till exempel en projekttyp eller en designervy. Då avstår du från det skyddet.

API:et är detsamma i båda fallen.

## 3. Allt är asynkront {#3-everything-is-asynchronous}

Varje anrop till utvecklingsmiljön returnerar en `Task` och tar en `CancellationToken` som sista parameter. Din kod körs på en bakgrundstråd och aldrig på utvecklingsmiljöns UI-tråd.

- Skicka vidare den token som du fick.
- Blockera inte med `.Result` eller `.Wait()`.

## 4. Du får ögonblicksbilder, och du ändrar saker i batchar {#4-you-get-snapshots-and-you-change-things-in-batches}

API:et ger dig aldrig ett levande objekt i utvecklingsmiljön. Du läser en *ögonblicksbild*, en oföränderlig kopia av ett dokument eller ett projekt vid en viss tidpunkt. För att ändra något skickar du en *batch* som refererar till ögonblicksbilden:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Om användaren har skrivit något efter att du tog ögonblicksbilden misslyckas batchen i sin helhet och ändrar ingenting. Kontrollera `response.Succeeded`, ta en ny ögonblicksbild och försök igen om det är rimligt.

## 5. Villkor är data {#5-constraints-are-data}

`EnabledWhen` och `VisibleWhen` avgör när ett kommando är tillgängligt. De är beskrivningar som utvecklingsmiljön utvärderar själv, inte din kod, så ditt tillägg behöver inte vara inläst:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Kombinera villkor med `&`, `|` och `!`. `ClientContextKey` listar de värden som du kan testa.

## API:ets områden {#the-areas-of-the-api}

Inuti ett bidrag leder `Extensibility` till dessa områden:

| Område | Använd det till |
|---|---|
| `Shell()` | Frågor, dialogrutor, filväljare, förlopp, Urklipp, verktygsfönster |
| `Documents()` | Öppna, spara och stänga filer, och dokumenthändelser |
| `Editor()` | Text, markering och alternativ i öppna redigerare, och redigeringar |
| `Workspaces()` | [Lösningen och dess projekt](projects.md) |
| `Views()` | Kanaler i panelen Utdata |
| `Languages()` | Diagnostik och språkservrar |
| `Settings()` | Läsa och skriva inställningar |
| `Configuration()` | Data som ditt tillägg lagrar för sin egen del |

## Dina egna tjänster {#your-own-services}

Åsidosätt `InitializeServices` i klassen `Extension` för att registrera tjänster. Bidragen får dem genom sina konstruktorer:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versioner {#versions}

API:et har en egen version, *kontraktsversionen*, som är oberoende av OpenDevelops version. En ny delversion lägger bara till i API:et. En ny huvudversion kan ta bort eller ändra delar av det. Ett tillägg körs på varje OpenDevelop med samma huvudversion och minst den delversion som det byggdes med. Annars inaktiverar OpenDevelop det och talar om för användaren varför. Bygg därför mot den äldsta OpenDevelop som du vill stödja.

Det här löftet omfattar inte:

- det [experimentella API:et](#experimental-api) nedan
- utvecklingsmiljöns egna klasser, till exempel den som en `HostContribution` namnger. De är till för tillägg med `RequiresInProcessHosting` och kan ändras i varje version av OpenDevelop.
- namn som du skriver som text: sökvägarna i `CommandPlacement.AtPath`, och bildresurser som `Icons.16x16.FindIcon`. Använd `CommandPlacement.KnownPlacements` och `ImageMoniker.KnownValues` där du kan.

### Experimentellt API {#experimental-api}

Vissa typer och medlemmar ger inget kompatibilitetslöfte. Kompilatorn rapporterar ett fel när du använder dem, och [API-referensen](../../extensibility/reference/README.md) listar dem med märkningen **Experimental**:

| Fel | Vad det markerar |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, som lägger till visuella designers. Endast OpenDevelops egna designers använder det, eftersom dess form fortfarande ändras. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` och några andra medlemmar, som utvecklingsmiljön själv implementerar och anropar. Tillägg behöver dem inte. |
| `ODEXT003` | OpenDevelops eget API, som VisualStudio.Extensibility inte har någon motsvarighet till. Dess form är inte fastställd än. |

De kan ändras eller försvinna i varje version, även delversioner. Om du vill leverera en designer, [öppna ett ärende](https://github.com/lextudio/OpenDevelop/issues) och berätta vad du behöver.
