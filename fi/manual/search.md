# Haku

**Haku > Etsi...** (Ctrl+Vaihto+F) avaa **Etsi tiedostoista** -ikkunan. Se etsii tekstiä ratkaisusi tiedostoista ja näyttää osumat **Hakutulokset**-paneelissa. Symbolin uudelleennimeämisestä katso [Koodin muokkaaminen](editor.md).

Näitä vaiheita kokeiltiin macOS:ssä sivun [Ensimmäinen OpenAvalon-ohjelmasi](../ui-framework/first-program.md) TipCalculator-esimerkillä. Ikkunaa ja asetuksia kokeiltiin uudelleen version 6.0.0 testiversiossa, kuten alla mainitaan; aiemmat testit tehtiin versiossa 5.9.8.

## Etsi tiedostoista -ikkuna {#the-find-in-files-window}

![Etsi tiedostoista -ikkuna](../../manual/images/find-in-files.png)

| Kenttä | Mitä se tekee |
|---|---|
| **Find what** | Etsittävä teksti. Luettelo muistaa aiemmat haut. |
| **Look in** | Mistä etsitään: **Nykyinen asiakirja**, **Nykyinen valinta**, **Kaikki avoimet asiakirjat**, **Koko projekti** tai **Koko ratkaisu**. |
| **File types** | Tiedostonimen malli, aluksi `*.*`. |
| **Sama kirjainkoko** | Erottaa sanat `Percent` ja `percent`. Ilman sitä molemmat osuvat. |
| **Vain koko sana** | Löytää tekstin vain kokonaisena sanana. |
| **Käytä säännöllisiä lausekkeita** | Lukee tekstin säännöllisenä lausekkeena. |

**Etsi kaikki** suorittaa haun ja luettelee jokaisen osuman. **Etsi seuraava** ei ole käytettävissä ennen kuin olet kirjoittanut tekstiä. Versiossa 6.0 kirjoitin `Percent` ja painoin **Etsi seuraava** kolme kertaa. Joka kerta editori valitsi seuraavan osuman ilman Sama kirjainkoko -asetusta: `percent` rivillä 8, `Percent` rivillä 18 ja `percent` rivillä 20 tiedostossa `Tip.cs`. Ikkuna pysyi sillä välin auki. Lähetin F3:n kerran testityökalusta ikkunan sulkemisen jälkeen; valinta ei siirtynyt, mutta työkalu ei ehkä lähetä näppäintä niin kuin näppäimistö, joten F3:a ja komentoa **Haku > Etsi seuraava** ei ole vahvistettu.

Kohdan **Look in** nimet ovat peräisin OpenDevelopin lähdekoodista; ikkunassa näkyi viisi kohtaa, ja koko ratkaisun hakua kokeiltiin. Asetuksia kokeiltiin testikomennolla, joka suorittaa saman haun avoimissa tiedostoissa, esimerkin kopiolla, jossa oli tiedosto `Words.cs`, jonka ensimmäinen rivi on `// Percent percent PERCENT PercentX xPercent`:

- Ilman asetusta **Sama kirjainkoko** haku `Percent` löysi kaikki kirjoitusasut, myös `PercentX`:n ja `xPercent`:n. Sen kanssa vain täsmälleen saman kirjoitusasun.
- **Vain koko sana** jätti pois `PercentX`:n ja `xPercent`:n. Kun myös **Sama kirjainkoko** oli päällä, vain täsmälleen koko sana löytyi.
- Asetuksella **Käytä säännöllisiä lausekkeita** `a.b` löysi `a.b`:n, `a1b`:n ja `a+b`:n. Ilman sitä vain `a.b`:n. Malli, josta puuttui sulje, `(`, antoi virheen "Invalid pattern '(' at offset 1. Not enough )'s." eikä tuloksia.
- **File types**: versiossa 5.9.8 tällä kentällä ei ollut testissä vaikutusta. Versiossa 6.0 sama testikomento, suoritettuna koko ratkaisulle ja avoimille tiedostoille, löysi osumia `.cs`- ja `.xaml`-tiedostoista malleilla `*.*` ja `*.cs;*.xaml`, vain `.cs`-tiedostoista mallilla `*.cs`, vain `.xaml`-tiedostoista mallilla `*.xaml` eikä mitään mallilla `*.txt`. Laitoin sitten samat mallit itse ikkunan **File types** -kenttään ja painoin **Etsi kaikki**. Hakutulokset-paneeli näytti 6 osumaa mallille `*.cs`, 2 mallille `*.xaml`, 8 mallille `*.cs;*.xaml` eikä yhtään mallille `*.txt`.


## Hakutulokset-paneeli {#the-search-results-pad}

Paina **Etsi kaikki**, niin **Hakutulokset**-paneeli avautuu ikkunan alaosaan.

![Hakutulokset-paneeli ja sanan Percent osumat](../../manual/images/search-results.png)

Ylin rivi kertoo, mitä etsittiin ja montako osumaa on kuinka monessa tiedostossa, esimerkiksi "Occurrences of 'Percent' (8 occurrences in 2 files)". Jokainen osuma on rivi, jossa ovat sen rivi- ja sarakenumero hakasulkeissa, rivin teksti osuma lihavoituna ja tiedosto. Ilman asetusta **Sama kirjainkoko** haku `Percent` löysi myös `percent`:n.

Ikkuna-valikon **Työkalut**-kohta luettelee Hakutulokset-paneelin (ei kokeiltu tällä versiolla). Paneelin työkalurivin lopussa olevat kaksi nuolipainiketta laajentavat ja tiivistävät kaikki ryhmät. Alussa olevia kahta hakukuvakkeella varustettua painiketta ei kokeiltu.

## Korvaaminen {#replace}

**Haku > Korvaa...** (Ctrl+H) on sama ikkuna tekstin muuttamiseen. Kokeilin korvaamista testikomennolla, joka tekee saman työn avoimen editorin tekstiin eikä tallenna tiedostoa:

- Säännöllinen lauseke, jossa on ryhmä, `foo\((\d+)\)` korvattuna lausekkeella `bar[$1]`, muutti `foo(1)`:n muotoon `bar[1]` ja `foo(22)`:n muotoon `bar[22]`.
- Asetuksilla **Sama kirjainkoko** ja **Vain koko sana** sanan `Percent` korvaaminen kirjaimella `Q` muutti vain yhden erillisen `Percent`:n, ei sanoja `percent`, `PERCENT`, `PercentX` tai `xPercent`.

Itse ikkunaa **Korvaa**- ja **Korvaa kaikki** -painikkeineen ei avattu tätä sivua varten.
