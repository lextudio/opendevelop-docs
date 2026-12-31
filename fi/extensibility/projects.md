# Ratkaisu ja sen projektit

`Extensibility.Workspaces()` lukee avoinna olevan ratkaisun, muuttaa sitä, koostaa sen ja käynnistää sen projektit. Kaikki polut ovat täydellisiä polkuja.

## Lue {#read}

`GetSolutionAsync` palauttaa kopion ratkaisusta. Kopio ei muutu, kun ratkaisu muuttuu.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Projektilla on tiedostot, kansiot, viittaukset, paketit, käynnistysprofiilit ja tulosteryhmät. Sen kokoonpano ja ympäristö ovat aktiiviset. Lue mikä tahansa aktiiviselle kokoonpanolle arvioitu MSBuild-ominaisuus metodilla `GetProjectPropertiesAsync`.

Tiedostolla on kohteen metatiedot, kuten `CopyToOutputDirectory`, ja se kertoo, mistä jaetusta projektista se on peräisin. Ratkaisun `SolutionConfigurations` kertoo, minkä kunkin projektin kokoonpanon ne koostavat.

`ExternalFiles` luettelee projektin kansion ulkopuoliset tiedostot, kuten linkitetyt tiedostot. Kokoonpanoviittauksella on `ResolvedPath`, kun tiedosto löytyy sen vihjepolun perusteella tai projektin vierestä; kehyksen kokoonpanolla, jonka vain koonti löytää, ei ole. Ratkaisulla ja sen kansioilla on `Guid`, ja ratkaisun `Properties` sisältää sen `SolutionProperties`- ja `ExtensibilityGlobals`-osioiden merkinnät. Kokoonpanoviittaus kertoo `Type`-arvonsa (kokoonpano, COM-tyyppikirjasto tai natiivi manifesti), ja tulosteryhmä antaa kunkin tiedoston `Details`-tiedot: onko se avaintuloste, ja sen polun tulostekansion alla.

`PropertyPages` kuvaa ominaisuudet, jotka asetussivu näyttäisi: jokaisella sivulla on luokkia ja ominaisuuksia, ja jokaisella ominaisuudella on tyyppi, luetteloinnin sallimat arvot, tieto siitä, koskeeko se jokaista kokoonpanoa, ja siitä, säilytetäänkö se projektitiedostossa vai `.user`-tiedostossa. Itse arvot saadaan metodilla `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Sivut ovat OpenDevelopin omia (Sovellus, Koonti, Koontitapahtumat, Allekirjoittaminen, Virheenkorjaus, Viittauspolut) sekä niitä, jotka projektin SDK esittelee, kuten Razor SDK:n sivut.

`GetProjectConfigurationAsync` arvioi projektin toisessa kokoonpanossa, ympäristössä tai kohdekehyksessä. Aktiivista varten anna `null`:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` kertoo myös, miten kukin ominaisuus on kirjoitettu ja mikä tiedosto asettaa sen: projektitiedosto, sen `.user`-tiedosto vai tuotu tiedosto.

`QueryProjectsAsync` suorittaa LINQ-kyselyn projekteille. `TrackProjectsAsync` suorittaa sen uudelleen, kun projektit, tiedostot, viittaukset tai ominaisuudet muuttuvat, ja ilmoittaa, kun tulos on erilainen.

## Muuta {#change}

`UpdateAsync` ottaa erän muutoksia. Kaikki tarkistetaan ennen kuin ensimmäinen tehdään.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Erä voi myös:

- nimetä uudelleen ja poistaa tiedostoja, kansioita ja projekteja;
- lisätä projektin ulkopuolisia tiedostoja linkkeinä ja asettaa kohteen metatietoja;
- lisätä ja poistaa viittauksia projekteihin, jaettuihin projekteihin, kokoonpanoihin, COM-tyyppikirjastoihin ja natiiveihin manifesteihin sekä määrätä, kopioidaanko ne tulosteeseen;
- lisätä projekteja, ratkaisukansioita ja ratkaisun kokoonpanoja;
- lisätä ja poistaa projektin kokoonpanoja ja ympäristöjä;
- valita käynnistysprojektit;
- lisätä, nimetä uudelleen, kopioida, muuttaa ja poistaa käynnistysprofiileja.

`SetProperty` koskee jokaista kokoonpanoa. `SetConfigurationProperty` muuttaa yhtä kokoonpanoa tai ympäristöä ja jättää muut ennalleen. Arvo on pelkkää tekstiä, ellet anna `isExpression: true`, jolloin MSBuild laajentaa lausekkeet `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Jokainen muutos tarkistetaan sellaista ratkaisua vastaan, jollainen se oli ennen erää. Käytä toista erää, kun haluat muuttaa sitä, minkä ensimmäinen lisää.

Paketit palautetaan erän jälkeen, kun paketti- tai projektiviittaus on muuttunut.

## Koosta ja suorita {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Anna `null`, kun tarkoitat koko ratkaisua tai sen käynnistysprojekteja. `DebugAsync` käynnistää virheenkorjaimen kanssa. `RebuildAsync` ja `CleanAsync` toimivat kuten `BuildAsync`.

Nämä metodit aiheuttavat poikkeuksen `InvalidOperationException`, kun koonti tai virheenkorjausistunto on käynnissä, ja `UnauthorizedAccessException`, kun käyttäjä ei luota kansioon.
