# Ylimääräiset apuohjelmat (esiversio)

Säilö [lextudio/opendevelop-addins](https://github.com/lextudio/opendevelop-addins) julkaisee apuohjelmia, jotka eivät kuulu OpenDevelop-pakettiin. Asenna ne **Apuohjelmien hallinnasta**, kun tarvitset niitä.

> **Vähemmän vakaita, vähemmän tukea.** Nämä apuohjelmat ovat vähemmän vakaita kuin OpenDevelopin mukana tulevat apuohjelmat. Ne saavat myös vähemmän tukea. Varaudu puuttuviin osiin, kääntämättömiin teksteihin ja ominaisuuksiin, jotka eivät toimi jokaisessa järjestelmässä. Ilmoita ongelmista [OpenDevelopin issueissa](https://github.com/lextudio/OpenDevelop/issues).

## Asenna ne {#install-them}

OpenDevelop 6.0 luottaa säilöön `lextudio/opendevelop-addins` sellaisenaan. Sen apuohjelmat näkyvät kohdassa **Saatavilla** valikon **Työkalut > Apuohjelmien hallinta** ikkunassa. Ne tulevat säilön GitHub-julkaisuista `.odaddin`-tiedostoina.

1. Avaa **Työkalut > Apuohjelmien hallinta**.
2. Valitse apuohjelma **Saatavilla**-luettelosta ja valitse **Asenna**. Vahvistusikkunaa ei näytetä.
3. Käynnistä OpenDevelop uudelleen. Apuohjelma ladataan uudelleenkäynnistyksen jälkeen.

Hallinta tarjoaa säilön uusimman julkaisun. Jos se näyttää yhä vanhempaa tai ei näytä uutta apuohjelmaa, valitse **Päivitä**: luettelo voi olla peräisin aiemmalta käynniltä.

Nykyinen julkaisu on `v6.0.2`, ja se toimii OpenDevelop 6.0.0:ssa ja uudemmissa. Se lisää yhdeksän apuohjelmaa: Python, PowerShell, Firefox-virheenkorjain, .NET MAUI -suunnittelija, Aspire, Azure Functions, AWS Lambda, Google Cloud ja Copilot CLI for Chat. Muut apuohjelmat ovat samat kuin julkaisussa `v6.0.1`. Julkaisujen [v6.0.2](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.2) ja [v6.0.1](https://github.com/lextudio/opendevelop-addins/releases/tag/v6.0.1) julkaisutiedoissa luetellaan muutokset ja tunnetut ongelmat.

Apuohjelmaa, joka ei tue järjestelmääsi, ei asenneta. macOS:ssä **C++ Binding** näyttää viestin "Cpp Binding cannot be installed here: it supports only windows, and this is macos." Myöskään **File Type Registerer** -apuohjelmaa ei asenneta macOS:ssä.

Julkaisun `v6.0.2` 29 apuohjelmaa ovat yhteensä noin 330 Mt:n lataus. Siitä Uno- ja WinUI-suunnittelija on 117 Mt, .NET MAUI -suunnittelija 87 Mt ja Stride Game Studio 70 Mt.

## Apuohjelmat {#the-addins}

Asensin 14 julkaisun `v6.0.1` apuohjelmaa OpenDevelop 6.0.1:een macOS:ssä (Apple-siru): kaikki paitsi Profiloijan, Koodin kattavuuden, Säiliöiden hallinnan, File Type Registererin, Stride Game Studion ja C++ Bindingin. Kaikki latautuivat. Kun viimeisessä sarakkeessa mainitaan `v6.0.1`, näin sen siinä julkaisussa. Muut tiedot ovat peräisin aiemmista testikoonneista ja julkaisuehdokkaista, macOS:ssä, jos muuta järjestelmää ei mainita. Windowsissa kehittäjät asensivat kolme julkaisun `v6.0.0-rc12` apuohjelmaa Apuohjelmien hallinnalla version 6.0.0 myöhäisessä testiversiossa: C++ Bindingin, Reportingin ja Workflow Designerin. Kaikki kolme latautuivat. Muiden hieman vanhemmat koonnit latautuivat siellä myös. Ubuntussa kehittäjät asensivat Workflow Designerin ja Code Coveragen Apuohjelmien hallinnalla: Workflow Designeria käytettiin, mukaan lukien sen valintaikkunat kelluvan ikkunan päällä, ja Code Coverage vain latautui.

| Apuohjelma | Mitä se tekee | Mistä se löytyy | Mitä havaittiin |
|---|---|---|---|
| [Python](python.md) | Koodin täydennys, suorittaminen, virheenkorjaus ja testit Pythonille | Avaa `.py`-tiedosto | Värit ja viesti ty:stä |
| [PowerShell](powershell.md) | Skriptien täydennys, suorittaminen ja virheenkorjaus | Avaa `.ps1`-tiedosto | Täydennys toimii |
| [Firefox-virheenkorjain](web-projects.md#debug-in-firefox) | Korjaa sivujen virheitä Firefoxissa | Tyypin `firefox` `launch.json`-kokoonpano | Tarjotaan kansiolle |
| [.NET MAUI -suunnittelija](maui-designer.md) | Suunnittelee MAUI-sivuja | Avaa MAUI:n `.xaml`-tiedosto | Toimii, puutteita on |
| [Copilot CLI for Chat](chat.md#github-copilot) | Lisää GitHub Copilotin Keskusteluun | **Näytä > Keskustelu** | Näkyy agenttina luettelossa |
| HTTP Client | Lähettää pyyntöjä `.http`-tiedostoista | **Työkalut > HTTP Client** | Toimii |
| Resurssieditori | Muokkaa `.resx`-tiedostoja | Avaa `.resx`-tiedosto | Toimii |
| Regular Expressions Toolkit | Testaa säännöllisiä lausekkeita | **Työkalut > Regular Expressions Toolkit** | Toimii |
| [Hex Editor](#hex-editor) | Näyttää binääritiedostot heksamuodossa | **Avaa sovelluksessa...** tiedoston kohdalla **Projektit**-paneelissa | Toimii |
| [Workflow Designer](#workflow-designer-and-mewui-designer) | Suunnittelee Windows Workflow Foundationin (CoreWF) aktiviteetteja | Avaa työnkulun `.xaml`-tiedosto | Toimii |
| MewUI Designer | Suunnittelee Aprillz.MewUI-ikkunoita | Avaa `.mxaml`-tiedosto | Toimii |
| [GTK Designer](#gtk-designer) | Suunnittelee ikkunoita GTK 4:lle | Avaa GTK 4:n `.ui`-tiedosto | Toimii Windowsissa; `v6.0.1` myös macOS:ssä |
| [Uno- ja WinUI-suunnittelija](#uno-and-winui-designer) | Suunnittelee XAMLia Uno Platformille ja WinUI:lle | Avaa tällaisen projektin `.xaml`-tiedosto | Uusi julkaisussa `v6.0.1` |
| Luokkakaavio | Piirtää projektin tyypit | **Luokkakaavio** projektin pikavalikossa | Toimii, puutteita on |
| Profiloija | Tallentaa suoritin- ja muistinvarausprofiileja | **Analyysi > Profiloija** | Toimii, puutteita on |
| Koodin kattavuus | Näyttää, minkä koodin testit suorittivat | **Analyysi > Testi > Suorita kaikki testit ja mittaa koodin kattavuus** | Toimii, puutteita on |
| Säiliöiden hallinta | Luettelee säiliöt ja näköistiedostot | **Näytä > Säilöt** | Osittain |
| [Google Cloud](google-cloud.md) | Näyttää `gcloud`-työkalun, Cloud Run -palvelut ja lokit sekä ottaa sovelluksia käyttöön Cloud Runissa | **Työkalut > Google Cloud...** | Avautuu |
| [AWS Lambda](aws-lambda.md) | Näyttää `aws`-työkalun, Lambda-funktiot ja lokit sekä ottaa funktioita käyttöön Lambdassa | **Työkalut > AWS Lambda...** | Avautuu |
| [Azure Functions](azure-functions.md) | Luo ja suorittaa Azure Functions -projekteja paikallisesti | **Työkalut > Azure Functions...** | Avautuu |
| [Aspire](aspire.md) | Luo Aspire-sovelluksia, suorittaa AppHostin ja liittää virheenkorjaimen | **Työkalut > Aspire...** | Toimii, puutteita on |
| Tietokantaselain | Selaa tietokantayhteyksiä | **Näytä > Tietokantaselain** | Paneeli avautuu |
| Code Quality | Näyttää kokoonpanojen riippuvuusmatriiseja | **Analyysi > Analysoi koodin laatu** | Avautuu |
| Icon Editor | Muokkaa `.ico`-tiedostoja | Avaa `.ico`-tiedosto | Toimii Windowsissa; `v6.0.1` näyttää kuvakkeen myös macOS:ssä |
| AddIn Scout | Selaa ladattua AddIn-puuta | **Työkalut > AddIn Scout** | Toimii julkaisussa `v6.0.1` |
| File Type Registerer | Rekisteröi OpenDevelopin tiedostotyypit | **Työkalut > Asetukset > Yleiset > Tiedostomuotojen liitokset** | Vain Windows |
| [Reporting](#report-designer) | Suunnittelee raportteja | Avaa `.srd`-tiedosto | Toimii Windowsissa, puutteita on; `v6.0.1` avaa sellaisen macOS:ssä |
| [Stride Game Studio](#stride-game-studio) | Isännöi Striden resurssi- ja näkymäeditoreita | Avaa Stride-pelin `.sdpkg`-tiedosto | Toimii, puutteita on |
| [C++ Binding](cpp-projects.md) | Avaa ja koostaa C++-projekteja | Avaa `.vcxproj`-tiedosto | Toimii Windowsissa, puutteita on. Vain Windows |

Julkaisun `v6.0.2` yhdeksän uutta apuohjelmaa kehittäjät asensivat kaikki Apuohjelmien hallinnalla OpenDevelop 6.0.2:een Ubuntussa (ARM64). Kaikki näkyivät luettelossa ja latautuivat. Viimeinen sarake kertoo, mitä siellä havaittiin. Apuohjelmien sivuilla kerrotaan lisää.

## Apuohjelmakohtaiset huomiot {#notes-per-addin}

### HTTP Client {#http-client}

`.http`-tiedostot saavat syntaksivärityksen. Vie kohdistin pyynnön kohdalle ja valitse **Työkalut > HTTP Client > Send HTTP Request** tai sama komento hiiren kakkospainikkeen valikosta. Vastaus avautuu uuteen asiakirjaan tilariveineen, otsakkeineen ja runkoineen.

Kaikki tämän apuohjelman komennot ovat valikossa **Työkalut > HTTP Client**.

Tämä toimii hyvin ASP.NET Core -projektin kanssa. Malli `webapi` luo tiedoston `Api.http`, jossa on pyyntö `GET {{Api_HostAddress}}/weatherforecast/`:

1. Suorita projekti komennolla **Suorita projekti ilman virheenkorjausta**. Tuloste-ikkuna näyttää osoitteen, esimerkiksi `Now listening on: http://localhost:5104`. Tiedoston `Api.http` alussa olevalla `@Api_HostAddress`-muuttujalla on sama osoite.
2. Vie kohdistin `GET`-riville ja lähetä se. Vastaus näyttää `HTTP/1.1 200 OK` -rivin ja sääennusteen JSON-muodossa.

Vastausasiakirja avautuu muuttumattomana, joten **Tallenna kaikki** ja koonnit eivät pyydä tallentamaan sitä.

Epäonnistunut pyyntö näyttää virheikkunan, jossa on syy, esimerkiksi "Request failed: Connection refused (127.0.0.1:18766)". Sulje se valitsemalla **Jatka**.

### Resurssieditori {#resource-editor}

Se näyttää jokaisen resurssin **Nimi**-, **Tyyppi**-, **Sisältö**- ja **Kommentti**-tiedot sekä **Suodatin**-ruudun.

### Hex Editor {#hex-editor}

Binääritiedosto avautuu tekstieditoriin. Jos haluat nähdä sen heksamuodossa, napsauta sitä hiiren kakkospainikkeella **Projektit**-paneelissa, valitse **Avaa sovelluksessa...** ja sitten **Hex editor**.

Heksaeditori näyttää siirtymän, tavut ja tekstin, 16 tavua riviä kohden, sarakeotsikoin `0`–`F`. Kun editori on kapea, vaakavierityspalkki siirtää tavuja ja tekstiä, ja siirtymäsarake pysyy paikallaan.

Tekstisarake näyttää yhden merkin kutakin tavua kohden: tulostettavat ASCII-merkit sellaisinaan ja pisteen muille tavuille.

Valitse tavuja vetämällä niiden yli kummassa tahansa sarakkeessa. Valinta korostetaan kyseisessä sarakkeessa ja kehystetään toisessa. Tavun napsauttaminen vie kohdistimen sille, ja pisteviivaruutu merkitsee saman tavun toisessa sarakkeessa. Molemmat toimivat, kun näkymää on vieritetty. Tavujen kopioimista ei kokeiltu.

### Workflow Designer ja MewUI Designer {#workflow-designer-and-mewui-designer}

Molemmat avautuvat niin, että **Suunnittelu**-näkymä ja lähdenäkymä ovat vierekkäin ja mukana on työkalupakki.

- **Workflow Designer:** Luo työnkulku jostakin sen mallista tai avaa `.xaml`-tiedosto, jossa on työnkulku. Konsoliprojektissa julkaisun `v6.0.1` työkalupakki luettelee 43 aktiviteettia, ja tilarivi kertoo työnkulun aktiviteettien määrän.
- **MewUI Designer:** esikatselu piirtää ikkunan.

Julkaisulla `v6.0.1` macOS:ssä lisäsin mallista työnkulun konsoliprojektiin, lisäsin **WriteLine**-aktiviteetin ja suoritin sen loppuun. Avasin myös `.mxaml`-tiedoston.

**Etsi vika työnkulusta.** Valitse aktiviteetti ja valitse suunnittelunäkymän yläpuolelta painike **Keskeytyskohta** (Ctrl+E, B) ja sitten **Suorita**. Viereiset painikkeet jatkavat:

| Painike | Mitä se tekee | Näppäimet |
|---|---|---|
| **Jatka** | Suorittaa seuraavaan keskeytyskohtaan | Ctrl+E, D |
| **Step** | Siirtyy seuraavaan aktiviteettiin, myös sisäiseen | Ctrl+E, S |
| **Askella yli** | Siirtyy saman tason seuraavaan aktiviteettiin ja suorittaa sisäiset pysähtymättä | |
| **Askella ulos** | Suorittaa, kunnes tätä ympäröivästä aktiviteetista poistutaan | |

Keskeytyskohta pysäyttää suorituksen ennen kuin sen aktiviteetti suoritetaan, ja se pysyy aktiviteetissa, kun muutat työnkulkua. Myös vuokaavion kytkemättömät vaiheet näytetään. Kehittäjät kokeilivat keskeytyskohtaa ja **Askella yli** -komentoa julkaisulla `v6.0.0-rc12` Windowsissa. Muut painikkeet ja tämän kappaleen muu sisältö perustuvat julkaisutiedotteeseen ja lähdekoodiin.

Suunnittelunäkymä näyttää aktiviteetin, johon suoritus pysähtyy.

Työnkulun suorittava moottori on peräisin Andrei Oroksen [Rehosted Workflow Designerista](/fi/openavalon/showcase#rehosted-workflow-designer).

### GTK Designer {#gtk-designer}

Se lisää **Suunnittelu**-välilehden GTK 4:lle tehtyihin `.ui`-tiedostoihin. GTK 3:n tiedostot avautuvat vain tekstieditorissa. GTK 4:n on oltava asennettuna tietokoneellesi.

Suunnittelijassa uudelleen nimeämäsi olio saa uuden nimen myös koodissa, ja **Kumoa** peruuttaa molemmat. Kehittäjät avasivat ikkunan suunnittelijalla Windowsissa. En ole kokeillut sitä.

Kun vedät ohjausobjektia laatikon sisällä, viiva näyttää, mihin se sijoittuu. Tämä vaatii OpenDevelop 6.0.1:n.

### Uno- ja WinUI-suunnittelija {#uno-and-winui-designer}

Se on XAML-suunnittelija Uno Platform -projekteille Windowsissa, macOS:ssä ja Linuxissa sekä WinUI-projekteille Windowsissa, ja siinä on Hot Reload. Koosta projekti ennen kuin avaat sen XAMLin. WinUI-projektin esikatselu on aina vaalea. Pidä kohdassa **Työkalut > Asetukset** Surface-isäntä, joka on oletus: Microsoft WinUI -isäntä ei kuulu apuohjelmaan. Asensin tämän apuohjelman, mutta en avannut sillä projektia.

### Raporttisuunnittelija {#report-designer}

Apuohjelma **Reporting** suunnittelee raportteja, jotka ovat `.srd`-tiedostoja. Luo tyhjä raportti valitsemalla **Tiedosto > Uusi > Tiedosto** ja hakemalla `report`. Raportilla on kolme välilehteä: suunnittelu, sen XML välilehdellä **XmlView** ja esikatselu välilehdellä **WpfPreview**.

Työskentelet hiirellä:

- **Lisää kohde:** vedä se **Työkalupakki**-paneelista osioon tai valitse se sieltä ja piirrä se. Tarjolla ovat `Label`, `DataField`, `Line`, `Rectangle`, `Circle`, `GroupHeader`, `DataRow` ja `Image`.
- **Muuta sitä:** siirrä se, myös toiseen osioon, tai vedä sen kahvoista. Valitse useita kohteita piirtämällä niiden ympärille kehys. **Ominaisuudet**-paneeli näyttää niiden yhteiset ominaisuudet.
- **Lisää komentoja:** napsauta kohdetta hiiren kakkospainikkeella saadaksesi komennot **Leikkaa**, **Kopioi**, **Liitä**, **Poista** ja **Näytä koodi**. Osion tyhjässä kohdassa on vain **Liitä**. Itse osioita ei voi poistaa.

SharpDevelop 4:n raportti säilyttää tallennettaessa sen, mitä tämä suunnittelija ei tunne.

**Ryhmiä ja lajittelua** muokataan **Ominaisuudet**-kohdassa tai valintaikkunassa. Esikatselu näyttää mallirivejä, ei tietokantasi tietoja, ja se vie PDF-muotoon.

Mikä ei ehkä toimi odotetulla tavalla:

- `sum()` sivun alatunnisteessa laskee yhteen raportin kaikki rivit, ei sivun rivejä, kuten SharpDevelop 4:ssä.
- Kohteen, jossa on yli 200 merkin teksti, poistaminen voi epäonnistua.
- **Tiedosto > Avaa** näppäimillään, Ctrl+O, ei tee mitään, kun suunnittelunäkymässä on kohdistus. Napsauta ensin toista paneelia.

Julkaisulla `v6.0.1` macOS:ssä avasin mallista tehdyn raportin suunnittelijassa. En muokannut sitä.

Kehittäjät kokeilivat muuta Windowsissa omilla OpenDevelopin ja apuohjelman koonneillaan. Julkaisulla `v6.0.0-rc12` he siirsivät kohdetta, tallensivat raportin ja avasivat hiiren kakkospainikkeen valikon. Luettelon kaksi viimeistä kohtaa havaittiin kyseisellä julkaisulla.

### Stride Game Studio {#stride-game-studio}

OpenDevelopin kehittäjät avasivat näkymiä julkaisulla `v6.0.0-rc9` macOS:ssä. Vain yksi Stride-peli voi olla avoinna kerrallaan.

Vanhemmalla Striden versiolla tehty peli tarvitsee päivityksen, esimerkiksi versiosta 4.3 versioon 4.4. OpenDevelop kysyy ensin ja luettelee muutokset:

- **Ohita** ei muuta mitään. Peli ei avaudu.
- **Upgrade** muuttaa projektin ja avaa pelin. Alkuperäinen projektitiedosto säilytetään pelin vieressä kansiossa `.stride-backup-`, jonka nimessä on aika.

Päivitys voi rikkoa resursseja, joten tee pelistä ensin commit tai kopio. Käynnistä OpenDevelop uudelleen komennon **Ohita** jälkeen: julkaisussa `v6.0.0-rc9` mikään Stride-peli ei sitä ennen avaudu, vaikka viesti sanoo, että voit sulkea tiedoston ja avata sen uudelleen.

Kokeilin molempia vastauksia pienellä resurssittomalla pelillä OpenDevelop 6.0.0:n testiversiolla macOS:ssä Apple-sirulla.

### Luokkakaavio {#class-diagram}

Valitse **Luokkakaavio** projektin pikavalikosta **Projektit**-paneelissa. Se luo tiedoston `<project>.cd` ja piirtää projektin tyypit. Tilarivi laskee tyypit ja niiden suhteet.

Ominaisuuksia, jotka `record` määrittelee ensisijaisessa konstruktorissaan, ei näytetä. Vain tietueen rungossa olevat ominaisuudet näkyvät.

### Profiloija {#profiler}

**Analyysi > Profiloija > Profiloi nykyinen projekti (suoritin)** käynnistää käynnistysprojektin ja näyttää pienen ikkunan, "Collecting samples...". Käytä ohjelmaa ja valitse sitten **Pysäytä ja näytä raportti**. Raportti avautuu tiedostona `cpu.nettrace`, jossa on aikajana ja **Kutsupuu**. Sen tiedostot säilytetään ratkaisun kansiossa `.od/profiling`.

ASP.NET Core -projektissa suurin osa kutsupuusta oli `dotnet run` -prosessia (`Microsoft.DotNet.Cli...`), ei verkkosovellusta. Profiloijaa ei kokeiltu konsoli- tai työpöytäprojektilla.

### Koodin kattavuus {#code-coverage}

**Analyysi > Testi > Suorita kaikki testit ja mittaa koodin kattavuus** koostaa testit, suorittaa ne AltCoverilla ja avaa **Koodin kattavuus** -paneelin.

Mallista `xunit` tehdyssä xUnit-projektissa paneeli luetteli testikehyksen kokoonpanot (`xunit.core`, `Microsoft.TestPlatform...`) eikä ilmoittanut mitään niiden koodia käydyksi. Mallissa ei ole testattavaa projektia. Erillisen testattavan projektin kattavuutta ei kokeiltu.

### Säiliöiden hallinta {#container-manager}

**Säilöt**-paneeli löysi Applen `container`-komentorivityökalun ja näytti sen version ja lukumäärän, esimerkiksi "1 containers (1 running), 8 images". Itse luettelo pysyi tyhjänä. **Työkalut > Container Manager...** -komentoa ei kokeiltu.

Apuohjelma värittää myös Dockerfile-tiedostot. Katso [Dockerfile-tiedostojen korostus ja täydennys](dockerfile.md).

**Tee .NET-projektin virheenkorjaus säiliössä.** En ole kokeillut tätä. Projektin kohteena on oltava .NET 10 tai uudempi.

- Projektin pikavalikon **Add Container Launch Profile** kirjoittaa käynnistysprofiilin, jossa on `"commandName": "Docker"`. Tällä profiililla F5 tekee projektille virheenkorjauksen uudessa Linux-säiliössä, ja Ctrl+F5 suorittaa sen siellä. Säiliö poistetaan, kun ohjelma päättyy.
- Säiliöluettelon **Attach Debugger** liittää virheenkorjaimen käynnissä olevassa säiliössä olevaan .NET-ohjelmaan.
- C#:n [Hot Reload](debugging.md#change-code-while-it-runs) toimii säiliössä. F5:n kanssa se ei tarvitse mitään lisää. **Attach Debugger** -komennolla säiliön on täytynyt käynnistyä asetuksella `-e DOTNET_MODIFIABLE_ASSEMBLIES=debug`, ja siinä on oltava sama koonti kuin projektin tulostekansiossa. Jos näin ei ole, **Virheenkorjaus**-tulosteessa on rivi, joka alkaa "No Hot Reload:" ja kertoo syyn, ja voit tehdä virheenkorjausta ilman sitä.
- Heti projektin avaamisen jälkeen sen viittauksia ladataan vielä. OpenDevelop voi silloin pyytää sinua ottamaan muutoksen käyttöön uudelleen hetken kuluttua.

Hot Reload -toimintoa testattiin .NET 10 -konsolisovelluksella Applen `container`-työkalussa macOS:ssä Apple-sirulla. Verkkoprojekteja, Dockeria, Podmania, Windowsia ja Linuxia ei testattu.

### Tietokantaselain {#database-explorer-and-chat}

Paneeli näyttää **Lisää yhteys...** ja **Tietokannat**-solmun. Kehittäjät loivat yhteyden SQLiteen Linuxissa ja macOS:ssä. Minä en ole kokeillut yhtään.

[Keskustelu](chat.md) on osa OpenDevelopia eikä erikseen asennettava apuohjelma.

### Code Quality {#code-quality}

Se avaa **Code Quality Analyzerin**, jossa on **Riippuvuusmatriisi**-välilehti, painikkeet **Add Assembly** ja **Lisää nykyisen projektin kokoonpano** sekä teksti "Please select an assembly". Kokoonpanon lataamista ei kokeiltu.

### Regular Expressions Toolkit {#regular-expressions-toolkit}

Se avautuu asiakirjavälilehdelle. Kirjoita lauseke kenttään **Regex** ja tekstiä alla olevaan ruutuun ja valitse sitten **Etsi**. Osumat luetellaan tietoineen **Arvo**, **indeksi**, **Loppu**, **Pituus** ja **Ryhmät**. Vain **Etsi**-toimintoa kokeiltiin.

### AddIn Scout {#addin-scout}

Välilehti avautuu niin, että vasemmalla on apuohjelmien ja niiden polkujen luettelo ja oikealla tiedot.

### Icon Editor {#addins-that-did-not-work}

Se näyttää kuvakkeen kuvat kaikissa kooissa ja värisyvyyksillä. Kehittäjät kokeilivat sitä Windowsissa, ja minä avasin kuvakkeen julkaisulla `v6.0.1` macOS:ssä.

### StyleCop-säännöt {#stylecop}

Source Analysis -apuohjelmaa, joka tarkisti koodia StyleCopilla, ei enää julkaista. Jos sinulla on se, poista se **Apuohjelmien hallinnassa**. Sitä ei tarvita: [lisää NuGet-paketti](packages.md#add-a-package) `StyleCop.Analyzers` C#-projektiisi. Koostaessasi kääntäjä ilmoittaa säännöt varoituksina, joilla on numeroita, kuten SA1300. Kokeilin paketin versiota 1.2.0-beta.556 pienellä konsoliprojektilla macOS:ssä ja `dotnet build` -komennolla, en IDE:ssä.

## Poista apuohjelma {#remove-an-addin}

Valitse se **Asennetut**-luettelosta, valitse **Poista asennus** tai **Poista käytöstä** ja käynnistä sitten uudelleen. Katso [Apuohjelmat](addins.md).
