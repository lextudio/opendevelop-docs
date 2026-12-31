# Projektit ja ratkaisut

**Ratkaisu** kokoaa yhteen kuuluvat projektit, ja **projekti** koostaa yhden ohjelman tai kirjaston. **Projektit**-paneeli näyttää molemmat puuna: ratkaisun, sen projektit sekä kunkin projektin tiedostot ja riippuvuudet. Jos paneeli ei ole näkyvissä, avaa se **Näytä**-valikosta.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Avaa projekti, joka sinulla jo on](walkthroughs/open-existing-project.md), [Työskentele usean projektin kanssa](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Avaa ratkaisu {#open-a-solution}

Valitse **Tiedosto > Avaa > Projekti/ratkaisu** (Ctrl+Vaihto+O) ja sitten ratkaisutiedosto (`.sln` tai `.slnx`) tai projektitiedosto. Projektitiedosto avautuu omaan ratkaisuunsa. Uuden projektin luominen kuvataan sivulla [Ensimmäinen projektisi](first-project.md).

### Kun OpenDevelop on jo avoinna {#choose-a-window}

Versiosta 6.0.1 alkaen: jos käynnistät OpenDevelopin uudelleen ja annat sille avattavia tiedostoja, esimerkiksi tiedostonhallinnasta tai komentoriviltä, se kysyy, **missä ikkunassa** ne avataan. Valitse jokin avoimista ikkunoista tai **Uusi ikkuna** ja napsauta **OK**. **Peruuta** ei avaa mitään. Ratkaisu, projekti tai kansio avautuu aina omaan ikkunaansa.

## Projektien on oltava SDK-tyylisiä {#sdk-style}

OpenDevelop tukee vain SDK-tyylisiä projekteja. Tällaisen projektin tiedosto nimeää SDK:n, yleensä ensimmäisellä rivillään:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

Vanhassa projektitiedostossa on `ToolsVersion`, se tuo itse tiedostoja, kuten `Microsoft.CSharp.targets`, ja luettelee jokaisen lähdetiedoston. Sen vieressä on usein `packages.config`. Tällaista projektia ei tueta, vaikka osa siitä näyttäisi toimivan. Muunna se ensin:

- **Työkalulla:** pyydä Visual Studiossa Windowsissa GitHub Copilotin modernisointiagenttia muuntamaan projektisi SDK-tyylisiksi. Se siirtää myös tiedoston `packages.config` sisällön pakettiviittauksiksi. Katso [SDK-tyyliin muuntaminen](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) Microsoftin dokumentaatiosta. Vanhempi .NET Upgrade Assistant on vanhentunut.
- **Käsin:** luo uusi samantyyppinen projekti ja lisää siihen lähdetiedostosi, pakettisi ja viittauksesi. Microsoft kuvaa [projektitiedoston](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

En ole kokeillut työkalua.

C++-projektit (`.vcxproj`) ovat poikkeus. Ne tarvitsevat apuohjelman ja toimivat vain Windowsissa: katso [C++-projektit](cpp-projects.md).

## Avaa kansio {#open-a-folder}

**Tiedosto > Avaa > Avaa kansio** avaa kansion, joka ei tarvitse ratkaisua. **Projektit**-paneelissa näkyy silloin kansion tiedostojen **Kansionäkymä** ilman kansiota `node_modules`, ja paneelin otsikko kertoo tämän. Paneelin **Vaihda ratkaisujen ja käytettävissä olevien näkymien välillä** -painike vaihtaa kansion ja siitä löytyneiden ratkaisujen välillä.

Kansionäkymä seuraa tiedostoja ja kansioita, joita muut ohjelmat luovat, nimeävät uudelleen tai poistavat, joten et tarvitse komentoa **Päivitä**. Tarkistin tämän macOS:ssä Apple-sirulla, en Windowsissa tai Linuxissa.

## Tiedostopohjaiset C#-sovellukset {#file-based-apps}

Yksittäinen `.cs`-tiedosto, jossa on `#:`-direktiivejä ja jonka `dotnet run` suorittaa ilman projektia, toimii IDE:ssä. Avaa tiedoston kansio ja sitten tiedosto: editori analysoi sen tällaisena ohjelmana. **Koosta > Koosta tiedostopohjainen sovellus** koostaa sen, ja **Koosta > Muunna tiedostopohjainen sovellus projektiksi** kirjoittaa projektin tiedoston vieressä olevaan kansioon ja säilyttää tiedoston.

Tiedosto ei tarvitse direktiiviä: myös `.cs`-tiedosto, jossa on ylätason lauseita tai staattinen `Main`-metodi, toimii, ellei sen kansiossa tai jossakin yläkansiossa ole C#-projektia (`.csproj` tai `.shproj`). Silloin tiedosto kuuluu kyseiseen projektiin.

| Mitä haluat tehdä | Komento |
|---|---|
| Tee tiedoston virheenkorjaus keskeytyskohtien avulla | F5 tai editorin pikavalikon **Suorita tiedostopohjainen sovellus virheenkorjaimessa** |
| Suorita se **Terminaali**-paneelissa | Ctrl+F5 (macOS:ssä Alt+F5) tai editorin pikavalikon **Suorita tiedostopohjainen sovellus** |

Nämä kaksi pikavalikon komentoa toimivat myös ilman avointa kansiota tai ratkaisun ollessa avoinna. Kun ratkaisu on avoinna, F5 käynnistää ratkaisun.

Avoimessa kansiossa F5 ja Ctrl+F5 käynnistävät aktiivisen editorin tiedoston. Jos tiedostoa ei voi suorittaa yksinään, ne etsivät kansiosta toisen ohjelman, kuten kansion ylimmän tason ainoan tällaisen `.cs`-tiedoston. Jos niitä on useita, OpenDevelop pyytää sinua avaamaan sen, jonka haluat suorittaa.

Jos haluat antaa ohjelmalle argumentteja tai ympäristömuuttujia, valitse **Virheenkorjaus > Tiedostopohjaisen sovelluksen käynnistysasetukset**. Se avaa ohjelman vieressä olevan tiedoston, esimerkiksi tiedostolle `hello.cs` tiedoston `hello.run.json`. Aseta siinä `commandLineArgs`. F5 ja Ctrl+F5 käyttävät sitä.

Kokeilin tätä pienellä ohjelmalla version 6.0.0 testiversiossa macOS:ssä Apple-sirulla: keskeytyskohta, muuttujat ja tuloste toimivat. Argumentteja kokeilin IDE:n automaation kautta. En kokeillut Windowsia enkä Linuxia.

## Node-projektit {#node-projects}

OpenDevelopissa on myös Node-projekteja (`.nodeproj`). Jos kansiossa on `package.json`, **Vaihda ratkaisujen ja käytettävissä olevien näkymien välillä** tarjoaa sellaisen luomista.

Uusi projekti latautuu macOS:ssä. En tarkistanut Windowsia enkä Linuxia.

## Lisää projektiin {#add-to-a-project}

**Projekti**-valikossa ja **Projektit**-paneelin pikavalikossa on samat **Lisää**-komennot:

| Mitä haluat tehdä | Komento |
|---|---|
| Luo projekti ratkaisuun | **Lisää > Uusi projekti** |
| Luo tiedosto, kuten luokka, mallista | **Lisää > Uusi kohde** |
| Luo tyhjä tiedosto tai kansio | **Lisää > Uusi tiedosto**, **Lisää > Uusi kansio** |
| Käytä jo olemassa olevaa tiedostoa tai kansiota | **Lisää > Lisää olemassa oleva tiedosto**, **Lisää > Lisää olemassa oleva kansio** |

Jotkin komennot näkyvät vain siellä, missä niistä on hyötyä. Esimerkiksi **Lisää > Uusi projekti** on tarjolla ratkaisulle.

Versiosta 6.0.1 alkaen **Lisää > Uusi kohde** sisältää mallit **WPF-ikkuna**, **WPF-käyttäjäohjausobjekti**, **WPF-sivu** ja **WPF-resurssisanasto** sekä **Windows-lomake** ja **Windows Forms -käyttäjäohjausobjekti** kielillä C# ja Visual Basic. Ne ovat luettelon alussa ja näkyvät vain projektissa, joka käyttää WPF:ää tai Windows Formsia (`UseWPF` tai `UseWindowsForms`). Uusi C#-tiedosto saa projektin juurinimiavaruuden, jota seuraavat kansioiden nimet.

Uusi kansio ilmestyy paneeliin heti, ja kirjoitat sen nimen sen riville samalla tavalla kuin [nimetessäsi](#rename) jotakin uudelleen.

### Pudota, kopioi ja siirrä tiedostoja {#drop-and-paste}

Voit tuoda tiedostoja projektiin hiirellä tai leikepöydän kautta:

- **Resurssienhallinnasta tai Finderista:** pudota tiedostoja tai kansioita projektin, kansion tai tiedoston päälle **Projektit**-paneelissa, tai kopioi ne ja liitä ne paneeliin. OpenDevelop kopioi ne projektiin.
- **Paneelin sisällä:** siirrä tiedosto vetämällä se toiseen kansioon. Kopioi se pitämällä Ctrl painettuna. Toiseen projektiin vetämäsi tiedosto kopioidaan.
- **Näppäimistöllä:** Ctrl+X, Ctrl+C ja Ctrl+V toimivat paneelissa.

Kun pudotat tiedoston projektin toisen tiedoston päälle, OpenDevelop kysyy, mihin se sijoitetaan. **Tiedoston alle** liittää sen kyseiseen tiedostoon, kuten `Form1.Designer.cs` kuuluu tiedostoon `Form1.cs`. **Sen kansioon** sijoittaa sen tiedoston viereen.

Samanniminen tiedosto korvataan vasta, kun se on varmistettu sinulta. Kun siirrät, nimeät uudelleen, kopioit tai poistat lomakkeen tai ikkunan, jätät sen pois projektista tai sisällytät sen siihen, sen suunnittelija- ja resurssitiedostot seuraavat mukana.

Paneeli näyttää myös projektin kaikki tiedostot, kuten Razor-sivut, tyylitiedostot ja kuvat.

Tämä osio perustuu lähdekoodiin ja julkaisutietoihin. En ole kokeillut sitä.

Paneeli seuraa tiedostoja, joita toinen ohjelma luo projektikansioon tai poistaa siitä. Voit myös napsauttaa paneelia hiiren kakkospainikkeella ja ladata puun levyltä uudelleen valitsemalla **Päivitä**.

### Määritä, miten tiedosto koostetaan {#file-properties}

Valitse tiedosto **Projektit**-paneelissa. **Ominaisuudet**-paneelissa on nämä tiedoston asetukset:

- **Koontitoiminto** kertoo, mitä koonti tekee tiedostolle, esimerkiksi `Compile`, `Content`, `Resource` tai `None`. Luettelossa ovat projektin toiminnot.
- **Kopioi tulostekansioon** kertoo, kopioidaanko tiedosto ohjelman viereen.
- **Mukautettu työkalu** ja **Mukautetun työkalun nimitila** nimeävät työkalun, joka tekee tiedostosta koodia, kuten [tekstimalleissa](text-templates.md).

Muutos kirjoitetaan projektitiedostoon heti. Tämä ei koske C++-projekteja. En ole vielä kokeillut tätä.

## Katso tiedoston tyypit ja jäsenet {#types-in-a-file}

Voit laajentaa projektin C#-tiedoston **Projektit**-paneelissa. Sen alla ovat sen tyypit ja tyypin alla sen jäsenet.

- Kaksoisnapsauta tyyppiä tai jäsentä, niin tiedosto avautuu kyseiseltä riviltä. Yksi napsautus vain valitsee sen.
- Avaa itse tiedosto kaksoisnapsauttamalla sitä, kuten ennenkin.
- Myös Enter avaa valitun tiedoston. En ole vielä kokeillut tätä näppäintä.

Luettelo seuraa editoria: kun muutat koodia, luettelo on ajan tasalla hetken kuluttua siitä, kun lopetat kirjoittamisen. Tiedostoa ei tarvitse tallentaa.

Koodi, jonka `#if` jättää pois projektin nykyisessä kokoonpanossa, ei ole luettelossa. Tiedostossa, jossa on vain ylätason lauseita, ei ole näytettäviä tyyppejä. Yhteen kuuluvat tiedostot, kuten `Form1.Designer.cs`, pysyvät päätiedostonsa alla, tyyppien yläpuolella.

Kokeilin tätä luokilla, tietueilla, luetteloinneilla ja rajapinnoilla version 6.0.0 testiversiossa macOS:ssä Apple-sirulla, IDE:n automaation kautta. OpenDevelopin kehittäjät kokeilivat sitä Windowsissa. Käännetyn kokoonpanon osalta katso [Etsi tyyppi tai jäsen](assemblies.md#find-a-type).

## Poista tiedostoja {#delete}

Napsauta tiedostoa tai kansiota **Projektit**-paneelissa hiiren kakkospainikkeella ja valitse **Poista**. Ensimmäisellä kerralla OpenDevelop kysyy myös, mihin poistetut tiedostot menevät: **Siirrä roskakoriin** tai **Poista pysyvästi**. **Peruuta** ei poista mitään, ja kysymys esitetään seuraavalla kerralla uudelleen. macOS:ssä ja Linuxissa roskakori on järjestelmän oma roskakori.

OpenDevelop muistaa vastauksesi. Voit muuttaa sitä asetuksella **Käytä roskakoria tiedostoja poistettaessa** kohdassa **Työkalut > Asetukset > Yleiset > Lataus/tallennus**. Jos roskakori ei ota tiedostoa vastaan, tiedosto pysyy paikallaan.

Kansionäkymässä **Nimeä uudelleen** ja **Poista** toimivat tiedostoille. Kansion valikossa niitä ei ole.

Delete-näppäin tekee saman valitsemillesi kohteille, myös usealle tiedostolle kerralla. Macissa se on näppäin, jossa lukee ”delete”. Kansio pysyy paneelissa, kun sen viimeinen tiedosto poistetaan.

Paneelin työkalurivin **Näytä kaikki tiedostot** näyttää myös tiedostot, jotka eivät kuulu projektiin. Jos haluat lisätä tällaisen tiedoston, napsauta sitä hiiren kakkospainikkeella ja valitse **Sisällytä projektiin**. Kokeilin painiketta ja Delete-näppäimen komentoa kansion viimeisellä tiedostolla version 6.0.0 testiversiossa macOS:ssä IDE:n automaation kautta. En kokeillut itse näppäintä, useaa tiedostoa enkä komentoa **Sisällytä projektiin**.

Kokeilin valikon komentoa **Poista** macOS:ssä Apple-sirulla, en Windowsissa tai Linuxissa.

## Poista puuttuva tiedosto projektista {#missing-files}

Projektissa voi olla mainittuna tiedosto, jota ei enää ole levyllä. Poista se projektista napsauttamalla sitä **Projektit**-paneelissa hiiren kakkospainikkeella ja valitsemalla **Poista** tai **Poista projektista**. Kokeilin komentoa **Poista** macOS:ssä.

## Viittaukset ja paketit {#references-and-packages}

**Projekti > Lisää viittaus** lisää valittuun projektiin toisen projektin tai kokoonpanon. **Projekti > Hallitse paketteja** asentaa NuGet-paketteja; katso [Koostaminen](building.md#packages).

## Käynnistysprojekti {#the-startup-project}

Suoritus ja virheenkorjaus käynnistävät **käynnistysprojektin**. Vaihda se napsauttamalla projektia hiiren kakkospainikkeella ja valitsemalla **Aseta käynnistysprojektiksi**. Jos ratkaisussa on useampi kuin yksi ohjelma, napsauta ratkaisua hiiren kakkospainikkeella ja valitse **Määritä käynnistysprojektit**.

F5 (virheenkorjaus) ja Ctrl+F5 (suoritus ilman virheenkorjainta) käynnistävät aina käynnistysprojektin riippumatta siitä, mikä **Projektit**-paneelissa on valittuna.

Windowsissa Ctrl+F5 pitää konsoliohjelman ikkunan avoinna, kunnes painat jotakin näppäintä. En ole kokeillut tätä. macOS- ja Linux-järjestelmissä ohjelma suoritetaan **Terminaali**-paneelissa, ellet poista käytöstä asetusta **Suorita konsoliohjelmat Terminaali-ikkunassa, joka ottaa vastaan niiden syötteen** kohdassa **Työkalut > Asetukset > Virheenkorjaus**.

F5 aloittaa virheenkorjauksen jokaiselle projektille, jonka asetuksena on **Käynnistä**, ei vain ensimmäiselle. **Pysäytä** lopettaa ne kaikki, ja **Käynnistä uudelleen** koostaa ja käynnistää ne kaikki uudelleen. Katso [Tee virheenkorjaus usealle ohjelmalle](debugging.md#debug-several-programs). Yhdellä suorituskerralla virheenkorjaus koskee vain yhtä verkkosivua ja yhtä Android-sovellusta; muut sivut avautuvat tavalliseen selaimeesi, ja toinen Android-sovellus suoritetaan ilman virheenkorjainta. Virheenkorjaus-tuloste nimeää sivun, jolle virheenkorjausta ei tehdä.

Kokeilin näppäintä F5 ja komentoa **Pysäytä** kahdella konsoliprojektilla macOS:ssä Apple-sirulla sekä näppäimiä F5 ja Ctrl+F5 Windowsissa, kun tiedosto tai ratkaisu oli valittuna, version 6.0.0 testiversioilla. En kokeillut komentoa **Käynnistä uudelleen**, verkkosivuja enkä Android-sovelluksia.

Saman valikon komennot **Suorita projekti** ja **Suorita projekti ilman virheenkorjausta** käynnistävät yhden projektin riippumatta siitä, mikä on käynnistysprojekti.

## Dockerfile ja Containerfile {#dockerfile-and-containerfile}

Tiedosto, jonka nimi on `Dockerfile` tai `Containerfile`, on yksi projektin tiedostoista. Muut tiedostot, joilla ei ole tunnistetta, kuten `README` ja `Makefile`, eivät ole.

`Dockerfile`, jonka kirjoitin konsoliprojektin kansioon IDE:n ulkopuolella, ilmestyi näkyviin itsestään.

## Jaetut projektit {#shared-projects}

Jaettu projekti (`.shproj`) sisältää lähdetiedostoja, jotka muut projektit kääntävät ominaan. Sillä ei ole omaa tulostetta. OpenDevelop lataa sen: se näkyy tiedostoineen **Projektit**-paneelissa, ja projekti, joka tuo sen `.projitems`-tiedoston, koostaa tiedostot. Kokeilin tätä konsoliprojektilla macOS:ssä; tiedostot oli kirjoitettu käsin, ei luotu IDE:ssä.

## Muokkaa projektitiedostoa {#edit-the-project-file}

Napsauta projektia hiiren kakkospainikkeella ja valitse **Muokkaa projektitiedostoa**, niin voit muuttaa sen `.csproj`-tiedostoa editorissa. **Projekti > Projektin asetukset** näyttää projektin asetukset ikkunassa; katso [Projektin asetukset](building.md#project-options). Valitse **Ominaisuudet**, jos haluat nähdä valitun kohteen ominaisuudet.

Kun muutat tiedostoa, jonka projekti tuo, kuten `Directory.Build.props`, `Directory.Build.targets` tai `Directory.Packages.props`, muutos tulee versiosta 6.0.1 alkaen voimaan ilman uudelleenkäynnistystä. Tämä toimii myös uudelle näiden nimiselle tiedostolle sekä Gitin tai toisen editorin tekemälle muutokselle. OpenDevelop tarkistaa nämä tiedostot, kun palaat sen ikkunaan, kun tallennat jonkin niistä ja kun IDE:ssä on suoritettu Git-komento. Ulkopuolisia muutoksia varten asetuksen **Havaitse tiedostojen ulkoiset muutokset** kohdassa **Työkalut > Asetukset > Yleiset > Lataus/tallennus** on oltava käytössä, kuten se oletuksena on.

## Etsi tiedostot levyltä {#find-the-files-on-disk}

Napsauta projektia tai tiedostoa hiiren kakkospainikkeella, niin saat nämä komennot:

- **Avaa kansio Resurssienhallinnassa** näyttää kansion tiedostonhallinnassasi. Versiosta 6.0.1 alkaen sen nimi on macOS:ssä **Avaa kansio Finderissa** ja Linuxissa **Avaa kansio tiedostonhallinnassa**.
- **Avaa tulostekansio** näyttää, mihin koonti kirjoittaa ohjelman.
- **Avaa terminaalissa** käynnistää terminaalin kyseisessä kansiossa.

Kaksi ensimmäistä komentoa käyttävät järjestelmäsi tiedostonhallintaa. En ole kokeillut niitä macOS:ssä enkä Linuxissa.

## Nimeä uudelleen {#rename}

Napsauta tiedostoa, kansiota, projektia tai ratkaisukansiota **Projektit**-paneelissa hiiren kakkospainikkeella ja valitse **Nimeä uudelleen**. F2 tekee saman valitulle kohteelle, ja voit nimetä uudelleen myös ratkaisun. Silloin myös sen asetustiedosto saa uuden nimen.

Kirjoitat uuden nimen puun riville:

- Nykyinen nimi on valittuna, tiedostosta vain ensimmäistä pistettä edeltävä osa.
- Enter ottaa uuden nimen käyttöön, samoin napsautus muualla. Esc säilyttää vanhan nimen.
- Nimi, joka ei ole mahdollinen, merkitään kirjoittaessasi, ja syy näkyy sen alla. Enter ei silloin tee mitään. Jos poistut riviltä, vanha nimi säilyy, ja tilarivi kertoo syyn.

En ole vielä kokeillut kirjoittamista riville.

Editorissa avoinna oleva tiedosto pysyy avoinna uudella nimellään, samoin kuin muutokset, joita et ole tallentanut. Jos uusi nimi on jo toisella tiedostolla, mikään ei muutu.

Vain tiedosto saa uuden nimen. Jos haluat nimetä luokan uudelleen kaikissa sitä käyttävissä tiedostoissa, katso [editori](editor.md#rename).

Nimesin version 6.0.0 testiversioilla uudelleen ratkaisun, tiedoston, avoimen tiedoston, jossa oli tallentamattomia muutoksia, ja kansion macOS:ssä Apple-sirulla, IDE:n automaation kautta. En kokeillut Linuxia.
