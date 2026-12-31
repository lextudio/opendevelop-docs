---
description: Käytä ilmaista OpenDevelop IDE:tä Chromessa tai Edgessä asentamatta sitä. Mikä toimii, mikä ei, missä selain säilyttää tiedostosi ja miten et menetä niitä.
---

# OpenDevelop selaimessa

Verkkoversio on IDE verkkosivulla: [ide.opendevelop.net](https://ide.opendevelop.net/). Mitään ei tarvitse asentaa, ei edes .NETiä. Editori, kääntäjä ja ohjelmasi toimivat selaimessa, sinun tietokoneellasi. [Tee uusi projekti](#make-a-project) aina, kun haluat kokeilla ideaa. Voit myös [avata GitHubin säilön](#open-a-repository) sen osoitteella.

::: warning Tämä on esiversio
Se on kehitysversio. Se voi olla uusinta julkaisua uudempi, eikä se ole yhtä vakaa kuin työpöytäversio. Pidä tärkeät projektit [tietokoneesi kansiossa](#where-your-files-are) tai pushaa ne GitHubiin. Päivittäiseen työhön [asenna OpenDevelop](installation.md).
:::

## Milloin käyttää työpöytäversiota {#desktop-version}

Verkkoversio sopii hyvin idean kokeilemiseen uudessa projektissa milloin tahansa, säilön tutkimiseen ja pieniin ohjelmiin. [Asenna työpöytäversio](installation.md), kun haluat:

- suorittaa ASP.NET Core -ohjelmia tai yksikkötestejä
- muuttaa koodia ohjelman käydessä Hot Reloadilla
- julkaista ohjelman
- työskennellä koodausagenttien kanssa **Keskustelu**-paneelissa tai asentaa apuohjelmia
- käyttää muuta Git-palvelinta kuin GitHubia

[Tämä taulukko](../features/mobile-and-web.md#at-a-glance) vertailee kaikkia versioita, ja [alla olevassa luettelossa](#what-does-not-work) ovat yksityiskohdat.

## Avointa lähdekoodia, ilman piilotettua palvelinta {#open-source}

- **Kuka tahansa voi saada koodin.** OpenDevelop on avointa lähdekoodia MIT-lisenssillä, verkkoversio mukaan lukien: tässä on [sen lähdekoodi](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), ja tässä on [valmis sivusto](https://github.com/lextudio/opendevelop-web). Voit lukea sen, koostaa sen, muuttaa sitä ja [laittaa sen omalle palvelimellesi](web-server.md). Sivuston säilön historia nimeää OpenDevelopin commitin, josta kukin päivitys on koostettu.
- **Koko ohjelman työstäminen yhdellä sivulla.** Luo projekti tai kloonaa sellainen, muokkaa sitä, suunnittele sen ikkunat, koosta, suorita ja tee virheenkorjaus sille ja pushaa muutoksesi. [Alla oleva taulukko](#project-types) kertoo, mikä toimii millekin projektille.
- **Kaikki toimii selaimen hiekkalaatikossa.** IDE, kääntäjät ja ohjelmasi ovat WebAssemblyä Chromessa tai Edgessä. Meillä ei ole tiliäsi.
- **Palvelin tekee kaksi asiaa.** Se lähettää sivuston tiedostot. Ja kun käytät Gitiä GitHubin kanssa, se välittää Gitin pyynnöt, koska GitHub ei vastaa muiden sivustojen sivuille. Kloonaamasi tai pushaamasi kulkee silloin sen kautta, mutta siinä ei ole koodia, joka tallentaisi sen. [Tietosuojasivu](../privacy.md#opendevelop-in-the-browser) kertoo, mitä Cloudflare voi kirjata lokiin. Voit lukea myös [sen ohjelman](https://github.com/lextudio/opendevelop-web/blob/master/server.js).

Sinun ei tarvitse uskoa sanaamme. Avaa selaimen kehittäjätyökalut ja katso **Network**-välilehteä. Itse sivuston lisäksi IDE ottaa yhteyttä nuget.orgiin ja lisäämiisi pakettilähteisiin, kun etsit tai palautat paketteja. Gitin pyynnöt menevät sivustolle osoitteisiin, jotka alkavat `/github/`. Suorittamasi ohjelma voi itse ottaa yhteyttä muihin palvelimiin. Katso [tietosuojasivu](../privacy.md#opendevelop-in-the-browser).

## Mitä tarvitset {#what-you-need}

- Ajantasaisen Chromen tai Edgen tietokoneella, grafiikkakiihdytys päällä. Firefox, Safari ja puhelimet eivät toimi.
- Vähintään 1440 × 900 -näytön. Suunnittelijoille 1920 × 1080 on parempi. Nämä ovat koot järjestelmäsi skaalauksen jälkeen: 2880 × 1800 -näyttö 200 %:n skaalauksella on 1440 × 900. Sivu ei käynnisty näytöllä, jonka lyhyempi sivu on alle 500.
- Hyvän yhteyden ensimmäiselle käynnille: noin 90 Mt ennen kuin ikkuna näkyy, ja noin 130 Mt lisää, kun avaat ensimmäisen projektin, .NET SDK:ta, koontia ja C#-palvelua varten. Nämä luvut on laskettu sivuston tiedostoista. Selain säilyttää tiedostot, joten myöhemmät käynnit alkavat nopeammin.

Pienemmällä näytöllä tee suunnittelijalle tilaa: ota paneeleille, kuten **Tuloste** ja **Git-muutokset**, käyttöön [automaattinen piilotus](windows.md) tai sulje ne.

Jos selain tai näyttö ei pysty suorittamaan OpenDevelopia, sivu kertoo, mitä puuttuu, ennen kuin suuri lataus alkaa, ja linkittää työpöytäversioon.

## Kokeile ideaa uudessa projektissa {#make-a-project}

Kun haluat kokeilla jotakin, tee uusi projekti. Se ei vaadi kirjautumista, asennusta eikä tietokoneesi kansiota. Valitse sopiva malli:

| Kokeiltava | Malli |
|---|---|
| Koodinpätkä, algoritmi tai NuGet-paketti | **Console App** |
| Ikkuna XAML:lla | **OpenAvalon WPF Application** |
| Lomake ohjausobjekteineen | **OpenAvalon Windows Forms App** |
| Usean ohjelman jakama koodi | **Class Library** |

Jokainen on saatavilla C#:lle, Visual Basicille ja F#:lle. [Tämä taulukko](#project-types) kertoo, mikä toimii millekin.

Konsoliohjelmalle vaiheet ovat nämä. Ne poikkeavat [työpöytäversion vaiheista](first-project.md).

1. Valitse **Tiedosto > Uusi > Ratkaisu**, valitse **Console App** ja valitse **Seuraava**. Jos luettelo on lyhyt, siinä ovat vain aiemmin käyttämäsi mallit: valitse **Kaikki projektityypit**.
2. Anna nimeksi `HelloWorld`. Pidä sijainti `/home/OpenDevelop Projects`, joka on selaimessa, tai anna tietokoneesi kansio polun `/folders` alta: katso [alta](#open-a-folder-of-your-computer).
3. Jätä **Luo ratkaisulle kansio** valituksi ja valitse **Luo**. Suoraan kansiossa `/home` tai `/folders` oleva projekti ei koostu.
4. Ensimmäisen projektin myötä sivu lataa .NET SDK:n ja näyttää tekstin **Loading the .NET SDK…**. Odota, kunnes projekti on **Projektit**-paneelissa. Sitten sen päälähdetiedosto avautuu.
5. Paina Ctrl+F5. Ohjelma koostetaan ja suoritetaan **Terminaali**-paneelissa, koska konsoli-ikkunaa ei ole.
6. Tee virheenkorjaus painamalla F5. Virheenkorjain on selainta varten tehty, ja se [pystyy vähempään](#what-does-not-work) kuin työpöytäversion virheenkorjain.

Chrome ja Edge pitävät joitakin pikanäppäimiä itsellään, kuten Ctrl+N, Ctrl+T ja Ctrl+W. Käytä näille komennoille valikkoja.

WPF- tai Windows Forms -projekti alkaa samalla tavalla. Sen ikkuna tai lomake avautuu suunnittelijassa, lukuun ottamatta F#-lomaketta, ja [ohjelma toimii omassa välilehdessään](#run-a-wpf-program).

Kokeile pakettia valitsemalla **Projekti > Hallitse paketteja...**. Säilytä projekti [kopioimalla se levyllesi tai pushaamalla se](#where-your-files-are).

### Jos opettelet C#:a {#learn-csharp}

Voit kirjoittaa ja suorittaa ensimmäisen ohjelmasi määrittämättä tietokonetta sitä varten. Et tarvitse Visual Studiota, Visual Studio Codea, .NET SDK:ta etkä tiliä: avaa sivu, tee **Console App** ja paina Ctrl+F5. Täydennys, virhemerkinnät ja keskeytyskohtia tukeva virheenkorjain ovat käytössä heti. Tästä on apua myös tietokoneella, johon et saa asentaa ohjelmia, jos siinä on Chrome tai Edge.

Myös Visual Studio Codessa on verkkoversio, mutta se on tehty lukemiseen ja muokkaamiseen. Sen [dokumentaatio](https://code.visualstudio.com/docs/setup/vscode-web) kertoo, että terminaali ja virheenkorjain eivät ole siellä käytettävissä, ja suosittelee koodin suorittamiseen työpöytäsovellusta, GitHub Codespacesia tai tunnelia toiseen tietokoneeseen. OpenDevelop koostaa, suorittaa ja tekee virheenkorjauksen ohjelmallesi itse sivulla, ilman tietokonetta sen takana.

Ennen kuin aloitat, tiedä tämä: ensimmäinen käynti on [suuri lataus](#what-you-need), ja ohjelmasi ovat vain tässä selaimessa, kunnes [tallennat ne muualle](#where-your-files-are).

## Kokeile esimerkkiä {#try-a-sample}

1. Valitse **Tiedosto > Avaa > Projekti/ratkaisu**. Ikkuna alkaa kansiosta `samples`.
2. Avaa `Menu` ja valitse `Menu.csproj`. OpenDevelop kysyy, luotatko kansioon; valitse **Luota kansioon**.
3. Paina Ctrl+F5. Ohjelma koostetaan ja suoritetaan **Terminaali**-paneelissa, jossa se kysyy nimeäsi.
4. Tee sille virheenkorjaus asettamalla keskeytyskohta tiedostoon `Program.cs` ja painamalla F5. Katso [Virheenkorjaus](debugging.md).

Muut esimerkit ovat `FSharp`, `VisualBasic` ja `Mouse`.

## Avaa GitHubin säilö {#open-a-repository}

### IDE:stä {#from-the-ide}

1. Valitse **Tiedosto > Avaa GitHub-säilö** tai Aloitussivun painike.
2. [Kirjaudu sisään](#github-sign-in). Ikkuna luettelee sitten säilösi.
3. Valitse jokin tai kirjoita kenttään **Säilö** `owner/name` tai github.comin osoite. Voit valita toisen haaran.
4. Valitse **Kloonaa**. OpenDevelop kloonaa säilön alimoduuleineen ja avaa sen.

### Osoitteella {#by-an-address}

Kirjoita säilön omistaja ja nimi osoitteen `https://ide.opendevelop.net/open/` perään:

```text
https://ide.opendevelop.net/open/<owner>/<repository>
https://ide.opendevelop.net/open/<owner>/<repository>/tree/<branch>
```

1. Avaa osoite Chromessa tai Edgessä. IDE:n latautuessa sivu pyytää sinua kirjautumaan GitHubiin. Valitse **Kirjaudu sisään** ja salli sovellus **OpenDevelop Web** avautuvassa ikkunassa. Katso [Kirjaudu GitHubiin](#github-sign-in).
2. Säilö kloonataan alimoduuleineen, ja sivu näyttää edistymisen. **Peruuta** pysäyttää sen.
3. OpenDevelop kysyy, luotatko kansioon. Sitten se avaa ratkaisun. Jos sellaista ei ole, se avaa projektin tai README-tiedoston.

Klooni on selaimessa kohdassa `/home/repos/<owner>/<repository>`. Jos avaat saman osoitteen uudelleen, OpenDevelop avaa kyseisen kloonin muutoksineen eikä lataa sitä uudelleen. Hae uudet commitit komennolla `git pull`.

### Linkitä omaan säilöösi {#link-to-your-repository}

Kun README-tiedostossasi on tällainen osoite, muut voivat avata projektisi asentamatta mitään. Kopioi tämä rivi ja lisää siihen säilösi omistaja ja nimi:

```markdown
[Open in OpenDevelop](https://ide.opendevelop.net/open/<owner>/<repository>)
```

- Kävijät tarvitsevat Chromen tai Edgen tietokoneella ja heidän on kirjauduttava GitHubiin, myös julkisen säilön kohdalla. Mainitse se linkin vieressä.
- Avaa linkki ensin itse ja koosta projekti siellä. [Kaikki projektit eivät toimi](#project-types).

## Käytä Gitiä {#git}

[Git-muutokset ja Git Workbench](git.md) toimivat kuten työpöytäversiossa: lisää indeksiin, tee commit, vertaa tiedostoja ja katso historiaa siellä. Voit myös kirjoittaa `git`-komentoja **Terminaali**-paneeliin. Se on [itse Git](https://github.com/lextudio/web-git), versio 2.98, sivulla. Ennen ensimmäistä committia kerro Gitille, kuka olet, ja käytä nimeä ja osoitetta, jotka commiteissa halutaan näkyvän:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Sitten säilön kansiossa:

```bash
git status
git add .
git commit -m "Describe the change"
git push
```

Haarat, `merge`, `rebase`, `stash`, `tag`, `submodule` ja `--depth`-kloonaukset toimivat myös. Se, mikä tarvitsee toisen ohjelman, ei toimi: koukut, SSH, Git LFS, sivutin ja editori. Anna siis commitin viesti valitsimella `-m`.

Kun sekä sinä että joku muu olette tehneet commiteja, `git pull` kysyy, miten ne yhdistetään. Käytä `git pull --rebase` tai `git pull --no-rebase`.

Käytä Gitiä uudessa projektissa kirjoittamalla sen kansiossa `git init`. Uusissa projekteissa ei ole `.gitignore`-tiedostoa, joten tee sellainen riveillä `bin/`, `obj/` ja `.od/` ennen ensimmäistä `git add .` -komentoa.

- Vain github.comin säilöt toimivat, HTTPS:n kautta. GitHubin SSH-osoitetta käytetään HTTPS-osoitteena.
- [Tietokoneesi kansiossa](#open-a-folder-of-your-computer) ei ole Gitiä, koska sen `.git` jää sivun ulkopuolelle. Käytä siellä tietokoneesi Gitiä.
- Koko säilön on mahduttava selaimen muistiin, ja yksi push voi olla enintään noin 100 Mt.
- Säilö, joka avautuu, ei silti välttämättä koostu. Uno Platform -projektissa pakettien palauttamisen muisti loppui.

### Kirjaudu GitHubiin {#github-sign-in}

Kaikki GitHubiin menevä vaatii kirjautumisen: kloonaaminen, myös julkisen säilön, `git pull` ja `git push`. Sivu pyytää sitä tarvittaessa, ja kirjaudut GitHubin omalla sivulla. Voit myös kirjautua itse: valitse **Kirjaudu sisään** valikkorivin oikeasta päästä. Taulukko näyttää, mikä toimii ilman kirjautumista ja kirjautuneena. Sen jälkeen siinä ovat kuvasi ja nimesi sekä valikko käyttöoikeuden hallintaan ja uloskirjautumiseen.

**OpenDevelop Web** on GitHub-sovellus, eikä sivusto säilytä tiliä eikä salasanaa. Kirjautuminen on vain sivun muistissa. Se päättyy, kun suljet tai lataat sivun uudelleen, ja viimeistään kahdeksan tunnin kuluttua.

| Mitä haluat tehdä | Mitä tarvitset |
|---|---|
| Kloonata julkisen säilön | Kirjautumisen |
| Kloonata yksityisen säilön | Kirjautumisen ja sovelluksen asennettuna kyseiselle säilölle |
| Pushata | Kirjautumisen, sovelluksen asennettuna kyseiselle säilölle ja oikeuden kirjoittaa siihen |

Kun sovellusta ei ole asennettu säilölle, valitse **Hallitse säilöjen käyttöoikeuksia** nimesi alapuolisesta valikosta. Myös `git`-virheviestissä on osoite. GitHub antaa sinun valita, mitä säilöjä sovellus saa käyttää. Jos haluat muuttaa jonkun muun säilöä, tee siitä ensin haarauma (fork) GitHubissa ja avaa haaraumasi.

Et tarvitse kirjautumista uusiin projekteihin, tietokoneesi kansioihin, commiteihin etkä muokkaamiseen, koostamiseen, suorittamiseen ja virheenkorjaukseen.

Kehittäjät testasivat toiminnot **Kirjaudu sisään** ja **Avaa GitHub-säilö** ohjelmalla, joka korvaa GitHubin, eivät vielä itse GitHubilla.

## Mitkä projektit toimivat {#project-types}

**Tiedosto > Uusi > Ratkaisu** tarjoaa kaikki tämän taulukon tyypit paitsi kaksi viimeistä. Uusi konsoliohjelma tai kirjasto on .NET 11:lle ja uusi WPF-ohjelma .NET 10:lle, ellet valitse toista **Framework**-arvoa. Molemmat lajit toimivat.

| Projekti | Muokkaus | Koostaminen | Suunnittelu | Suorittaminen | Virheenkorjaus |
|---|---|---|---|---|---|
| **Console App** C#:lla, Visual Basicilla tai F#:lla | Kyllä | Kyllä | | Kyllä, **Terminaali**-paneelissa | Kyllä |
| **Class Library** C#:lla, Visual Basicilla tai F#:lla | Kyllä | Kyllä | | Sitä käyttävästä ohjelmasta | Sitä käyttävästä konsoliohjelmasta |
| **OpenAvalon WPF Application** C#:lla tai Visual Basicilla | Kyllä | Kyllä | Kyllä | Kyllä, [omassa välilehdessään](#run-a-wpf-program) | [Kyllä](#debug-a-wpf-program) |
| **OpenAvalon WPF Application** F#:lla | Kyllä | Kyllä | Ei kokeiltu | Kyllä, [omassa välilehdessään](#run-a-wpf-program) | [Kyllä](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** C#:lla tai Visual Basicilla | Kyllä | Kyllä | [Kyllä](#design-a-form) | Kyllä, [omassa välilehdessään](#run-a-wpf-program) | [Kyllä](#debug-a-wpf-program) |
| **OpenAvalon Windows Forms App** F#:lla | Kyllä | Kyllä | Ei, kirjoita lomake koodina | Kyllä, [omassa välilehdessään](#run-a-wpf-program) | [Kyllä](#debug-a-wpf-program) |
| Testiprojektit (xUnit, NUnit, MSTest) | Kyllä | Kyllä | | Ei | Ei |
| ASP.NET Core ja Node.js | Tekstinä | Ei | | Ei | Ei |

Voit avata kahden viimeisen tyypin olemassa olevia projekteja, mutta niiden suorittamiseen käytä [työpöytäversiota](installation.md).

## Suunnittele Windows Forms -lomake {#design-a-form}

Uusi Windows Forms -projekti avaa lomakkeensa [suunnittelijassa](designers.md#windows-forms-programs) lähdekoodi sen alla. Vedä ohjausobjekteja **Työkalupakki**-paneelista lomakkeelle, muuta niitä **Ominaisuudet**-paneelissa ja kirjoita painikkeen napsautuskäsittelijä kaksoisnapsauttamalla sitä.

- **Koosta uusi projekti kerran.** Siihen asti lomakkeen alla oleva rivi voi sanoa, että tyyppiä `System.ComponentModel.Container` ei löytynyt. Koonti poistaa sen.
- Myös oman projektisi ohjausobjektit näkyvät lomakkeessa koonnin jälkeen.

## Suorita WPF- tai Windows Forms -ohjelma {#run-a-wpf-program}

Paina Ctrl+F5 tai valitse **Virheenkorjaus > Suorita ilman virheenkorjausta**. Ohjelma avautuu selaimen uudessa välilehdessä.

- Jos välilehti ei avaudu, selain on estänyt sen. Napsauta linkkiä **Show** ohjelman nimen kanssa, joka näkyy silloin IDE:n sivulla.
- Ohjelman kaikki ikkunat ovat tuossa yhdessä välilehdessä. Ohjelma päättyy, kun suljet sen viimeisen ikkunan tai välilehden.
- Ohjelman muuttamat tiedostot palaavat IDE:hen, kun se päättyy näin. Jos pysäytät sen IDE:stä, muutokset häviävät.
- Taustalla oleva välilehti seisoo paikallaan, joten ohjelma, jolle et tee virheenkorjausta, odottaa sillä aikaa, kun katsot IDE:tä.
- Ikkunat piirtää sivun oma OpenAvalon-versio, ei projektisi nimeämä versio.
- Windows Formsin kohdalla välilehti on näyttö: jokaisella lomakkeella on siinä otsikkorivi, ja voit siirtää, muuttaa kokoa, suurentaa ja pienentää lomaketta siellä mutta et siirtää sitä sen ulkopuolelle. Vetäminen ja pudottaminen toimii ohjelman sisällä, ei muista ikkunoista tai muihin ikkunoihin.

### Tee virheenkorjaus WPF- tai Windows Forms -ohjelmalle {#debug-a-wpf-program}

Paina F5. Ohjelma avautuu omaan selainikkunaansa, jotta voit sijoittaa sen IDE:n viereen. Keskeytyskohdat, paikalliset muuttujat ja askellus toimivat kuten konsoliohjelmassa, eikä ohjelman ikkuna ota syötettä, kun ohjelma on pysäytetty. Shift+F5 lopettaa ohjelman ja sulkee sen ikkunan.

**Virheenkorjaus > Keskeytä** pysäyttää tällaisen ohjelman vain, kun sen ikkunassa tapahtuu jotakin, esimerkiksi kun napsautat painiketta.

WPF:n F#-projektissa XAML:n virhe näkyy vain koonnin tulosteessa. **Virheluettelo**-paneeli sanoo vain, että koonti epäonnistui.

## Avaa tietokoneesi kansio {#open-a-folder-of-your-computer}

1. Valitse **Tiedosto > Avaa > Projekti/ratkaisu** ja sitten **Open a folder of this computer...**. Voit myös pudottaa kansion sivulle.
2. Selain kysyy, saako sivu nähdä ja muuttaa tiedostoja. Salli se.
3. Kansio on nyt kohdassa `/folders` omalla nimellään. Avaa projektisi siellä.

Tallentamasi menee levyllesi, ja muiden ohjelmien sinne tekemät muutokset tulevat sivulle. Jos tiedosto muuttui molemmilla puolilla, OpenDevelop kysyy, kumpi säilytetään. Jos poistat yli kymmenen tiedostoa, se kysyy ennen niiden poistamista levyltä.

- `bin`-, `obj`-, `.git`- ja `node_modules`-kansioita ei vaihdeta. Siksi tällaisessa kansiossa [ei ole Gitiä](#git).
- Kansiossa voi olla enintään 20 000 tiedostoa ja 1 Gt. Yli 100 Mt:n tiedostot jätetään pois.
- Seuraavalla käynnillä selain voi kysyä luvan uudelleen.

## Missä tiedostosi ovat {#where-your-files-are}

| Tiedostot | Missä | Milloin ne häviävät |
|---|---|---|
| Avaamasi tietokoneesi kansio | Levylläsi | Kuten minkä tahansa muun ohjelman kanssa |
| Kaikki muu: uudet projektit, säilöjen kloonit, paketit, asetukset | Tässä selaimessa, tällä tietokoneella, tätä osoitetta varten | Kun poistat selaimen tiedot sivustolta `ide.opendevelop.net` tai suljet yksityisen ikkunan |

**Sivuston tietojen tyhjentäminen poistaa projektisi ja kloonisi kaikkine committeineen, joita et pushannut.** Mitään ei säilytetä meidän palvelimellamme, joten kukaan ei voi palauttaa niitä, eikä toinen selain tai tietokone näytä niitä. Pushaa commitisi komennolla `git push` tai kopioi projekti levyllesi ajoissa. Siirrä projekti selaimesta levyllesi avaamalla tietokoneesi kansio ja kopioimalla projekti **Terminaali**-paneelissa, esimerkiksi komennolla `cp -r "/home/OpenDevelop Projects/HelloWorld" /folders/Projects`.

Käytä yhtä välilehteä. Toinen ilmoittaa, että OpenDevelop on avoinna toisessa välilehdessä, eikä säilytä muutoksiasi.

## Mikä toimii {#what-works}

- Muokkaa C#- ja Visual Basic -koodia täydennyksellä ja virhemerkinnöillä. F#:ssa on vain värit.
- Koosta, suorita ja tee virheenkorjaus C#-, Visual Basic- ja F#-konsoliohjelmille ehdollisilla keskeytyskohdilla, askelluksella, kutsupinolla, muuttujilla ja poikkeuksilla.
- Suunnittele [OpenAvalonia](../ui-framework/use-openavalon.md) käyttävien projektien WPF-ikkunoita ja [suorita ja tee virheenkorjaus näille ohjelmille](#run-a-wpf-program) C#:lla, Visual Basicilla ja F#:lla. Suunnittelijaa ei kokeiltu F#-projekteilla.
- [Suunnittele Windows Forms -lomakkeita](#design-a-form) C#:lla ja Visual Basicilla ja [suorita ja tee virheenkorjaus ohjelmille](#run-a-wpf-program) C#:lla, Visual Basicilla ja F#:lla OpenAvalonia käyttävissä projekteissa.
- [Kloonaa GitHubin säilö](#open-a-repository) ja [käytä Gitiä](#git) IDE:ssä ja **Terminaali**-paneelissa.
- Palauta NuGet-paketteja nuget.orgista. Toinen pakettilähde toimii vain, jos se antaa verkkosivujen lukea sitä (CORS).
- Tutki kokoonpanoja [takaisinkääntäjällä](assemblies.md). Saat koodin napsauttamalla kokoonpanon **Lähde**-kansiota hiiren kakkospainikkeella ja valitsemalla **Lataa lähdekoodi (.zip)**. Tiedostossa ovat kaikki C#-tiedostot mutta ei projektitiedostoa eikä resursseja, joten sitä ei voi koostaa sellaisenaan.
- Käytä **Terminaali**-paneelia pienellä komentojoukolla, johon kuuluvat `dotnet build` ja `dotnet run`. Näet muut kirjoittamalla `help`.

## Mitä työpöytäversiossa on ja tässä ei {#what-does-not-work}

- **Ohjelmasi:** ASP.NET Core -ohjelmat eivät toimi. Ohjelma ei voi käynnistää muita eikä avata verkkopistokkeita. `dotnet publish` puuttuu: julkaise ohjelma työpöytäversiolla. Projektittomat C#-tiedostot eivät toimi.
- **Virheenkorjain:** ei Hot Reloadia, ei liittymistä, ei muistivedoksia, ei komentoa **Set Next Statement**, ei lambdoja tarkkailulausekkeissa eikä askellusta koodiin, jolla ei ole symboleja, kuten itse .NETiin.
- **Testit:** **Yksikkötestit**-paneeli ei suorita niitä.
- **Git:** ainoa palvelin on [GitHub](#git), eikä koukkuja, SSH:ta tai Git LFS:ää ole.
- **Työkalut:** ei Keskustelua, C# ja F# Interactivea, Android- ja iOS-työkaluja eikä muiden kielten kielipalvelimia. Apuohjelmia ei voi asentaa.
- **SDK:** sivulla on yksi .NET 11 SDK. Toista ei voi valita.

## Projektitiedostot, jotka pyytävät järjestelmää {#msbuild}

Projektissa voi olla ehtoja käyttöjärjestelmälle ja vaiheita, jotka käynnistävät muita ohjelmia. Verkkoversiossa MSBuild näkee tämän:

| Lauseke | Arvo |
|---|---|
| `$(OS)` | `Unix` |
| `$([MSBuild]::IsOSPlatform('Browser'))` | `True` |
| `$([MSBuild]::IsOSPlatform('Windows'))`, myös `'Linux'` tai `'OSX'` | `False` |
| `$([MSBuild]::IsOsUnixLike())` | `False` |

Hakemistoerotin on `/`. Älä luota tässä `$(NETCoreSdkRuntimeIdentifier)`-ominaisuuteen: sen arvo ei kerro selaimesta mitään ja voi muuttua.

Siksi ehto, kuten `'$(OS)' != 'Windows_NT'`, on tosi, mutta komentotulkkia tai järjestelmäkomentoa ei ole. `Exec`-tehtävä tai muu tehtävä, joka käynnistää ohjelman, kuten Gitin tai npm:n, epäonnistuu virheeseen MSB6003, joka sanoo, ettei `sh`:ta voitu suorittaa. Asetuksella `ContinueOnError="true"` se on varoitus, ja koonti jatkuu.

Jätä tällainen vaihe pois vain verkkoversiossa kysymällä selainta:

```xml
<Target Name="AfterBuildStep" AfterTargets="Build" Condition="!$([MSBuild]::IsOSPlatform('Browser'))">
  <Exec Command="git rev-parse HEAD" />
</Target>
```

Työpöydällä vaihe suoritetaan kuten ennenkin. Tarkistin yllä olevat arvot, tämän ehdon ja virheen julkisella sivustolla 26. joulukuuta 2026 .NET SDK 11.0.101:llä, ja ehdon myös macOS:ssä, jossa vaihe suoritetaan.

## Suorita vain koodia, johon luotat {#only-run-code-that-you-trust}

Ohjelma saa vain avoimen ratkaisun tiedostot. Mutta se toimii samassa osoitteessa kuin IDE, ja siinä oleva koodi, joka käyttää selaimen omia toimintoja, voi lukea ja muuttaa kaikkea, mitä selain säilyttää tätä osoitetta varten: muita projektejasi siellä ja asetuksia. Katso siis jonkun toisen projektia ennen kuin suoritat sen, kuten tekisit työpöydällä. Katso [Miksi OpenDevelop kysyy, luotatko kansioon](workspace-trust.md).

## Jos se pysähtyy {#if-it-stops}

- Kun OpenDevelop pysähtyy virheen takia, sivu käynnistyy itsestään uudelleen. Jos niin käy kahdesti kolmen minuutin sisällä, se tarjoaa **Start again** ja **Start with nothing open**.
- Tallennetut tiedostot säilyvät. Myös teksti, jota et ollut tallentanut, palaa, myös välilehden sulkemisen jälkeen. Teksti, jota ei voitu palauttaa, on kansiossa `/home/unsaved-`, jonka nimessä on aika.
- Kun sivustosta on uusi versio, sivu kertoo sen. **Load it now** säilyttää tiedostosi.

## Käytä omaa palvelinta {#use-your-own-server}

Voit [laittaa verkkoversion omalle palvelimellesi](web-server.md), esimerkiksi päättääksesi itse, milloin se muuttuu.

## Lisenssit ja tietosuoja {#licenses-and-privacy}

Katso kaiken sivun lähettämän [lisenssit](https://ide.opendevelop.net/licenses/). Gitillä on oma lisenssinsä, GPL 2, ja myös [sen lähdekoodi on julkinen](https://github.com/lextudio/web-git). Katso myös [tietosuojasivu](../privacy.md#opendevelop-in-the-browser).

## Mitä kokeiltiin {#what-was-tried}

23. joulukuuta 2026 kokeilin kehitysversiota Chromessa macOS:ssä: esimerkkiä, koostamista, suorittamista ja keskeytyskohtia kolmella kielellä, tietokoneen kansiota, takaisinkääntäjää, paketin päivitystä, tallennettuja tiedostoja uudelleenlatauksen jälkeen ja toista välilehteä. 26. joulukuuta 2026 kokeilin julkista sivustoa macOS:ssä Chromiumiin perustuvassa selaimessa, joka on osa toista ohjelmaa: C#-esimerkkiä keskeytyskohdalla ja askelluksella, uutta konsoliprojektia, komentoja **Terminaali**-paneelissa ja uutta C#:n WPF-projektia. Muutin sen ikkunaa XAML:ssa, näin muutoksen suunnittelijassa, suoritin ohjelman ja tein sille virheenkorjauksen keskeytyskohdalla painikkeen napsautuskäsittelijässä. Tiedostot olivat yhä siellä uudelleenlatauksen jälkeen. Selain ei pysty avaamaan tietokoneen kansioita eikä avannut ohjelman välilehteä itsestään, joten en kokeillut näitä kahta julkisella sivustolla.

Kehittäjät myös suorittivat C#:n WPF-ohjelman ja tekivät sille virheenkorjauksen julkisella sivustolla Ardiassa, toisessa Chromiumiin perustuvassa selaimessa. F#:lla he suorittivat tällaisen ohjelman ja tekivät sille virheenkorjauksen valmiilla sivustolla ennen sen julkaisemista. He eivät tehneet virheenkorjausta Visual Basicin WPF-ohjelmalle. Muu tämä sivu on peräisin verkkoversion lähdekoodista ja sen kehittäjiltä, joiden automaattiset testit kattavat myös WPF-suunnittelijan ja WPF-ohjelman suorittamisen. Edgeä, Windowsia ja Linuxia ei kokeiltu. 27. joulukuuta 2026 kokeilin seuraavaa versiota julkisella sivustolla samassa selaimessa: julkista säilöä, joka avattiin osoitteellaan, komentoja `git status`, `git log` ja `git pull`, jotka eivät silloin vaatineet kirjautumista, komentoja `dotnet build` ja `dotnet run` sekä uutta C#:n Windows Forms -projektia, joka koostui ja näytti lomakkeensa. Myöhemmin samana päivänä GitHubiin kirjautuminen otettiin käyttöön, ja näin sivun pyytävän sitä. En kirjautunut.

Saman päivän iltana kokeilin julkisella sivustolla versiota, jossa oli Windows Forms -suunnittelija ja itse Git: uutta C#:n Windows Forms -projektia ja Visual Basicin vastaavaa, painike vedettynä **Työkalupakki**-paneelista, ja Visual Basicissa sen napsautuskäsittelijää. Uudessa selaimessa olevassa säilössä kokeilin commiteja, tagia, `git stash`- ja `git rebase` -komentoja **Terminaali**-paneelissa, committia **Git-muutokset**-paneelissa ja **Git Workbenchiä**. En ole kokeillut `git push` -komentoa, alimoduuleja, lomakkeen kuvia, projektin ohjausobjekteja lomakkeessa, Windows Forms -ohjelman virheenkorjausta, takaisinkäännetyn koodin lataamista enkä täyttä kirjautumista: nämä osat noudattavat lähdekoodia ja kehittäjien testejä. He kokeilivat kirjautumista ja pushia vain simuloidulla GitHubilla.

Näyttökoot ovat peräisin kehittäjien testistä 28. joulukuuta 2026: uusi WPF-projekti kaikki paneelit avoinna julkisella sivustolla Ardiassa. Windows Forms -suunnittelijaa ja yksittäistä C#-tiedostoa ei testattu eri koossa.
