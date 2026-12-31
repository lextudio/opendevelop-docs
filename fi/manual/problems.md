# Virheet ja tehtävät

Kaksi paneelia luettelee koodisi ongelmat ja keskeneräiset työt: **Virheluettelo** sille, mitä kääntäjä löysi, ja **Tehtäväluettelo** kommenteille, kuten `TODO`. Itse koonnista katso [Koostaminen](building.md).

Näitä vaiheita kokeiltiin macOS:ssä OpenDevelop 5.9.8:lla sivun [Ensimmäinen OpenAvalon-ohjelmasi](../ui-framework/first-program.md) TipCalculator-esimerkillä. Missä tekstissä sanotaan 6.0, kokeilin sen uudelleen version 6.0.0 testiversiossa.

## Virheluettelo {#error-list}

![Virheluettelo-paneeli ja sen kolme painiketta](../../manual/images/error-list-pad.png)

Paneelin yläosassa on kolme painiketta. Kukin näyttää, montako merkintää niitä on: **Virheet**, **Varoitukset** ja **Viestit**. Niiden alla olevassa taulukossa ovat sarakkeet `!` (merkinnän laji), **Rivi**, **Kuvaus**, **Tiedosto** ja **Polku**.

Kaksi avattavaa luetteloa rajaa luetteloa:

| Luettelo | Vaihtoehdot |
|---|---|
| **Laajuus** | Koko ratkaisu, Avoimet asiakirjat, Nykyinen projekti, Nykyinen asiakirja |
| **Lähde** | Koonti + reaaliaikainen analyysi, Vain koonti, Vain reaaliaikainen analyysi |

Koontimerkinnät tulevat viimeisimmästä koonnista. Reaaliaikaisen analyysin merkinnät tulevat kielipalvelulta, kun kirjoitat. Virhe, josta molemmat ilmoittavat, luetellaan kerran. Versiossa 6.0 tarkistin suodattimen IDE:n automaation kautta yhdellä koontivirheellä, en valitsemalla avattavista luetteloista.

Kirjoitin virheellisen rivin tiedostoon `Tip.cs`:

```csharp
int broken = "text";
```

Editori alleviivaa sen punaisella, kun kirjoitat. Koonnin jälkeen paneeli näytti versiossa 6.0 "1 Errors, 0 Warnings, 0 Messages" ja yhden rivin: "Cannot implicitly convert type 'string' to 'int' (CS0029)" rivi- ja sarakenumeroineen. Versiossa 5.9.8 sama virhe lueteltiin kahdesti, koska `dotnet build` tulostaa jokaisen diagnostiikan uudelleen loppuyhteenvedossaan ja IDE luki molemmat rivit; 6.0 luettelee sen kerran. Ensimmäinen yritys käytti Windowsiin kohdistuvaa projektia macOS:ssä; siellä koonti pysähtyi alkuvaiheessa NETSDK1100-varoitukseen, ja lisäsin projektiin `<EnableWindowsTargeting>true</EnableWindowsTargeting>` päästäkseni kääntäjään asti.

Avaa paneeli valitsemalla **Näytä > Virheluettelo**. Merkinnän kaksoisnapsautus siirtyy koodiin, kuten sivulla [Koostaminen](building.md#errors-and-output). Versiossa 6.0 yllä olevan virheen kaksoisnapsautus avasi `Tip.cs`:n kohdistin rivillä 7, sarakkeessa 18; ensimmäinen napsautus vain valitsi rivin. Se toimi myös Tehtäväluettelossa, kuten alla näkyy.

## Tehtäväluettelo {#task-list}

![Tehtäväluettelo-paneeli, jossa TODO ja HACK](../../manual/images/task-list.png)

**Tehtäväluettelo**-paneeli kerää kommentit, jotka alkavat tunnisteella. Kirjoitin nämä kaksi riviä tiedostoon `Tip.cs`:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Paneeli luetteli molemmat rivinumeroineen (7 ja 8), teksteineen ja tiedostoineen. Sarakkeet ovat `!`, **Rivi**, **Kuvaus**, **Tiedosto** ja **Polku**. `TODO`-rivin kaksoisnapsautus siirsi kohdistimen editorissa riville 7, sarakkeeseen 5.

### Tunnisteet {#tags}

Paneelin yläosassa on painike jokaiselle tunnisteelle: `TODO`, `HACK`, `FIXME`, `UNDONE` ja `NOTE`. Painettuna painike näyttää kyseisen tunnisteen kommentit. Kun `TODO` oli pois päältä, luetteloon jäi vain `HACK`-merkintä. Itse tunnisteille on **Työkalut > Asetukset** -ikkunassa **Tehtäväluettelo**-sivu; katso [Asetukset](options.md). Sivu luettelee viisi tunnistetta **Merkkilista**-luettelossaan, ja siinä on ruutu **Nimi** sekä painikkeet **Lisää**, **Vaihda** ja **Poista**. Lisää oma tunniste kirjoittamalla se ruutuun ja painamalla **Lisää**. Versiossa 6.0 lisäsin `MYTAG`-tunnisteen, ja `// MYTAG: three` -kommentti ilmestyi paneeliin. Lisäsin sen IDE:n automaation kautta enkä käynnistänyt IDE:tä uudelleen nähdäkseni, että se säilyy.

### Mitkä kommentit löydetään {#which-comments-are-found}

Versiossa 6.0 kokeilin näitä kommentteja C#-tiedostossa, `.vb`-päätteisessä tiedostossa, `.txt`-päätteisessä tiedostossa ja XAML-tiedostossa. Paneeli oli asetettu nykyiseen tiedostoon:

| Kommentti | Luetellaan |
|---|---|
| `// TODO: text` ja `//TODO no space` | Kyllä |
| `int a; // TODO: text` koodin jälkeen | Kyllä |
| `//   TODO: text`, jossa useita välilyöntejä | Kyllä |
| `// TODO` ilman tekstiä | Kyllä, tekstillä `TODO` |
| `var u = "http://x"; // TODO: y` | Kyllä |
| `// todo: text` pienillä kirjaimilla | Ei |
| `/* TODO: text */` | Ei |
| `/// <summary>TODO: text</summary>` | Ei |
| `// not a TODO: text`, tunniste keskellä | Ei |
| `"TODO: text"` merkkijonossa | Ei |
| `<!-- TODO: text -->` XAML:ssa | Ei |
| `' TODO: text` ja `REM TODO: text` Visual Basicissa | Kyllä |
| `' HACK: text` Visual Basicissa | Kyllä |
| `// TODO: text` `.txt`-tiedostossa | Kyllä |

Tunnisteen on siis aloitettava kommentti isoilla kirjaimilla. Versiossa 5.9.8 Visual Basic -kommentteja ei löydetty eikä riviä, jolla oli `//` merkkijonossa ennen kommenttia, lueteltu; molemmat toimivat versiossa 6.0. Sarkainta ennen tunnistetta ei kokeiltu uudelleen.

### Luettelo ei seuraa jokaista muokkausta {#the-list-does-not-follow-every-edit}

Kun kirjoitin tiedostoon `// TODO: live` ja lopuksi Enterin, merkintä ilmestyi heti. Kun sitten kumosin kirjoituksen, merkintä jäi luetteloon väärällä tekstillä: se näytti `TODO: liveusing System.ComponentModel;`, joka yhdistää vanhan kommentin sitä seuranneeseen riviin. Se katosi, kun tiedostot käytiin läpi uudelleen, minkä tein testikomennolla. Versiossa 5.9.8 tiedosto käytiin läpi uudelleen, kun avasit sen, painoit siinä Enteriä ja muutamassa muussa tapauksessa; en tarkistanut, mitkä muut tapaukset pätevät yhä versiossa 6.0. Tiedoston tallentamista ei kokeiltu tällä kertaa. Jos merkintä on vanhentunut, avaa tiedosto uudelleen. Versiossa 5.9.8 myös Enterin painaminen tiedostossa toimi.

### Laajuus {#scope}

Painikkeiden vasemmalla puolella oleva ruutu kertoo, mistä paneeli etsii. Siinä luki **Ratkaisu**. Paneeli tuntee nämä laajuudet: ratkaisu, projekti, kaikki avatut tiedostot, nykyinen tiedosto, nimiavaruus ja nykyinen luokka. Kun laajuudeksi asetettiin nykyinen tiedosto, molemmat merkinnät säilyivät, koska molemmat kommentit ovat avoinna olleessa tiedostossa. Asetin sen testikomennolla. Luettelon avaaminen napsauttamalla ja kohdan valitseminen ei muuttanut laajuutta testissäni, joten en voi sanoa, miten se toimii hiirellä.
