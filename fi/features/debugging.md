---
title: 'Ilmainen, avoimen lähdekoodin C#- ja .NET-virheenkorjain IDE:ssä'
description: 'Tee .NET-ohjelmien virheenkorjaus Windowsissa, macOS:ssä ja Linuxissa: ehdolliset keskeytyskohdat, lokiviestit, prosessiin liittyminen, takaisinkäännetty lähdekoodi ja useita ohjelmia yhtä aikaa.'
---

# Tee .NET-ohjelmien virheenkorjaus

OpenDevelop tekee .NET-ohjelmien virheenkorjausta Windowsissa, macOS:ssä ja Linuxissa. Sen virheenkorjain on [SharpDbg](https://github.com/MattParkerDev/sharpdbg), Matt Parkerin C#:lla kirjoittama avoimen lähdekoodin projekti. OpenDevelop käyttää [haarautettua versiota](https://github.com/lextudio/sharpdbg), jossa on omia muutoksia.

![Ohjelma pysähtyneenä keskeytyskohtaan muuttujineen](../../manual/images/debugging.png)

## Mitä voit tehdä {#what-you-can-do}

- Pysäytä riville, vain tietyllä ehdolla tai tietyn osumamäärän jälkeen. Keskeytyskohta voi myös kirjoittaa viestin pysähtymättä.
- Askella, suorita kohdistimeen asti ja aseta seuraavaksi suoritettava rivi.
- Tarkastele muuttujia, tarkkailulausekkeita, kutsupinoa ja säikeitä ja laske lausekkeen arvo.
- Liity jo käynnissä olevaan .NET-ohjelmaan.
- Avaa takaisinkäännetty lähdekoodi, kun kirjastolla ei ole symboleja.
- Käynnistä `launchSettings.json`-tiedoston profiileilla.

## Löydä oikea työkalu {#jobs}

| Haluat | Käytä |
|---|---|
| Nähdä arvot koodia lukiessasi | Ohjelma on pysähtynyt: arvot näkyvät niitä käyttävien rivien perässä, ja muuttunut arvo on eri värinen |
| Pysähtyä vain, kun sillä on väliä | Keskeytyskohtaa, jossa on ehto tai osumamäärä tai joka odottaa toista keskeytyskohtaa |
| Tutkia kirjastoa ilman sen lähdekoodia | [Takaisinkäännettyä koodia](decompiler.md) keskeytyskohtineen |
| Seurata jo käynnissä olevaa ohjelmaa | **Virheenkorjaus > Liity prosessiin** |
| Tehdä virheenkorjaus asiakkaalle ja sen palvelimelle | [Useita käynnistysprojekteja](../manual/several-projects.md) |
| Selvittää, miksi ohjelma kaatui | **Virheenkorjaus > Avaa muistivedos virheenkorjaimessa** |
| Tehdä virheenkorjaus yhdelle tiedostolle | [C#-tiedostot ilman projektia](csharp-scripts.md) |
| Tehdä virheenkorjaus puhelimessa | [Android- ja iOS-sovellukset](mobile.md) |

Kaksi ensimmäistä, muistivedos ja takaisinkäännetty koodi vaativat version 6.0.0 tai uudemman.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Uutta versiossa 6.0.0 {#new-in-6-0-0}

Kokeilin useimpia näistä macOS:ssä version 6.0.0 testiversioilla. [Virheenkorjaus](../manual/debugging.md#more-debugger-windows) kertoo, mikä toimi ja mikä ei. Linuxissa on tarkistettu vain perusvirheenkorjaus.

- Tee virheenkorjaus usealle ohjelmalle yhtä aikaa, esimerkiksi [usealle käynnistysprojektille](../manual/several-projects.md).
- Pysähdy Blazor WebAssembly -sivun koodiin Chromium-selaimessa.
- Tee virheenkorjaus [Aspire](../manual/aspire.md)-sovelluksen palveluille Aspire-apuohjelmalla.

- Lisää virheenkorjaimen ikkunoita: Automaattiset, Tehtävät, Rinnakkaiset pinot, Rinnakkainen tarkkailu, Muisti, Rekisterit, Konekielinen koodi, Pikatarkkailu ja Pinojäljityksen selain.
- Käynnissä olevan WPF-ohjelman Live-visuaalipuu.
- Muuta arvoa virheenkorjauksen aikana muuttujaikkunoissa ja työkaluvihjeessä.
- Funktiokeskeytyskohdat, väliaikaiset ja riippuvat keskeytyskohdat, keskeytyskohtaryhmät, tilannevedospisteet, Askella tiettyyn kutsuun, Suorita napsautettuun ja Pakota suoritus kohdistimeen.
- Liity uudelleen viimeisimpään ohjelmaan komennolla Liity uudelleen prosessiin.
- Poikkeuskortti rivin alla, PerfTips-suorituskykyvihjeet, kiinnitetyt tietovihjeet sekä visualisoijat JSON-tiedoille ja kuville.
- Kirjaston alkuperäiset symbolit ja lähdekoodi ennen takaisinkääntäjää.
- Avaa muistivedos valitsemalla **Virheenkorjaus > Avaa muistivedos virheenkorjaimessa**.
- [Tee virheenkorjaus koodille, jolla ei ole lähdekoodia](../manual/debugging.md#decompiled-code): aseta keskeytyskohtia ja askella takaisinkäännetyssä kirjastossa.

Käyttöohjeen sivu [Virheenkorjaus](../manual/debugging.md) sisältää komennot ja pikanäppäimet.

## Ei tuettu {#not-supported}

.NET Framework -ohjelmat.
