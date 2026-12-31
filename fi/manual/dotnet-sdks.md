# .NET-suoritusympäristö ja .NET SDK

OpenDevelop käyttää .NETiä kahdessa erillisessä roolissa. Tämä sivu selittää ne, jotta tiedät, mistä asennuksesta ongelma johtuu. SDK:n valitsemisesta kerrotaan sivulla [OpenDevelopin asentaminen](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Avaa projekti, joka sinulla jo on](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Suoritusympäristö suorittaa IDE:n {#the-runtime-runs-the-ide}

OpenDevelop on itsekin .NET-ohjelma. Se tarvitsee .NET 11 -suoritusympäristön ja valitsee sen käynnistyessään. Tämä valinta ratkaisee vain sen, miten IDE toimii. Se ei ratkaise, miten projektisi koostetaan.

## SDK koostaa projektisi {#the-sdk-builds-your-projects}

Palautus, koonti, suoritus, virheenkorjaus ja testaus käyttävät SDK:ta, joka on valittu kohdassa **Työkalut > Asetukset > Yleiset > .NET SDK**. Jos et ole valinnut mitään, OpenDevelop käyttää sen .NET-asennuksen SDK:ta, jolla se käynnistyi.

OpenDevelop ei lähde etsimään toista SDK:ta, kun koonti epäonnistuu. Jos projekti tarvitsee uudemman SDK:n, valitse se asetuksista; vain siellä valinta tehdään. Myöskään ympäristömuuttujat, kuten `DOTNET_ROOT`, eivät ohita sitä.

## Miksi nämä pidetään erillään {#why-the-two-are-kept-apart}

Yksi koonti käyttää yhtä SDK:ta alusta loppuun. Kun kahden asennuksen osia sekoitetaan samassa koonnissa, MSBuild voi epäonnistua virheisiin, jotka eivät osoita lähellekään syytä, kuten `MSB4018` tai `MSB4216`. Kun koonti pidetään valitussa SDK:ssa, tämä vältetään ja OpenDevelopin koonti käyttäytyy kuten `dotnet build` samalla SDK:lla.
