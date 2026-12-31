---
title: 'OpenDevelop-työkalut: IDE:n varaan rakennetut itsenäiset sovellukset'
description: OpenWharf, OpenDecompile ja OpenProbe ovat yhteen tarkoitukseen tehtyjä sovelluksia, jotka suorittavat yhtä OpenDevelopin laajennusta ilman IDE:tä. Tämä sivu kertoo, mikä kukin on ja missä tilassa se on.
---

# Itsenäiset työkalut {#standalone-tools}

OpenWharf, OpenDecompile ja OpenProbe ovat pieniä sovelluksia kukin yhtä työtä varten. Jokainen on OpenDevelop-apuohjelma, joka latautuu myös IDE:ssä, käynnistettynä yksinään omalla nimellään ja kuvakkeellaan ja vain tarvitsemillaan ikkunoilla. Et tarvitse IDE:tä, eivätkä sovellukset jaa asetuksia sen kanssa.

| Sovellus | Mitä se tekee |
|---|---|
| [OpenWharf](openwharf.md) | Hallitsee säiliöitä, levykuvia, taltioita ja verkkoja sekä muokkaa Dockerfile- ja Compose-tiedostoja |
| [OpenDecompile](opendecompile.md) | Avaa .NET-kokoonpanoja ja näyttää ne C#:na, kuten ILSpy |
| [OpenProbe](openprobe.md) | Profiloi .NET-ohjelman, ottaa keon tilannevedoksia ja muistivedoksia ja avaa tallenteita |

## Näiden sovellusten tila {#state-of-these-apps}

Nämä sovellukset ovat uusia, ja olen suorittanut niitä vain paikallisesti:

- Ne on rakennettu ja kokeiltu vain macOS:ssä Apple-sirulla. Windowsia ja Linuxia ei kokeiltu.
- Mikään julkaisu ei vielä koosta niitä, eikä ladattavaa ole. Tämä sivu kertoo, kun se muuttuu.
- Koonti on purettuna noin 180–200 Mt, koska jokainen sovellus sisältää oman .NET-suoritusympäristönsä. Pakattuna se on noin 50 Mt.

Samat ominaisuudet ovat OpenDevelop 6.0:ssa apuohjelmina. Sivut [Dockerfile-tiedostojen korostus ja täydennys](../manual/dockerfile.md), [Käytä OpenDevelopia ILSpyn korvaajana](../manual/ilspy.md) ja [Ylimääräiset apuohjelmat](../manual/extra-addins.md) kuvaavat ne siellä.

## Miten ne on tehty {#how-they-are-made}

Tällainen sovellus on OpenDevelopin ikkuna ja apuohjelmien lataaja sekä tuotetiedosto, joka nimeää sovelluksen, sen kuvakkeen ja IDE:n osat, jotka se näyttää. Ominaisuudet tulevat laajennuksesta, samasta, jonka IDE lataa. Suunnittelu on tiedostossa [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md), ja se on kokeellinen. Jokaisen sovelluksen Tietoja-ikkuna nimeää isännäkseen OpenDevelopin.
