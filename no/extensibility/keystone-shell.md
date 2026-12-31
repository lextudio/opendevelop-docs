# Keystone Shell: produkter bygget på OpenDevelop-verten {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell er et eksperiment som skjærer OpenDevelop ned til frittstående produkter. Et produkt er OpenDevelop-vinduet og tilleggslasteren, med eget navn og ikon, bare de delene av IDE-en det trenger, og én eller flere utvidelser. Visual Studio hadde den samme ideen i sitt isolerte skall. «Keystone Shell» er et kodenavn, i likhet med Keystone selv.

Denne siden forklarer hvordan det virker og hvorfor. Den sier ikke hvordan man bygger et produkt, for det finnes ingen SDK for det ennå.

::: warning Status
Standarden er et utkast, og den er eksperimentell gjennom hele 6.x. Det finnes tre produkter ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) og [OpenProbe](../tools/openprobe.md)), og jeg har bare bygget og prøvd dem lokalt på macOS med Apple silicon. Ingenting kan lastes ned, og Windows og Linux er ikke prøvd.
:::

## Ideen {#the-idea}

Noe av det OpenDevelop gjør, er nyttig uten en IDE rundt: administrere containere, lese et kompilert bibliotek, profilere et program. I stedet for å skrive en ny app for hver av disse er utvidelsen som gjør jobben, den samme som IDE-en laster inn. Produktet tilfører bare et navn, et ikon og en liste.

Fire regler følger av dette:

- **Én utvidelse, to hjem.** Et produkt har ingen funksjonskode. Funksjonene ligger i utvidelser som også lastes inn i IDE-en uendret, og en utvidelse spør aldri hvilket produkt den kjører i. Den spør om en bestemt mulighet er der.
- **Bare Keystone.** Utvidelser i et produkt bruker bare [Keystone-API-et](concepts.md). Det gamle tilleggssystemet eksponerer det indre i verten, og en standard bygget på det ville fryse det fast.
- **Deler må velges inn.** Et produkt viser vertsvinduene det lister opp, og ingenting annet. En del som en senere vert legger til, er slått av i produktene som finnes, så en oppdatering av verten legger aldri til en meny i dem.
- **Ingen delt tilstand.** Et produkt har sin egen innstillingsmappe, sin egen identitet for én enkelt instans, sin egen midlertidige mappe og sin egen macOS-pakkeidentifikator. Det leser og skriver aldri innstillingene til OpenDevelop, så de to kan kjøre side om side.

## Hva et produkt er {#what-a-product-is}

Et produkt er en mappe med en `product.json`-fil i rotmappen til programmet. Verten leser den før alt annet, også velkomstskjermen. Uten den er verten OpenDevelop.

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

- `id` er et omvendt DNS-navn. Innstillingsmappen, instansidentiteten og pakkeidentifikatoren utledes av det, så det endres aldri.
- `name`, `version`, `publisher` og `icon` brukes i tittellinjen, macOS-menyen, meldingsboksene og Om-boksen. Det finnes ikke noe reservenavn: Et produkt uten et navn kan ikke bygges.
- `extensions` lister opp nøyaktig de utvidelsene som lastes inn. Alt annet i mappen ignoreres.
- `workspace` er det største arbeidsområdet produktet kan åpne: `none`, `folder` eller `solution`. Verten godtar ikke `solution` ennå.
- `updates` er valgfritt. Uten det ser produktet aldri etter oppdateringer, og det bruker aldri strømmen til OpenDevelop.

## Deler {#parts}

En del er et navngitt stykke av vertens egne vinduer. Et produkt navngir deler, aldri menybaner eller klassenavn, så verten kan flytte menyene og panelene sine fritt. Den første versjonen har disse:

| Del | Hva den tilfører |
|---|---|
| (alltid) | Vinduet, statuslinjen og menyene Fil > Avslutt, Vis, Vindu og Hjelp > Om |
| `options` | Verktøy > Alternativer |
| `themes` | Valg av tema. Uten det følger produktet systemet |
| `terminal` | Panelet Terminal |
| `output` | Panelet Utdata |
| `editor` | Tekstdokumenter og menyene Rediger, Format og Søk |
| `folders` | Åpne mappe, Mappevisning og Arbeidsområdetillit. Krever `editor` |
| `decompiler` | Assemblyutforskeren og dekompilatoren fra ILSpy-tillegget, med ILSpys egne menyelementer. Krever `editor` |

`properties`, `errors`, `projects` og `debugger` er også navngitt i standarden, men verten implementerer dem ikke ennå. Et navn som verten ikke kjenner, stopper oppstarten med en melding.

En meny uten elementer vises ikke. En meny som en oppført utvidelse legger elementer til i, vises, også når det er en av vertens menyer som produktet ellers ikke ville ha hatt, for eksempel Analyse i OpenProbe.

## Hva verten laster inn {#what-the-host-loads}

Verten laster bare inn tilleggene bak de oppførte delene og de oppførte utvidelsene. De tre tilleggene som hører til selve verten, filtreres etter del. Hva en utvidelse tilfører, er dens egen sak.

En utvidelse kan være avhengig av et tillegg som hører til en del som produktet utelater. Profiler er for eksempel avhengig av tillegget for enhetstesting for kommandoen **Profiler merkede tester**. Verten laster da inn utvidelsen uten det tillegget og utelater referansene til det. Dette kalles en frafalt avhengighet. Kommandoene som trenger den manglende delen, må skjules.

## Spørre etter en del {#asking-for-a-part}

En utvidelse som bruker en del som mangler, får et `ExtensibilityUnavailableException` som navngir delen. Det er aldri et stille ingenting. Hvis du vil skjule en kommando i et produkt som mangler en del, bruker du aktiveringsbetingelsen:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Den leser kontekstverdien `Shell.AbsentParts`, som lister opp delene et produkt utelater. I IDE-en finnes alle delene, så kommandoen vises som før. `ShellPart` er OpenDevelops eget API, uten noen motpart i utvidelsesmodellen til Visual Studio, så det er eksperimentelt og har diagnostikken `ODEXT003`.

## Hvorfor de er store {#why-they-are-big}

Et produkt bygget så langt er 180 til 200 MB utpakket og rundt 50 MB pakket. Omtrent 24 MB av dette er .NET-kjøretiden som produktet har med seg. OpenDevelop selv er 922 MB.

| App | Deler | Utpakket | Pakket |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` og Profiler | 180 MB | 48 MB |

Dette er bygg for macOS med Apple silicon fra et Debug-bygg av verten. Det meste av besparelsen kommer av det som aldri lastes inn: .NET laster inn en assembly først når en metode som bruker den, kompileres, så en vert uten prosjekter trenger verken Roslyn, MSBuild eller NuGet, så lenge ingen oppstartsvei rører dem. Ingenting inne i en assembly trimmes bort. Verten finner typer ved navn fra manifester og XAML, så IL-linkeren og Native AOT kan ikke brukes.

## Det som ikke er gjort {#what-is-not-done}

- Windows og Linux. Pakkeskriptet er skrevet for dem og har ikke vært kjørt der.
- En SDK for produkter: en prosjekttype med byggekontroller, F5, pakking og en samsvarskontroll. I dag pakkes et produkt med et skript fra OpenDevelop-repositoriet.
- Delene som bare er navngitt i standarden.
- Ingen utgivelse bygger et produkt, og skjemaet er ikke låst. Det blir det etter at et annet, ulikt produkt er bygget på det.

## Se også {#see-also}

- [Slik virker utvidelser](concepts.md)
- [Frittstående verktøy](../tools/README.md): hva de tre produktene gjør.
- Designnotatet [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) i OpenDevelop-repositoriet, som er den gjeldende teksten.
