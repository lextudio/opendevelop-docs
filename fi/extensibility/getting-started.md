# Alkuun pääseminen

Tässä oppaassa luodaan yhden komennon laajennus, suoritetaan se ja kerrotaan, mistä jatkaa.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Kirjoita yksinkertainen apuohjelma](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Ennen kuin aloitat {#before-you-start}

Tarvitset:

- OpenDevelop 6.0.0:n tai uudemman, joka sisältää rajapinnan ja sen koontityökalut;
- .NET 11 SDK:n.

OpenDevelopin lähdekoodia et tarvitse.

## Luo projekti {#create-the-project}

Valitse OpenDevelopissa **Tiedosto > Uusi > Ratkaisu** ja valitse **OpenDevelop Extension** -malli. Se luo kolme tiedostoa:

| Tiedosto | Tarkoitus |
|---|---|
| Projektitiedosto | Asettaa ominaisuuden `OpenDevelopUseExtensibility` ja etsii asennetun OpenDevelopin, jota vastaan koostaa |
| `ExtensionEntryPoint.cs` | Nimeää laajennuksen, sen version ja julkaisijan |
| `HelloCommand.cs` | Komento **Työkalut**-valikossa |

Voit aloittaa myös [HelloCommand](../../extensibility/samples/HelloCommand)-esimerkin kopiosta. Esimerkkien yhteiset projektiasetukset ovat tiedostossa [Directory.Build.props](../../extensibility/samples/Directory.Build.props), joten kopioi myös se.

## Tutustu komentoon {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` kertoo koonnille, että tämä luokka lisää IDE:hen jotakin.
- `CommandConfiguration` kertoo komennon nimen ja sen, missä komento näkyy.
- `ExecuteCommandAsync` suoritetaan, kun käyttäjä valitsee komennon.
- `Extensibility` on tie rajapinnan joka osaan. `Shell()` on yksi sen alueista.

Manifestia ei tarvitse kirjoittaa. Koonti luo `.addin`-tiedoston `[Contribution]`-luokistasi.

## Suorita se ja tee virheenkorjaus {#run-and-debug-it}

Paina OpenDevelopissa **F5**. Toinen OpenDevelop käynnistyy, laajennuksesi ladattuna ja omilla asetuksillaan, joten tavalliset asetuksesi eivät muutu. Valitse **Työkalut > Say Hello**; mallin komennolla on samankaltainen nimi.

Ilman IDE:tä koosta projekti ja käynnistä OpenDevelop tulostekansion kanssa:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Windowsissa ja Linuxissa käytä oman OpenDevelopisi polkua.

## Jos jokin ei toimi {#if-something-does-not-work}

| Oire | Syy |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop ei ole oletussijainnissa. Aseta `OPENDEVELOP_APP_PATH` osoittamaan sen suoritustiedostoon. |
| Koonti löytää OpenDevelopin mutta ei `OpenDevelop.Extensibility`-rajapintaa | Kyseinen OpenDevelop on liian vanha. Asenna 6.0.0 tai uudempi. |
| Komento puuttuu valikosta | Luokalla ei ole `[Contribution]`-määritettä, tai sen määrityksessä ei ole sijoitusta. |

## Seuraavaksi {#next}

Lue [Miten laajennukset toimivat](concepts.md) ja sitten opas siitä osasta, jota tarvitset.
