---
description: F# OpenDevelopissa. Täydennys, tiedostojen järjestys, C#-viittaukset, F# Interactive, komentosarjat, testit ja virheenkorjaus sekä se, mikä ei toimi.
---

# F#-projektit

OpenDevelop avaa, muokkaa, koostaa ja suorittaa F#-projekteja ja tekee niille virheenkorjausta. F#-tuki tulee sen mukana ja tarvitsee vain .NET SDK:n. Tämä sivu kertoo, mikä toimii ja mikä ei.

| Osa | Tuki |
|---|---|
| Projektit ja [mallit](#create-a-project) | Kyllä |
| [Tiedostojen järjestys](#file-order) | Kyllä, näytetään ja muutetaan **Projektit**-paneelissa |
| [Täydennys, virheet, siirtyminen, uudelleennimeäminen](#edit-code) | Kyllä |
| [Viittaukset C#-projekteihin](#use-a-csharp-project) | Kyllä. Editori näkee C#-koodin muutokset koonnin jälkeen |
| [Muotoilu](#format-code) | Fantomasilla, jonka asennat itse |
| [F# Interactive](#interactive) | Kyllä |
| [Komentosarjat (`.fsx`)](#scripts) | Osittain: niitä muokataan kuten muita F#-tiedostoja ja lähetetään F# Interactiveen. F5 ei suorita niitä |
| [Yksikkötestit](#test) | Kyllä, Microsoft.Testing.Platformilla |
| [Virheenkorjaus](#debug) | Kyllä. Lausekkeet kirjoitetaan C#:lla, mukana [kolme F#:n operaattoria](#expressions) |
| [WPF-ikkunat](vb-fsharp-desktop.md#events-in-an-f-window) | Kyllä, suunnittelijalla |
| Windows Forms -suunnittelija | Ei. Kirjoita lomake koodina |
| Muiden pakettien [analysaattorit](#analyzers) | Eivät editorissa |
| [Tyyppitoimittajat](#type-providers) | Ei kokeiltu oikealla |
| F#-koodin Hot Reload | Ei |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Opi F#:ää](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Luo projekti {#create-a-project}

Valitse **Tiedosto > Uusi > Ratkaisu** ja aseta kieliruuduksi F#. Luettelo tulee .NET SDK:sta. SDK 11:ssä on F#:lle nämä mallit: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** sekä xUnitin, NUnitin ja MSTestin testiprojektit. OpenAvalon lisää [WPF- ja Windows Forms -sovelluksen](vb-fsharp-desktop.md#templates).

Projektin asetusten **Kääntäminen**-sivulla ovat F#-kääntäjän asetukset; katso [Koostaminen](building.md#project-options).

## Tiedostojen järjestys {#file-order}

F# kääntää projektin tiedostot projektitiedoston järjestyksessä. Tiedosto voi käyttää vain sitä, mitä sen yläpuolisissa tiedostoissa on.

- **Projektit**-paneeli luettelee tiedostot tässä järjestyksessä.
- Muuta järjestystä napsauttamalla tiedostoa hiiren kakkospainikkeella ja valitsemalla **Siirrä ylös** tai **Siirrä alas**. Tiedosto siirtyy naapurinsa ohi, ja koko kansion ohi, jos naapuri on kansio. Kansiossa oleva tiedosto pysyy siinä.
- Luo tiedosto napsauttamalla projektia hiiren kakkospainikkeella, valitsemalla **Lisää > Uusi kohde** ja sitten **F# Source File (.fs)** tai **F# Script (.fsx)**.
- Uusi tiedosto sijoitetaan kansionsa muiden tiedostojen yläpuolelle. Siirrä sitä alaspäin, jos se tarvitsee jotakin niistä.

Jos toisen tiedoston nimeä "ei ole määritetty", tarkista ensin järjestys. Editori seuraa uutta järjestystä ilman uudelleenkäynnistystä.

## Muokkaa koodia {#edit-code}

| Toimii | Huomautuksia |
|---|---|
| Täydennys ja parametriohje | Myös C#-projektien ja pakettien tyypeille. Itsestään avautuneessa luettelossa välilyönti ja Enter eivät valitse mitään ennen kuin kirjoitat kirjaimen; Sarkain valitsee |
| Virheet ja varoitukset kirjoittaessa | |
| Osoitusvihje | Nimen tyyppi, dokumentaatio ja kokoonpano |
| Siirtyminen määritelmään, tyyppiin tai toteutukseen | Myös FSharp.Coreen |
| Viittausten haku, korostus, uudelleennimeäminen | Kaikissa F#-projektin tiedostoissa |
| Funktion kutsujat | |
| Tyypit rivillä, kuten `: float` nimen jälkeen | [Rivinsisäiset vihjeet](editor.md#hints-while-you-read) |
| Taittaminen sekä haalistettu koodi, jonka `#if` jättää pois | |
| Käyttämättömät `open`-rivit ja käyttämättömät nimet harmaina | |
| Hehkulamppu | Lisää `open`-rivin tuntemattomalle nimelle, kuten `open System.Text` nimelle `StringBuilder`, tai korvaa nimen samankaltaisella. Lisää `match`-lausekkeen puuttuvat tapaukset, tietueen puuttuvat kentät ja rajapinnan jäsenet. Poistaa tarpeettomat sulkeet |
| Enter | Kun rivi päättyy merkkiin `=`, `->`, sanaan `then` tai `do` tai avaavaan sulkeeseen, seuraava rivi alkaa yhden askeleen oikeammalta |

**Etsi kantasymbolit** ja **Etsi johdetut symbolit** eivät toimi.

Editorin F#-tuntemus tulee kielipalvelimesta FsAutoComplete, joka tulee OpenDevelopin mukana. Se ei käynnisty, kun kansio on [rajoitetussa tilassa](workspace-trust.md).

## Käytä C#-projektia {#use-a-csharp-project}

F#-projekti voi viitata C#-projektiin. F#-tiedostossa täydennys, osoitusvihje, parametriohje ja virheet tuntevat C#-tyypit. **Siirry määritelmään** tällaisessa tyypissä tai jäsenessä avaa ratkaisusi C#-tiedoston, ja sama toimii Visual Basic -projektille. **Askella sisään** siirtyy F#:sta myös C#-tiedostoon.

**Koosta sen jälkeen, kun muutat C#-koodia.** Editori lukee C#-projektin koostetun kirjaston. Uusi C#-metodi on F#-tiedostossa "ei määritetty", kunnes koostat.

## Muotoile koodia {#format-code}

**Muokkaa > Muotoile > Muotoile uudelleen** (Ctrl+K, Ctrl+D) tarvitsee [Fantomasin](https://fsprojects.github.io/fantomas/), F#:n muotoilijan. Ilman sitä mikään ei muutu, ja viesti tarjoaa sen asentamista. Voit myös asentaa sen itse ratkaisulle ratkaisun kansiossa:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Jos haluat sen käyttöön jokaisessa ratkaisussa, käytä sen sijaan komentoa `dotnet tool install --global fantomas`. Kokeilin ensimmäistä tapaa mutta en toista enkä viestin painikkeita.

## F# Interactive {#interactive}

**Näytä > F# Interactive** avaa `dotnet fsi` -komennon **Terminaali**-paneelissa. Valitse koodia F#-tiedostossa ja suorita se siellä painamalla Alt+Enter. [C# Interactive ja F# Interactive](interactive.md) sisältää yksityiskohdat.

F# Interactive ei tunne projektiasi. Lataa ensin tarvitsemasi:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Komentosarjat {#scripts}

`.fsx`-tiedostolla on täydennys, osoitusvihje ja virhemerkinnät myös projektin ulkopuolella, ja Alt+Enter lähettää sen rivit F# Interactiveen. F5 ei käynnistä sitä: **Virheluettelo**-paneeli ilmoittaa, ettei yksittäisiä tiedostoja tueta. Suorita koko komentosarja **Terminaali**-paneelissa:

```bash
dotnet fsi script.fsx
```

Komentosarjassa ei voi pysähtyä keskeytyskohtaan. Sitä varten sijoita koodi konsoliprojektiin. C#:ssa on tässä enemmän: katso [C#:n tiedostopohjaiset sovellukset](projects.md#file-based-apps).

## Testaus {#test}

**Yksikkötestit**-paneeli toimii F#:n kanssa kuten C#:n kanssa, jos testiprojekti käyttää [Microsoft.Testing.Platformia](unit-testing.md#microsoft-testing-platform). Uutta projektia varten valitse **xUnit Test Project** ja sen asetuksista xUnit **v3**. Testit ovat moduulin funktioita tai luokan jäseniä, ja paneeli näyttää nimet, kuten tämän, sellaisina kuin kirjoitit ne:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Anna moduulille eri nimi kuin projektille. xUnit v3:ssa projektissa `Tests` oleva moduuli `Tests` pysäyttää koonnin virheeseen FS0247.

## Virheenkorjaus {#debug}

[Virheenkorjaus](debugging.md) toimii kuten C#:ssa: keskeytyskohdat, funktiokeskeytyskohdat, lokiviestit, askellus, kutsupino, muuttujan muuttaminen ja poikkeukset. Paikalliset muuttujat näyttävät F#-arvot niin kuin F# ne kirjoittaa, esimerkiksi:

| Arvo | Näytetään muodossa |
|---|---|
| Tietue | `{ Name = "Ada" Age = 36 }`, kentät sen alla |
| Unionin tapaus | `Circle 1.0` |
| Option | `Some(Circle 1.0)` |
| Luettelo | `Length = 2` |

Kun askellat ulos funktiosta, näet myös arvon, jonka se palautti.

### Kirjoita lausekkeet C#:lla {#expressions}

**Tarkkailu**, **Pikatarkkailu**, **Konsoli** ja keskeytyskohtien ehdot lukevat C#:a, eivät F#:a. Kolme operaattoria on F#:n mukaisia, kun ohjelma on pysäytetty F#-koodissa:

| Operaattori | Merkitys |
|---|---|
| `n = 2` | Vertaa, kuten F#:ssa. Myös `n == 2` toimii |
| `n <> 2` | Eri suuri. Myös `n != 2` toimii |
| `n <- 2` | Antaa muuttujalle `n` arvon 2 |

Kirjoita kaikki muu C#:lla:

| F#:n sijasta | Kirjoita |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` tai <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Muita rajoituksia {#debug-limits}

- `async`-lohkossa näet vain arvot, joita lohkon loppuosa vielä käyttää. `task`-lohkossa katso **Paikalliset muuttujat** -paneelissa kohdan `this` alta tai kirjoita nimi **Tarkkailuun**.
- Rivien lopussa näkyvät arvot, jotka C#:ssa näkyvät, kun ohjelma on pysäytetty, puuttuvat F#:sta.

## Analysaattorit {#analyzers}

Editori merkitsee tarpeettomat sulkeet ja koodin, jonka `#if` jättää pois. Se ei lataa F#-analysaattoreita paketeista, kuten FSharp.Analyzers SDK:lla tehtyjä, eikä siinä ole asetusta, jolla voisi ottaa käyttöön lisää sen omia tarkistuksia. Voit silti suorittaa `fsharp-analyzers`-työkalun **Terminaali**-paneelissa tai koonnissasi; en kokeillut sitä.

## Tyyppitoimittajat {#type-providers}

Sekä kääntäjä että kielipalvelin lataavat tyyppitoimittajan, johon projekti viittaa. En kokeillut oikeaa, kuten FSharp.Dataa, joten en voi sanoa, kuinka hyvin täydennys toimii sen kanssa. Tyyppitoimittaja suorittaa paketin koodia, kun muokkaat. Avaa tällainen projekti vain, jos [luotat siihen](workspace-trust.md).

## Mitä kokeiltiin {#what-was-tried}

macOS:ssä Apple-sirulla ja .NET SDK 11:llä version 6.0.0 testiversion kielipalvelimella ja virheenkorjaimella mutta IDE:n ikkunan ulkopuolella: kaikki tämän sivun muokkaus-, C#-projekti-, muotoilu-, virheenkorjaus- ja lausekeosat kolmen tiedoston konsolisovelluksella ja C#-kirjastolla sekä xUnit v3 -testiprojektin ajo. Projektin omat testit kattavat tiedostojen järjestyksen, testien nimet, polun F#:sta C#- ja Visual Basic -tiedostoihin, näppäimet, jotka valitsevat täydennysluettelon kohdan, sekä koodin lähettämisen F# Interactiveen .NET 10:llä ja 11:llä.

IDE:n ikkunassa Ubuntussa näppäimistöllä ja hiirellä: täydennys, osoitusvihje, vihjeet ja virhemerkinnät projektissa ja komentosarjassa, hehkulampun lisäämä `open`-rivi, **Siirry määritelmään** F#:ssa ja C#-tiedostoon, viittausten haku, uudelleennimeäminen, tiedoston siirtäminen, Fantomas-viesti, rivin lähettäminen F# Interactiveen, keskeytyskohta, paikalliset muuttujat, vertailut **Tarkkailussa**, askeltaminen C#:hen sekä xUnit v3 -testien ajo, myös virheenkorjaimella. Muut hehkulampun toiminnot, komennolla **Lisää > Uusi kohde** luodut tiedostot, harmaat nimet, ylimääräinen askel Enterin jälkeen ja `<-` ovat macOS-ajoa uudempia, eikä niitä kokeiltu ikkunassa. Testit kattavat kaksi viimeistä.
