# Komennot

Komento on jotakin, minkä käyttäjä voi suorittaa valikosta, työkaluriviltä tai näppäimistöltä. Periytä luokka luokasta `Command`, merkitse se määritteellä `[Contribution]` ja kuvaa se `CommandConfiguration`-oliossa.

```csharp
[Contribution]
public sealed class InsertGuidCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Insert New GUID") {
		Placements = [CommandPlacement.KnownPlacements.EditMenu, CommandPlacement.KnownPlacements.EditorContextMenu],
		Shortcuts = [new CommandShortcut(ModifierKey.Control | ModifierKey.Alt, "G")],
		EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, ".+"),
	};

	// ...
}
```

Koko koodi on [InsertGuid](../../extensibility/samples/InsertGuid)-esimerkissä.

## Missä komento näkyy {#where-a-command-appears}

`CommandPlacement.KnownPlacements` luettelee IDE:n valikot, pikavalikot ja työkalurivit. Komennolla voi olla useita sijoituksia.

| Kun haluat | Käytä |
|---|---|
| Järjestää komentosi valikon sisällä | `Order` sekä `SeparatorBefore` yläpuolelle tulevaa viivaa varten |
| Sijoittaa komennon jonkin IDE:n kohdan viereen | `InsertBefore` tai `InsertAfter` ja kyseisen kohdan id |
| Käyttää eri järjestystä vain yhdessä sijoituksessa | `placement.WithPriority(...)` tai `placement.WithInsertPosition(...)` |
| Luoda alivalikon | `CommandPlacement.Submenu(...)` tai `MenuConfiguration` lapsikohtineen |

## Miltä komento näyttää {#how-it-looks}

- `Icon` saa arvokseen jonkin `ImageMoniker.KnownValues`-arvoista tai IDE:n kuvaresurssin nimen.
- `IconSettings` valitsee, näytetäänkö pelkkä kuvake vai kuvake ja teksti.
- `TooltipText` on työkaluvihje.

## Pikanäppäimet {#shortcuts}

`CommandShortcut` on yksi näppäin muunnosnäppäimineen tai kaksi peräkkäin yhdistelmänä, kuten `Ctrl+K, Ctrl+C`. Näppäimillä on WPF:n `Key`-luetteloinnin nimet: `G`, `F8`, `D1`, `OemPlus`. Pikanäppäimet ovat vain oletuksia. Käyttäjät muuttavat niitä kohdassa **Työkalut > Asetukset > Yleiset > Näppäimistö**.

Aseta pikanäppäimen `ActivationConstraint`, kun näppäimen pitäisi suorittaa komento vain tietyissä paikoissa. Kun rajoite ei ole voimassa, muut komennot voivat käyttää näppäintä. Käyttäjän itse valitsema pikanäppäin toimii aina.

## Milloin komento on käytettävissä {#when-it-is-available}

Käytä `EnabledWhen`- ja `VisibleWhen`-ominaisuuksia ehtoihin, jotka IDE voi arvioida itse; [Miten laajennukset toimivat](concepts.md#5-constraints-are-data) kuvaa ne. Jos vain koodisi tietää vastauksen, kutsu `SetEnabledState`- tai `SetVisibilityState`-metodia. Kumpikin ohittaa rajoitteen, kunnes annat arvon `null`.

Aseta `DisableDuringExecution`, jotta komento ohitetaan, kun se on vielä käynnissä.

## Mitä käyttäjä katseli {#what-the-user-was-looking-at}

`IClientContext` kuvaa hetken, jolloin käyttäjä suoritti komennon:

| Kutsu | Tulos |
|---|---|
| `context.GetActiveDocumentPathAsync(...)` | Aktiivinen asiakirja |
| `context.GetSelectedPathAsync(...)` | Napsautettu kohde, kuten tiedosto Ratkaisunhallinnassa |
| `Extensibility.Editor().GetActiveTextViewAsync(context, ...)` | Aktiivisen editorin teksti, valinta ja kohdistin |

Kaikki palauttavat arvon `null`, jos sellaista ei ole, joten tarkista se.

## Muunlaiset komennot {#other-kinds-of-commands}

- **Valintaruutu:** periytä luokasta `ToggleCommand` ja aseta `IsChecked`.
- **Jokaisella käynnistyksellä:** aseta `RunAtStartup`. Silloin IDE käynnistää prosessisi joka kerta, joten käytä tätä säästeliäästi.
- **Luettelo, joka tunnetaan vasta ajon aikana:** katso `DynamicCommandAnchor`.

[Viitteessä](../../extensibility/reference/OpenDevelop.Extensibility.Commands.md) ovat yksityiskohdat.
