# Miten laajennukset toimivat

Viisi ajatusta selittää suurimman osan rajapinnasta.

## 1. Lisäykset esitellään, ei rekisteröidä {#1-contributions-are-declared-not-registered}

Laajennus koostuu luokista ja staattisista ominaisuuksista, jotka on merkitty määritteellä `[Contribution]`: komennoista, työkaluikkunoista, asetuksista ja niin edelleen. Tasan yksi luokka periytyy luokasta `Extension` ja kuvaa laajennuksen kokonaisuutena:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Ensimmäinen argumentti on laajennuksen tunniste. Pidä se samana joka versiossa, koska OpenDevelop tunnistaa päivitykset sen avulla.

Koonti lukee määritykset ja kirjoittaa ne `.addin`-manifestiin. Siksi OpenDevelop voi näyttää valikkokohtasi lataamatta koodiasi. Tästä seuraa yksi asia: määritys arvioidaan koonnin aikana, joten se ei saa riippua mistään, mikä tiedetään vasta ajon aikana.

## 2. Laajennus toimii omassa prosessissaan {#2-an-extension-runs-in-its-own-process}

Oletuksena OpenDevelop käynnistää laajennuksesi erillisessä prosessissa, kun jotakin sen lisäystä käytetään ensimmäisen kerran. Jos laajennus kaatuu, IDE jatkaa toimintaansa.

Aseta `ExtensionConfiguration`-oliossa `RequiresInProcessHosting = true` vain, jos tarvitset jotakin, mikä toimii ainoastaan IDE:n prosessissa, kuten projektityypin tai suunnittelunäkymän. Silloin luovut tästä suojasta.

Rajapinta on sama kummassakin tapauksessa.

## 3. Kaikki on asynkronista {#3-everything-is-asynchronous}

Jokainen kutsu IDE:hen palauttaa `Task`-olion ja ottaa viimeisenä parametrinaan `CancellationToken`-olion. Koodisi suoritetaan taustasäikeessä eikä koskaan IDE:n käyttöliittymäsäikeessä.

- Välitä eteenpäin sinulle annettu token.
- Älä estä säiettä kutsuilla `.Result` tai `.Wait()`.

## 4. Saat tilannevedoksia ja muutat asioita erissä {#4-you-get-snapshots-and-you-change-things-in-batches}

Rajapinta ei koskaan anna sinulle IDE:n elävää oliota. Luet *tilannevedoksen* eli muuttumattoman kopion asiakirjasta tai projektista tietyllä hetkellä. Kun haluat muuttaa jotakin, lähetät *erän*, joka viittaa tilannevedokseen:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Jos käyttäjä kirjoitti jotakin sen jälkeen, kun otit tilannevedoksen, koko erä epäonnistuu eikä muuta mitään. Tarkista `response.Succeeded`, ota uusi tilannevedos ja yritä uudelleen, jos se on järkevää.

## 5. Rajoitteet ovat dataa {#5-constraints-are-data}

`EnabledWhen` ja `VisibleWhen` ratkaisevat, milloin komento on käytettävissä. Ne ovat kuvauksia, jotka IDE arvioi itse, eivät sinun koodiasi, joten laajennustasi ei tarvitse ladata:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Yhdistä rajoitteita operaattoreilla `&`, `|` ja `!`. `ClientContextKey` luettelee arvot, joita voit testata.

## Rajapinnan alueet {#the-areas-of-the-api}

Lisäyksen sisällä `Extensibility` johtaa näille alueille:

| Alue | Käytä sitä |
|---|---|
| `Shell()` | Kehotteet, valintaikkunat, tiedostonvalitsimet, edistyminen, leikepöytä, työkaluikkunat |
| `Documents()` | Tiedostojen avaaminen, tallentaminen ja sulkeminen sekä asiakirjatapahtumat |
| `Editor()` | Avointen editorien teksti, valinta ja asetukset sekä muokkaukset |
| `Workspaces()` | [Ratkaisu ja sen projektit](projects.md) |
| `Views()` | Tuloste-paneelin kanavat |
| `Languages()` | Diagnostiikka ja kielipalvelimet |
| `Settings()` | Asetusten lukeminen ja kirjoittaminen |
| `Configuration()` | Tiedot, jotka laajennuksesi tallentaa itselleen |

## Omat palvelusi {#your-own-services}

Rekisteröi palvelut korvaamalla `Extension`-luokan `InitializeServices`-metodi. Lisäykset saavat ne konstruktoriensa kautta:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Versiot {#versions}

Rajapinnalla on oma versionsa, *sopimusversio*, joka on riippumaton OpenDevelopin versiosta. Uusi aliversio vain lisää rajapintaan. Uusi pääversio voi poistaa tai muuttaa sen osia. Laajennus toimii jokaisessa OpenDevelopissa, jonka pääversio on sama ja aliversio vähintään se, jolla laajennus koostettiin. Muuten OpenDevelop poistaa sen käytöstä ja kertoo käyttäjälle syyn. Koosta siis vanhinta OpenDevelopia vastaan, jota haluat tukea.

Tämä lupaus ei kata seuraavia:

- alla kuvattu [kokeellinen rajapinta](#experimental-api)
- IDE:n omat luokat, kuten `HostContribution`-lisäyksen nimeämä luokka. Ne on tarkoitettu laajennuksille, joilla on `RequiresInProcessHosting`, ja ne voivat muuttua jokaisessa OpenDevelopin versiossa.
- tekstinä kirjoittamasi nimet: `CommandPlacement.AtPath`-polut ja kuvaresurssit, kuten `Icons.16x16.FindIcon`. Käytä `CommandPlacement.KnownPlacements`- ja `ImageMoniker.KnownValues`-arvoja, kun voit.

### Kokeellinen rajapinta {#experimental-api}

Joillakin tyypeillä ja jäsenillä ei ole yhteensopivuuslupausta. Kääntäjä ilmoittaa virheen, kun käytät niitä, ja [API-viite](../../extensibility/reference/README.md) luettelee ne merkinnällä **Experimental**:

| Virhe | Mitä se merkitsee |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, joka lisää visuaalisia suunnittelijoita. Vain OpenDevelopin omat suunnittelijat käyttävät sitä, koska sen muoto muuttuu yhä. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` ja muutama muu jäsen, jotka IDE itse toteuttaa ja kutsuu. Laajennukset eivät tarvitse niitä. |
| `ODEXT003` | OpenDevelopin oma rajapinta, jolle VisualStudio.Extensibilityssä ei ole vastinetta. Sen muoto ei ole vielä vakiintunut. |

Ne voivat muuttua tai kadota jokaisessa versiossa, myös aliversioissa. Jos haluat julkaista suunnittelijan, [avaa issue](https://github.com/lextudio/OpenDevelop/issues) ja kerro, mitä tarvitset.
