---
title: OpenAvalonin esittelysivu
description: Oikeita sovelluksia, kuten IDE ja työnkulkusuunnittelija, rakennettuina OpenAvalonilla, avoimen lähdekoodin WPF- ja Windows Forms -jakelulla.
---

# OpenAvalonin esittelysivu

Nämä sovellukset käyttävät OpenAvalonia. Molemmat alkoivat Windowsin WPF-ohjelmina, ja molemmat ovat avointa lähdekoodia, joten voit lukea, miten ne tekivät sen.

| Sovellus | Mikä se on | Ennen | OpenAvalonin kanssa |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | IDE C#:lle ja .NETille | SharpDevelop, Windowsille | Windows, macOS ja Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Työnkulkujen suunnittelija | .NET Framework 4.5.2, Windowsille | .NET 10, Linuxille, macOS:lle ja Windowsille |

## OpenDevelop {#opendevelop}

[OpenDevelop](/fi/) on LeXtudion kehittämä IDE, joka jatkaa SharpDevelopin työtä. SharpDevelop toimi vain Windowsissa. OpenAvalonin kanssa samanlainen WPF-käyttöliittymä toimii Windowsissa, macOS:ssä ja Linuxissa: telakointi, koodieditori, suunnittelijat, virheenkorjain, terminaali ja monia työkaluikkunoita.

![OpenDevelop ja sen WPF-suunnittelija](../../manual/images/designer.png)

Se on myös OpenAvalonin suurin testi: [sen omat testit käynnistävät oikean IDE:n ja ohjaavat sitä](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Ominaisuudet](../features/README.md) · [Lähdekoodi](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

Andrei Orosin [Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) näyttää, miten Windows Workflow Foundationin suunnittelija lisätään omaan sovellukseen. Vuoden 2014 alkuperäinen tarvitsee .NET Frameworkin ja Windowsin. Joulukuussa 2026 sen tekijä siirsi sen .NET 10:een ja OpenAvaloniin ja otti työnkulun suoritusympäristöksi [CoreWF](https://github.com/UiPath/CoreWF):n.

![Rehosted Workflow Designer pysäytettynä keskeytyskohtaan vuokaaviossa](/openavalon/showcase/rehosted-workflow-designer.png)

*Kuva: Andrei Oros, projektin säilöstä, [MIT-lisenssi](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Enemmän kuin ennen:** uudella versiolla voi tehdä työnkululle virheenkorjauksen keskeytyskohtineen, askelluksineen ja kutsupinoineen. Alkuperäisellä ei voinut.
- **Avoin lähdekoodi auttaa:** Microsoftin omaa työnkulkusuunnittelijaa ei koskaan siirretty. Tämä perustuu [OpenDevelopin apuohjelmien](https://github.com/lextudio/opendevelop-addins) suunnittelijaan.
- **Missä se toimii:** Linuxissa, macOS:ssä ja Windowsissa, kuten tekijä sanoo projektin kuvauksessa.

[Lähdekoodi](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Mitä muuttui Windows-versiosta](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Näytä sovelluksesi {#show-your-application}

Käytätkö OpenAvalonia tai siirrätkö ohjelmaa siihen? Tälle sivulle sovelluksia lisäävät pull requestit ovat tervetulleita, myös keskeneräisestä työstä.

Muokkaa [tätä sivua](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) [dokumentaatiosäilössä](https://github.com/lextudio/opendevelop-docs) ja kerro:

- mikä sovellus on, linkin kanssa
- millä se toimi ennen ja millä järjestelmillä olet kokeillut sitä OpenAvalonin kanssa
- mikä ei vielä toimi, jos tiedät jotakin

Voit lisätä kuvan, jota saamme näyttää, kansioon `public/openavalon/showcase/`. Englanti riittää; käännämme tekstin kiinaksi.

Jos et halua tehdä pull requestia, [avaa issue](https://github.com/lextudio/openavalon/issues) samoilla tiedoilla.

Tuo oma WPF-ohjelmasi aloittamalla sivulta [WPF- tai Windows Forms -ohjelman siirtäminen](../ui-framework/migrating.md).
