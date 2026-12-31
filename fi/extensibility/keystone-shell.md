# Keystone Shell: OpenDevelopin isäntään rakennetut tuotteet {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell on kokeilu, joka karsii OpenDevelopin itsenäisiksi tuotteiksi. Tuote on OpenDevelopin ikkuna ja apuohjelmien lataaja omalla nimellään ja kuvakkeellaan, vain ne IDE:n osat, joita se tarvitsee, sekä yksi tai useampi laajennus. Visual Studiossa oli sama ajatus eristetyssä kuoressa. "Keystone Shell" on koodinimi, kuten Keystone itsekin.

Tämä sivu selittää, miten se toimii ja miksi. Se ei kerro, miten tuote koostetaan, koska sille ei ole vielä SDK:ta.

::: warning Tila
Standardi on luonnos, ja se on kokeellinen koko 6.x-sarjan ajan. Tuotteita on kolme ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) ja [OpenProbe](../tools/openprobe.md)), ja koostin ja kokeilin niitä vain paikallisesti macOS:ssä Apple-sirulla. Mitään ei ole ladattavissa, eikä Windowsia ja Linuxia kokeiltu.
:::

## Ajatus {#the-idea}

Osasta OpenDevelopin toimintoja on hyötyä ilman IDE:täkin: säiliöiden hallinta, käännetyn kirjaston lukeminen, ohjelman profilointi. Sen sijaan, että kuhunkin kirjoitettaisiin toinen sovellus, työn tekevä laajennus on sama, jonka IDE lataa. Tuote lisää vain nimen, kuvakkeen ja luettelon.

Tästä seuraa neljä sääntöä:

- **Yksi laajennus, kaksi kotia.** Tuotteessa ei ole toimintokoodia. Sen toiminnot ovat laajennuksissa, jotka latautuvat sellaisinaan myös IDE:hen, eikä laajennus koskaan kysy, missä tuotteessa se toimii. Se kysyy, onko jokin kyvykkyys käytettävissä.
- **Vain Keystone.** Tuotteen laajennukset käyttävät vain [Keystone-rajapintaa](concepts.md). Vanha apuohjelmajärjestelmä paljastaa isännän sisäosat, ja sen varaan rakennettu standardi jäädyttäisi ne.
- **Osat valitaan erikseen.** Tuote näyttää ne isännän ikkunat, jotka se luettelee, eikä mitään muuta. Myöhemmän isännän lisäämä osa on pois käytöstä olemassa olevissa tuotteissa, joten isännän päivittäminen ei koskaan lisää niihin valikkoa.
- **Ei jaettua tilaa.** Tuotteella on oma asetuskansionsa, oma yhden esiintymän tunnisteensa, oma väliaikaiskansionsa ja oma macOS-pakettitunnisteensa. Se ei koskaan lue eikä kirjoita OpenDevelopin asetuksia, joten molemmat voivat toimia rinnakkain.

## Mikä tuote on {#what-a-product-is}

Tuote on kansio, jonka sovelluksen juuressa on `product.json`-tiedosto. Isäntä lukee sen ennen kaikkea muuta, aloituskuva mukaan lukien. Ilman sitä isäntä on OpenDevelop.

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

- `id` on käänteinen DNS-nimi. Asetuskansio, yhden esiintymän tunniste ja pakettitunniste johdetaan siitä, joten se ei koskaan muutu.
- `name`, `version`, `publisher` ja `icon` näkyvät otsikkorivillä, macOS-valikossa, viesti-ikkunoissa ja Tietoja-ikkunassa. Varanimeä ei ole: tuotetta, jolta se puuttuu, ei voi koostaa.
- `extensions` luettelee täsmälleen ne laajennukset, jotka ladataan. Kaikki muu kansiossa jätetään huomiotta.
- `workspace` on suurin työtila, jonka tuote voi avata: `none`, `folder` tai `solution`. Isäntä ei vielä hyväksy arvoa `solution`.
- `updates` on valinnainen. Ilman sitä tuote ei koskaan tarkista päivityksiä, eikä se koskaan käytä OpenDevelopin syötettä.

## Osat {#parts}

Osa on nimetty pala isännän omista ikkunoista. Tuote nimeää osia, ei koskaan valikkopolkuja tai luokkien nimiä, joten isäntä voi siirtää valikkojaan ja paneelejaan vapaasti. Ensimmäisessä versiossa on nämä:

| Osa | Mitä se lisää |
|---|---|
| (aina) | Ikkunan, tilarivin sekä valikot Tiedosto > Lopeta, Näytä, Ikkuna ja Ohje > Tietoja ohjelmasta |
| `options` | Työkalut > Asetukset |
| `themes` | Teeman valinnan. Ilman sitä tuote seuraa järjestelmää |
| `terminal` | Terminaali-paneelin |
| `output` | Tuloste-paneelin |
| `editor` | Tekstiasiakirjat sekä Muokkaa-, Muotoile- ja Haku-valikot |
| `folders` | Avaa kansio -komennon, Kansionäkymän ja Työtilan luottamuksen. Vaatii osan `editor` |
| `decompiler` | ILSpy-apuohjelman kokoonpanoselaimen ja takaisinkääntäjän ILSpyn omine valikkokohtineen. Vaatii osan `editor` |

Myös `properties`, `errors`, `projects` ja `debugger` on nimetty standardissa, mutta isäntä ei vielä toteuta niitä. Nimi, jota isäntä ei tunne, keskeyttää käynnistyksen ilmoituksella.

Valikkoa, jossa ei ole kohtia, ei näytetä. Valikko, johon jokin luettelossa oleva laajennus lisää kohtia, näytetään, vaikka se olisi isännän valikko, jota tuotteessa ei muuten olisi, kuten Analyysi OpenProbessa.

## Mitä isäntä lataa {#what-the-host-loads}

Isäntä lataa vain luettelossa olevien osien ja laajennusten takana olevat apuohjelmat. Kolme isäntään itseensä kuuluvaa apuohjelmaa suodatetaan osien mukaan. Se, mitä laajennus lisää, on sen oma asia.

Laajennus voi riippua apuohjelmasta, joka kuuluu tuotteesta pois jätettyyn osaan. Esimerkiksi profiloija riippuu yksikkötestausapuohjelmasta **Profile Selected Tests** -komentonsa vuoksi. Isäntä lataa silloin laajennuksen ilman kyseistä apuohjelmaa ja jättää viittaukset siihen pois. Tätä sanotaan ohitetuksi riippuvuudeksi. Puuttuvaa osaa tarvitsevat komennot on piilotettava.

## Osan pyytäminen {#asking-for-a-part}

Laajennus, joka käyttää puuttuvaa osaa, saa `ExtensibilityUnavailableException`-poikkeuksen, joka nimeää osan. Mitään ei koskaan jätetä tekemättä äänettömästi. Piilota komento tuotteessa, josta osa puuttuu, käyttämällä aktivointirajoitetta:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Se lukee kontekstiarvon `Shell.AbsentParts`, joka luettelee osat, jotka tuote jättää pois. IDE:ssä kaikki osat ovat mukana, joten komento näkyy kuten ennenkin. `ShellPart` on OpenDevelopin oma rajapinta, jolla ei ole vastinetta Visual Studion laajennettavuusmallissa, joten se on kokeellinen ja siihen liittyy diagnostiikka `ODEXT003`.

## Miksi ne ovat isoja {#why-they-are-big}

Tähän mennessä koostettu tuote on purettuna 180–200 Mt ja pakattuna noin 50 Mt. Siitä noin 24 Mt on .NET-suoritusympäristöä, jonka tuote tuo mukanaan. OpenDevelop itse on 922 Mt.

| Sovellus | Osat | Purettuna | Pakattuna |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 Mt | 49 Mt |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 Mt | 51 Mt |
| OpenProbe | `options`, `themes` ja profiloija | 180 Mt | 48 Mt |

Nämä ovat Apple-sirun macOS-käännöksiä isännän Debug-koonnista. Suurin osa säästöstä tulee siitä, mitä ei koskaan ladata: .NET lataa kokoonpanon vasta, kun sitä käyttävä metodi käännetään, joten isäntä ilman projekteja ei tarvitse Roslynia, MSBuildia eikä NuGetia, kunhan mikään käynnistyspolku ei koske niihin. Kokoonpanojen sisältä ei karsita mitään. Isäntä etsii tyyppejä nimellä manifesteista ja XAML:sta, joten IL-linkittäjää ja Native AOT:tä ei voi käyttää.

## Mitä on tekemättä {#what-is-not-done}

- Windows ja Linux. Pakkausskripti on kirjoitettu niille, mutta sitä ei ole suoritettu niissä.
- Tuotteiden SDK: projektityyppi koontitarkistuksineen, F5, pakkaaminen ja vaatimustenmukaisuuden tarkistus. Nykyään tuote pakataan OpenDevelop-säilön skriptillä.
- Osat, jotka on vain nimetty standardissa.
- Mikään julkaisu ei koosta tuotetta, eikä rakennekuvausta ole jäädytetty. Se jäädytetään, kun sen päälle on rakennettu toinen, erilainen tuote.

## Katso myös {#see-also}

- [Miten laajennukset toimivat](concepts.md)
- [Itsenäiset työkalut](../tools/README.md): mitä kolme tuotetta tekevät.
- Suunnitteluasiakirja [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) OpenDevelop-säilössä, joka on määräävä teksti.
