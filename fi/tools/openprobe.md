# OpenProbe {#openprobe}

OpenProbe profiloi .NET-ohjelmia. Se on OpenDevelopin Profiloija-apuohjelma yksinään, ilman IDE:tä. Lue ensin [Itsenäiset työkalut](README.md), niin tiedät, missä tilassa se on: se on rakennettu ja kokeiltu vain macOS:ssä Apple-sirulla, eikä mitään voi vielä ladata.

## Mitä voit tehdä {#what-you-can-do}

- **Profiloi ohjelma:** käynnistä ohjelma argumentteineen ja työhakemistoineen ja tallenna sitä sen ensimmäisestä käskystä alkaen. Ohjelma on suoritettava tiedosto, sovellusisäntä (app host) tai .NET-`.dll`. Valitse **CPU**- tai **allokointi**profilointi. Myös IDE:ssä on nyt tämä komento kohdassa **Analyysi > Profiloija**.
- **Liity käynnissä olevaan prosessiin** CPU- tai allokointiprofilointia varten.
- Odota **diagnostiikkaportin** avulla ohjelmaa, jonka käynnistät itse.
- Ota prosessista **keon tilannevedos** tai **muistivedos**.
- Avaa `.nettrace`-, `.gcdump`- ja vedostiedostoja ja lue niitä Havainnot-näkymällä.

## Mitä siinä ei ole {#what-it-does-not-have}

Projektia tai virheenkorjainta tarvitsevat komennot on piilotettu OpenProbessa. IDE:ssä esimerkki on **Profile Selected Tests**.

## Ei kokeiltu {#not-tried}

- Windows ja Linux.
- Tämä sivu ei kerro, mitä ohjelmia ja suoritusympäristöjä se voi profiloida. En testannut sitä tätä sivua varten.

## Katso myös {#see-also}

- [Ylimääräiset apuohjelmat](../manual/extra-addins.md): Profiloija IDE:ssä ja mikä siinä toimii.
