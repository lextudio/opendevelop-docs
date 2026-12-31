# Keystone Shell: producten op basis van de OpenDevelop-host {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell is een experiment dat OpenDevelop terugsnoeit tot zelfstandige producten. Een product is het venster van OpenDevelop en de lader van invoegtoepassingen, met een eigen naam en pictogram, alleen de delen van de IDE die het nodig heeft en een of meer extensies. Visual Studio had hetzelfde idee met de geïsoleerde shell. "Keystone Shell" is een codenaam, net als Keystone zelf.

Deze pagina legt uit hoe het werkt en waarom. Ze legt niet uit hoe u een product bouwt, omdat daar nog geen SDK voor is.

::: warning Stand van zaken
De standaard is een concept en is tijdens 6.x experimenteel. Er bestaan drie producten ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) en [OpenProbe](../tools/openprobe.md)), en ik heb ze alleen lokaal op macOS met Apple silicon gebouwd en uitgeprobeerd. Er is niets te downloaden, en Windows en Linux zijn niet uitgeprobeerd.
:::

## Het idee {#the-idea}

Een deel van wat OpenDevelop doet, is ook nuttig zonder een IDE eromheen: containers beheren, een gecompileerde bibliotheek lezen, een programma profileren. In plaats van voor elk daarvan een tweede app te schrijven, is de extensie die het werk doet dezelfde als die de IDE laadt. Het product voegt alleen een naam, een pictogram en een lijst toe.

Daaruit volgen vier regels:

- **Eén extensie, twee plekken.** Een product bevat geen functiecode. De functies zitten in extensies die ook ongewijzigd in de IDE worden geladen, en een extensie vraagt nooit in welk product ze draait. Ze vraagt of een mogelijkheid aanwezig is.
- **Alleen Keystone.** Extensies in een product gebruiken uitsluitend de [Keystone-API](concepts.md). Het oude systeem van invoegtoepassingen legt de interne werking van de host bloot, en een standaard die daarop is gebouwd, zou die bevriezen.
- **Onderdelen die u moet aanzetten.** Een product toont de hostvensters die het opsomt en niets anders. Een onderdeel dat een latere host toevoegt, staat uit in de bestaande producten, zodat het bijwerken van de host er nooit een menu aan toevoegt.
- **Geen gedeelde status.** Een product heeft een eigen instellingenmap, een eigen identiteit voor één enkele instantie, een eigen tijdelijke map en een eigen bundel-id op macOS. Het leest of schrijft nooit de instellingen van OpenDevelop, zodat beide naast elkaar kunnen draaien.

## Wat een product is {#what-a-product-is}

Een product is een map met een bestand `product.json` in de hoofdmap van de toepassing. De host leest het vóór al het andere, inclusief het welkomstscherm. Zonder dat bestand is de host OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` is een naam in omgekeerde DNS-notatie. De instellingenmap, de identiteit voor één instantie en de bundel-id worden ervan afgeleid, dus hij verandert nooit.
- `name`, `version`, `publisher` en `icon` worden gebruikt in de titelbalk, het macOS-menu, berichtvensters en het venster Info. Er is geen reservenaam: een product zonder naam wordt niet gebouwd.
- `extensions` somt precies de extensies op die worden geladen. Al het andere in de map wordt genegeerd.
- `workspace` is de grootste werkruimte die het product kan openen: `none`, `folder` of `solution`. De host accepteert `solution` nog niet.
- `updates` is optioneel. Zonder deze controleert het product nooit op updates, en het gebruikt nooit de feed van OpenDevelop.

## Onderdelen {#parts}

Een onderdeel is een benoemd stuk van de eigen vensters van de host. Een product noemt onderdelen, nooit menupaden of klassennamen, zodat de host zijn menu’s en vensters vrij kan verplaatsen. De eerste versie heeft deze:

| Onderdeel | Wat het toevoegt |
|---|---|
| (altijd) | Het venster, de statusbalk en de menu’s Bestand > Afsluiten, Weergave, Venster en Help > Info |
| `options` | Extra > Opties |
| `themes` | De keuze van het thema. Zonder dit volgt het product het systeem |
| `terminal` | Het venster Terminal |
| `output` | Het venster Uitvoer |
| `editor` | Tekstdocumenten en de menu’s Bewerken, Indeling en Zoeken |
| `folders` | Map openen, de Mapweergave en Werkruimtevertrouwen. Vereist `editor` |
| `decompiler` | De assemblybrowser en de decompiler van de ILSpy-invoegtoepassing, met de eigen menu-items van ILSpy. Vereist `editor` |

`properties`, `errors`, `projects` en `debugger` worden ook in de standaard genoemd, maar de host implementeert ze nog niet. Een naam die de host niet kent, stopt het opstarten met een bericht.

Een menu zonder items wordt niet getoond. Een menu waaraan een opgesomde extensie items toevoegt, wordt wel getoond, ook als het een menu van de host is dat het product anders niet zou hebben, zoals Analyse in OpenProbe.

## Wat de host laadt {#what-the-host-loads}

De host laadt alleen de invoegtoepassingen achter de opgesomde onderdelen en de opgesomde extensies. De drie invoegtoepassingen die bij de host zelf horen, worden per onderdeel gefilterd. Wat een extensie toevoegt, is haar eigen zaak.

Een extensie kan afhankelijk zijn van een invoegtoepassing die hoort bij een onderdeel dat het product weglaat. De Profiler is bijvoorbeeld afhankelijk van de invoegtoepassing voor unittests voor de opdracht **Profile Selected Tests**. De host laadt de extensie dan zonder die invoegtoepassing en laat de verwijzingen ernaar weg. Dit heet een kwijtgescholden afhankelijkheid. De opdrachten die het ontbrekende onderdeel nodig hebben, moeten worden verborgen.

## Om een onderdeel vragen {#asking-for-a-part}

Een extensie die een afwezig onderdeel gebruikt, krijgt een `ExtensibilityUnavailableException` die het onderdeel noemt. Het is nooit een stil niets. Gebruik de activeringsvoorwaarde om een opdracht te verbergen in een product dat een onderdeel mist:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Deze leest de contextwaarde `Shell.AbsentParts`, die de onderdelen opsomt die een product weglaat. In de IDE is elk onderdeel aanwezig, dus de opdracht wordt getoond zoals voorheen. `ShellPart` is de eigen API van OpenDevelop, zonder tegenhanger in het uitbreidbaarheidsmodel van Visual Studio, dus is hij experimenteel en draagt hij de diagnose `ODEXT003`.

## Waarom ze groot zijn {#why-they-are-big}

Een tot nu toe gebouwd product is uitgepakt 180 tot 200 MB en ingepakt ongeveer 50 MB. Ongeveer 24 MB daarvan is de .NET-runtime die het product meeneemt. OpenDevelop zelf is 922 MB.

| App | Onderdelen | Uitgepakt | Ingepakt |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` en de Profiler | 180 MB | 48 MB |

Dit zijn builds voor macOS met Apple silicon uit een Debug-build van de host. Het grootste deel van de besparing komt van wat nooit wordt geladen: .NET laadt een assembly pas wanneer een methode die deze gebruikt wordt gecompileerd, dus een host zonder projecten heeft geen Roslyn, MSBuild of NuGet nodig, zolang geen opstartpad ze aanraakt. Binnen een assembly wordt niets weggesnoeid. De host zoekt typen op naam vanuit manifesten en XAML, dus de IL-linker en Native AOT zijn niet van toepassing.

## Wat nog niet is gedaan {#what-is-not-done}

- Windows en Linux. Het inpakscript is ervoor geschreven en is daar niet uitgevoerd.
- Een SDK voor producten: een projecttype met controles tijdens het bouwen, F5, inpakken en een conformiteitscontrole. Nu wordt een product ingepakt met een script uit de OpenDevelop-opslagplaats.
- De onderdelen die alleen in de standaard worden genoemd.
- Geen enkele release bouwt een product, en het schema ligt nog niet vast. Dat gebeurt nadat er een tweede, ander product op is gebouwd.

## Zie ook {#see-also}

- [Hoe extensies werken](concepts.md)
- [Zelfstandige hulpprogramma’s](../tools/README.md): wat de drie producten doen.
- De ontwerpnotitie [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) in de OpenDevelop-opslagplaats, die de gezaghebbende tekst is.
