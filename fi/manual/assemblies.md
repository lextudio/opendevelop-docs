# Lue kokoonpanoa ilman sen lähdekoodia {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop näyttää käännetyn .NET-ohjelman tai -kirjaston C#-koodina. Sen avulla voit katsoa, miten käyttämäsi kirjasto toimii, tai tutkia koostamaasi ohjelmaa. Takaisinkääntäjänä on [ILSpyn](https://github.com/icsharpcode/ILSpy) moottori.

Kokoonpano avautuu vain luku -projektina **Projektit**-paneeliin. Aiempien versioiden **Kokoonpanot**-paneelia ei enää ole. Takaisinkääntäjän muista toiminnoista, kuten **Analysoi**, metatietotaulukot ja vertailu, katso [Käytä OpenDevelopia ILSpyn korvaajana](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Katso koodia, jonka lähdettä sinulla ei ole](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Avaa kokoonpano {#open-an-assembly}

1. Valitse **Tiedosto > Avaa > Kokoonpano...**.
2. Valitse yksi tai useampi `.dll`- tai `.exe`-tiedosto, NuGet-paketti (`.nupkg`) tai yhdeksi tiedostoksi julkaistu ohjelma.

Ratkaisua ei tarvita. Jos ratkaisu on auki, kokoonpano ilmestyy sen projektien viereen.

Paketissa voi olla sama kirjasto usealle .NETin versiolle. OpenDevelop kysyy silloin **avattavat kokoonpanot**, ja uusimman .NETin kokoonpano on valmiiksi valittuna. Jos avaat kaksi niistä, molemmilla on **Projektit**-paneelissa sama nimi; kunkin tiedoston ensimmäiset rivit kertovat, kummasta se on peräisin.

### Muita tapoja avata {#other-ways-in}

- **Tiedosto > Avaa > Avaa käynnissä olevasta prosessista...** luettelee tililläsi käynnissä olevat .NET-ohjelmat. Valitse jokin nähdäksesi sen kokoonpanot ja lisää haluamasi, tai valitse **Lisää aloituskokoonpano**.
- **Tiedosto > Avaa > Avaa kokoonpano GAC:sta...** on vain Windowsissa.
- **Siirry määritelmään** kirjaston tyypissä tai jäsenessä avaa sen koodin, kun lähdekoodia ei ole.
- Kun teet virheenkorjausta, avaa kehys, jolla ei ole lähdekoodia. Katso [Tee virheenkorjaus koodille, jolla ei ole lähdekoodia](debugging.md#decompiled-code).

Itse avaamasi kokoonpanot avautuvat uudelleen seuraavalla käynnistyksellä. OpenDevelopin määritelmää varten avaamat eivät avaudu. Sulje kokoonpano napsauttamalla sitä **Projektit**-paneelissa hiiren kakkospainikkeella ja valitsemalla **Sulje**.

## Etsi tyyppi tai jäsen {#find-a-type}

Näet nimiavaruudet laajentamalla kokoonpanon **Projektit**-paneelissa. Näet tyypit laajentamalla nimiavaruuden ja jäsenet laajentamalla tyypin. Tyypillä on myös **Base Types** ja, jos muita tyyppejä voi periytyä siitä, **Derived Types**.

- Napsauta tyyppiä tai jäsentä kerran nähdäksesi, missä tiedostossa sen koodi on. Kansio **Lähde** avautuu, ja kehys merkitsee tiedoston. Napsauttamasi kohde pysyy valittuna, eikä tiedosto avaudu.
- Avaa tyypin tai jäsenen koodi oikealta riviltä kaksoisnapsauttamalla sitä.
- Napsauta sitä hiiren kakkospainikkeella ja valitse **Näytä lähdekoodissa** siirtyäksesi tiedostoon paneelissa. Samassa valikossa ovat **Analysoi**, **Decompile to new tab** ja **Tallenna koodi...**.

Kansiossa **Lähde** ovat kaikki kokoonpanon C#-tiedostot, yksi kutakin tyyppiä kohden, ja se on aluksi suljettuna. Myös editorissa avoinna oleva tiedosto merkitään siellä.

<a id="the-toolbar"></a>

## Lue koodi {#read-the-code}

Avaa tyyppi tai tiedosto **Lähde**-kansiosta. Sen välilehdellä on lukko ja nimen perässä **[decompiled]**. Voit lukea ja kopioida koodia mutta et muuttaa sitä.

Ensimmäiset rivit kertovat, mistä koodi on peräisin: kokoonpanon ja sen version, tiedoston tai paketin sekä takaisinkääntäjän moottorin ja OpenDevelopin versiot. Kun kokoonpanolla on PDB-tiedosto, paikallisilla muuttujilla on lähdekoodin mukaiset nimet.

- **Siirry määritelmään** ja **Etsi viittaukset** toimivat kuten omassa koodissasi. **Etsi viittaukset** toimii myös oman koodisi ja avatun kokoonpanon välillä, kumpaankin suuntaan.
- **Etsi kantasymbolit** ja **Etsi johdetut symbolit** luettelevat tyypin yläpuolella ja alapuolella olevat tyypit.
- **Hae Microsoft Docsista...** avaa .NET-tyypin tai -jäsenen dokumentaation verkkoselaimessa.
- **Näytä IL** avaa tyypin tai metodin [IL-koodin](ilspy.md#read-il).

Nämä kohdat ovat valikossa, joka avautuu napsauttamalla nimeä hiiren kakkospainikkeella. Ensimmäisellä kerralla valikosta voivat puuttua **Siirry määritelmään**, **Etsi viittaukset** ja kaksi niiden jälkeistä kohtaa, koska OpenDevelop etsii nimeä vielä. Avaa valikko uudelleen.

## Tallenna projektina {#save-as-a-project}

Napsauta kokoonpanoa **Projektit**-paneelissa hiiren kakkospainikkeella, valitse **Tallenna C#-projektina...** ja valitse kansio. OpenDevelop luo sinne kansion, jolla on kokoonpanon nimi. Jos kansio on olemassa eikä ole tyhjä, mitään ei tallenneta. Jos haluat tallentaa useita kokoonpanoja yhdessä, valitse ne ja valitse **Tallenna ratkaisuna...**.

Viesti kertoo, montako osaa ei voitu takaisinkääntää. Myös resurssit tallennetaan, ja käännetty XAML muuttuu taas `.xaml`-tiedostoiksi.

Tallennettu koodi on alku, eikä se välttämättä koostu ilman muutoksia. .NET Standard -kirjaston projekti voi viitata tietokoneesi .NET-suoritusympäristön tiedostoihin. Jos se ei koostu, korvaa nämä viittaukset kirjaston käyttämillä NuGet-paketeilla.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Asetukset {#options}

**Työkalut > Asetukset > Takaisinkääntäjä** asettaa C#-version ja koodin tyylin. **OK**-painikkeen jälkeen avoinna olevat kokoonpanot takaisinkäännetään uudelleen. Katso [takaisinkääntäjän asetukset](ilspy.md#options).

Poista valinta kohdasta **Takaisinkäännä symboliton koodi virheenkorjauksen aikana**, jos et halua takaisinkäännettyä koodia virheenkorjausistunnon aikana.

## Kokeiltu ja kokeilematta {#tried-and-not-tried}

Kokeilin näitä vaiheita macOS:ssä ja Linuxissa Newtonsoft.Jsonilla, Serilogilla, .NETin kirjastoilla ja omilla ohjelmillani, enimmäkseen IDE:n automaation kautta. Windowsissa kehittäjät kokeilivat avaamista GAC:sta ja käynnissä olevasta prosessista.

Kokeilin **Projektit**-paneelin tyyppejä ja jäseniä Newtonsoft.Jsonilla version 6.0.0 testiversiolla macOS:ssä automaation kautta, en oikealla hiirellä.
