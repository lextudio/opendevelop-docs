# OpenDevelopin käyttöohje

Tämä käyttöohje on niille, jotka kirjoittavat ohjelmia OpenDevelopilla. Se kuvaa versiota 6.0.0 [tuetuissa järjestelmissä](installation.md#supported-systems) eli Windowsissa, macOS:ssä ja Ubuntussa. Muita Linux-jakeluita tuetaan parhaan kyvyn mukaan.

## Aloita tästä {#start-here}

1. [OpenDevelopin asentaminen](installation.md): lataa ja käynnistä se ja valitse .NET SDK.
2. [Ensimmäinen projektisi](first-project.md): luo, koosta ja suorita konsolisovellus.
3. [Projektit ja ratkaisut](projects.md): avaa ratkaisu, lisää tiedostoja ja viittauksia ja valitse käynnistysprojekti.

Alla olevat sivut on ryhmitelty tarpeen mukaan: opetusohjelmat opettavat tekemällä, ohjeet auttavat tehtävässä, ja viitesivuilta voi tarkistaa tietoja.

## Opetusohjelmat {#tutorials}

- [Ensimmäinen projektisi](first-project.md): luo, koosta ja suorita konsolisovellus.
- [Useita projekteja yhdessä ratkaisussa](../../manual/several-projects.md): lisää luokkakirjasto, viittaa siihen ja suorita ohjelma.
- [Opastukset](walkthroughs.md): lyhyitä oppaita C#:sta, työpöytä-, verkko- ja mobiiliohjelmista, virheenkorjauksesta, Gitistä, Keskustelusta ja apuohjelmista.

## Ohjeet {#everyday-work}

### Käyttöönotto {#setting-up-the-ide}

- [OpenDevelopin asentaminen](installation.md): lataa ja käynnistä se ja valitse .NET SDK.
- [OpenDevelop selaimessa](../../manual/web.md): käytä IDE:tä Chromessa tai Edgessä asentamatta sitä (esiversio), ja missä tiedostosi ovat.
- [Vie verkkoversio omalle palvelimellesi](../../manual/web-server.md): tarjoa se omasta osoitteestasi.
- [Fontit, värit ja teemat](../../manual/appearance.md): IDE:n teema, editorin fontti ja koodin värit.
- [Ikkunat, paneelit ja asettelut](../../manual/windows.md): näytä ja piilota paneeleja, tallenna asetteluja ja ota niitä käyttöön, ja missä asetteluja säilytetään.
- [Apuohjelmat](../../manual/addins.md): asenna, päivitä ja poista apuohjelmia Apuohjelmien hallinnassa.
- [Ylimääräiset apuohjelmat (esiversio)](../../manual/extra-addins.md): opendevelop-addins-säilön apuohjelmat.
- [HTML IntelliSense](../../manual/html-intellisense.md): asenna kielipalvelin HTML-tiedostoille.
- [Dockerfile-tiedostojen korostus ja täydennys](../../manual/dockerfile.md): väritä Dockerfile-tiedostot ja asenna niiden kielipalvelin.

### Kirjoita koodia {#write-code}

- [Projektit ja ratkaisut](projects.md): avaa ratkaisu, lisää tiedostoja ja viittauksia ja valitse käynnistysprojekti.
- [Koodin muokkaaminen](../../manual/editor.md): täydennys, siirtyminen, haku, refaktorointi ja muotoilu.
- [Kirjanmerkit](../../manual/bookmarks.md): merkitse rivejä ja siirry niiden välillä.
- [Keskustelu ja tekoälyn koodintäydennys](../../manual/chat.md): työskentele koodausagentin kanssa, jonka asennat itse.
- [Käännä .resx-tiedostoja](../../manual/translator.md): muokkaa ja tarkista käännöksiä.
- [Käännä monta tiedostoa yhdessä](../../manual/translation-projects.md): yksi luettelo ja samat termit sovelluksen kaikille tiedostoille.
- [Haku](../../manual/search.md): etsi tekstiä tiedostoista ja lue Hakutulokset-paneelia.
- [NuGet-paketit](../../manual/packages.md): lisää, poista ja palauta projektin paketteja.
- [Tekstimallit (T4)](../../manual/text-templates.md): suorita `.tt`-malleja, jotka kirjoittavat koodia tai tekstiä.
- [Visuaaliset suunnittelijat](../../manual/designers.md): XAML-tiedostojen ja lomakkeiden suunnittelunäkymä.
- [F#-projektit](../../manual/fsharp.md): mikä toimii F#:ssa, tiedostojen järjestys, komentosarjat, testit ja virheenkorjaus.
- [Visual Basic ja F# WPF:n ja Windows Formsin kanssa](../../manual/vb-fsharp-desktop.md): mallit, suunnittelija ja koonnin rajoitus.
- [C++-projektit](../../manual/cpp-projects.md): mitä Windowsiin asennetaan ja mitä virheilmoitukset tarkoittavat.

### Koosta, suorita ja testaa {#build-run-and-test}

- [Koostaminen](../../manual/building.md): koontikomennot, kokoonpanot, virheet ja paketit.
- [Virheet ja tehtävät](../../manual/problems.md): Virheluettelo- ja Tehtäväluettelo-paneelit.
- [Virheenkorjaus](debugging.md): keskeytyskohdat, askellus, muuttujat ja käynnistysprofiilit.
- [Yksikkötestaus](../../manual/unit-testing.md): etsi ja suorita testejä ja tee niille virheenkorjaus Yksikkötestit-paneelissa.
- [Verkkoprojektit](../../manual/web-projects.md): luo ja suorita ASP.NET Core -projekteja: Web API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK ja emulaattorit](../../manual/android.md): Android SDK Manager ja Laitehallinta.
- [Android-sovellukset](../../manual/android-apps.md): koosta Android-sovellus ja suorita se emulaattorissa komentoriviltä ja virheenkorjauksella.
- [iOS-sovellukset](../../manual/ios-apps.md): koosta iOS-sovellus ja suorita se simulaattorissa komentoriviltä ja virheenkorjauksella.
- [Julkaise ohjelma](../../manual/publishing.md): tee levykuva, paketti, Android-sovellus tai kansio verkkopalvelinta varten.
- [Lue kokoonpanoa ilman sen lähdekoodia](../../manual/assemblies.md): avaa .dll- tai .exe-tiedosto C#-tiedostojen vain luku -projektina.
- [Käytä OpenDevelopia ILSpyn korvaajana](../../manual/ilspy.md): haku, Analysoi, metatiedot, IL, vertailu ja PDB-tiedostot.

### Muut työkalut {#other-tools}

- [Git](../../manual/git.md): katso muuttuneita tiedostoja ja rivejä, tee commit, vertaile ja lue historiaa.
- [GitHub](../../manual/github.md): kirjaudu sisään sekä kloonaa ja avaa säilö.
- [Terminaali](../../manual/terminal.md): komentorivi IDE:n sisällä.
- [C# Interactive ja F# Interactive](../../manual/interactive.md): suorita koodia sitä mukaa kuin kirjoitat sitä, ilman projektia.
- [Google Cloud](../../manual/google-cloud.md): katso Cloud Runin palveluita ja lokeja ja ota sovelluksia käyttöön Cloud Runissa komennolla `gcloud` (apuohjelman esiversio).
- [AWS Lambda](../../manual/aws-lambda.md): katso Lambda-funktioita ja lokeja ja ota funktioita käyttöön Lambdassa komennolla `dotnet lambda` (apuohjelman esiversio).
- [Azure Functions](../../manual/azure-functions.md): luo Azure Functions -projekteja ja suorita niitä paikallisesti Core Toolsilla (apuohjelman esiversio).

### Korjaa ongelmia {#fix-problems}

- [Vianmääritys](troubleshooting.md): mitä tehdä, kun koonti, suunnittelija, testit tai editori eivät toimi.

## Viite {#reference}

- [Projektityypit ja kielet](../../manual/templates.md): Uusi projekti -ikkuna ja mikä malli sopii mihinkin työhön.
- [Pikanäppäimet](../../manual/shortcuts.md): valikoiden pikanäppäimet yhdessä paikassa.
- [Asetukset-ikkuna](../../manual/options.md): mihin kohdan Työkalut > Asetukset kutakin sivua käytetään, ja linkit sivuille, jotka selittävät ne.
- [Aloitussivu ja Ohje-valikko](start-page.md): avaa viimeaikaisia ratkaisuja uudelleen, Verkko-valikon linkit ja Tietoja-ikkuna.

## Taustatietoa {#explanation}

- [.NET-suoritusympäristö ja .NET SDK](../../manual/dotnet-sdks.md): mikä .NET suorittaa IDE:n ja mikä koostaa projektisi.
- [Miksi OpenDevelop kysyy, luotatko kansioon](../../manual/workspace-trust.md): mitä Rajoitettu tila estää ja miksi.
- [Miten koodi saa värinsä](../../manual/coloring.md): kielioppi, kielipalvelu ja kummankin asetukset.

## Kirjoita sivu {#write-a-page}

Jos sivu puuttuu tai siinä on virhe, katso [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Avun saaminen {#getting-help}

Kysymykset, ideat ja virheilmoitukset ovat kaikki tervetulleita [GitHub-issueina](https://github.com/lextudio/OpenDevelop/issues). Kerro, mitä versiota käytät (katso **Ohje > Tietoja ohjelmasta**) ja mikä käyttöjärjestelmä sinulla on.

## Merkintätavat {#conventions}

**Koosta > Koosta ratkaisu** tarkoittaa: avaa **Koosta**-valikko ja valitse **Koosta ratkaisu**. **Työkalut > Asetukset** avaa asetusikkunan; sen jälkeen tulevat nimet ovat ikkunan luokka ja sivu.

Pikanäppäimet on kirjoitettu Windowsin ja Linuxin mukaan. macOS:ssä Command toimii Ctrl-näppäimen sijasta, joten Ctrl+S on myös Command+S. macOS varaa jotkin pikanäppäimet itselleen. Voit muuttaa mitä tahansa pikanäppäintä kohdassa **Työkalut > Asetukset > Yleiset > Näppäimistö**.
