# OpenDevelopin käyttöohje

Tämä käyttöohje on niille, jotka kirjoittavat ohjelmia OpenDevelopilla. Se kuvaa versiota 6.0.2 [tuetuissa järjestelmissä](installation.md#supported-systems) eli Windowsissa, macOS:ssä ja Ubuntussa. Muita Linux-jakeluita tuetaan parhaan kyvyn mukaan.

## Aloita tästä {#start-here}

1. [OpenDevelopin asentaminen](installation.md): lataa ja käynnistä se ja valitse .NET SDK.
2. [Ensimmäinen projektisi](first-project.md): luo, koosta ja suorita konsolisovellus.
3. [Projektit ja ratkaisut](projects.md): avaa ratkaisu, lisää tiedostoja ja viittauksia ja valitse käynnistysprojekti.

Alla olevat sivut on ryhmitelty tarpeen mukaan: opetusohjelmat opettavat tekemällä, ohjeet auttavat tehtävässä, ja viitesivuilta voi tarkistaa tietoja.

## Opetusohjelmat {#tutorials}

- [Ensimmäinen projektisi](first-project.md): luo, koosta ja suorita konsolisovellus.
- [Useita projekteja yhdessä ratkaisussa](several-projects.md): lisää luokkakirjasto, viittaa siihen ja suorita ohjelma.
- [Opastukset](walkthroughs.md): lyhyitä oppaita C#:sta, työpöytä-, verkko- ja mobiiliohjelmista, virheenkorjauksesta, Gitistä, Keskustelusta ja apuohjelmista.

## Ohjeet {#everyday-work}

### Käyttöönotto {#setting-up-the-ide}

- [OpenDevelopin asentaminen](installation.md): lataa ja käynnistä se ja valitse .NET SDK.
- [OpenDevelop selaimessa](web.md): käytä IDE:tä Chromessa tai Edgessä asentamatta sitä (esiversio), ja missä tiedostosi ovat.
- [Vie verkkoversio omalle palvelimellesi](web-server.md): tarjoa se omasta osoitteestasi.
- [Fontit, värit ja teemat](appearance.md): IDE:n teema, editorin fontti ja koodin värit.
- [Ikkunat, paneelit ja asettelut](windows.md): näytä ja piilota paneeleja, tallenna asetteluja ja ota niitä käyttöön, ja missä asetteluja säilytetään.
- [Apuohjelmat](addins.md): asenna, päivitä ja poista apuohjelmia Apuohjelmien hallinnassa.
- [Ylimääräiset apuohjelmat (esiversio)](extra-addins.md): opendevelop-addins-säilön apuohjelmat.
- [HTML IntelliSense](html-intellisense.md): asenna kielipalvelin HTML-tiedostoille.
- [Dockerfile-tiedostojen korostus ja täydennys](dockerfile.md): väritä Dockerfile-tiedostot ja asenna niiden kielipalvelin.

### Kirjoita koodia {#write-code}

- [Projektit ja ratkaisut](projects.md): avaa ratkaisu, lisää tiedostoja ja viittauksia ja valitse käynnistysprojekti.
- [Koodin muokkaaminen](editor.md): täydennys, siirtyminen, haku, refaktorointi ja muotoilu.
- [Kirjanmerkit](bookmarks.md): merkitse rivejä ja siirry niiden välillä.
- [Keskustelu ja tekoälyn koodintäydennys](chat.md): työskentele koodausagentin kanssa, jonka asennat itse.
- [Käännä .resx-tiedostoja](translator.md): muokkaa ja tarkista käännöksiä.
- [Käännä monta tiedostoa yhdessä](translation-projects.md): yksi luettelo ja samat termit sovelluksen kaikille tiedostoille.
- [Haku](search.md): etsi tekstiä tiedostoista ja lue Hakutulokset-paneelia.
- [NuGet-paketit](packages.md): lisää, poista ja palauta projektin paketteja.
- [Tekstimallit (T4)](text-templates.md): suorita `.tt`-malleja, jotka kirjoittavat koodia tai tekstiä.
- [Visuaaliset suunnittelijat](designers.md): XAML-tiedostojen ja lomakkeiden suunnittelunäkymä.
- [F#-projektit](fsharp.md): mikä toimii F#:ssa, tiedostojen järjestys, komentosarjat, testit ja virheenkorjaus.
- [Visual Basic ja F# WPF:n ja Windows Formsin kanssa](vb-fsharp-desktop.md): mallit, suunnittelija ja koonnin rajoitus.
- [C++-projektit](cpp-projects.md): mitä Windowsiin asennetaan ja mitä virheilmoitukset tarkoittavat.
- [Python](python.md): koodin täydennys, suorittaminen, virheenkorjaus ja testit Pythonille (apuohjelman esiversio).
- [PowerShell](powershell.md): kirjoita, suorita ja korjaa skriptien ja Pester-testien virheitä (apuohjelman esiversio).
- [.NET MAUI -suunnittelija](maui-designer.md): suunnittele MAUI-sivuja macOS:ssä, Windowsissa ja Linuxissa (apuohjelman esiversio).

### Koosta, suorita ja testaa {#build-run-and-test}

- [Koostaminen](building.md): koontikomennot, kokoonpanot, virheet ja paketit.
- [Virheet ja tehtävät](problems.md): Virheluettelo- ja Tehtäväluettelo-paneelit.
- [Virheenkorjaus](debugging.md): keskeytyskohdat, askellus, muuttujat ja käynnistysprofiilit.
- [Yksikkötestaus](unit-testing.md): etsi ja suorita testejä ja tee niille virheenkorjaus Yksikkötestit-paneelissa.
- [Verkkoprojektit](web-projects.md): luo ja suorita ASP.NET Core -projekteja: Web API, Razor Pages, MVC, Blazor, gRPC.
- [Android SDK ja emulaattorit](android.md): Android SDK Manager ja Laitehallinta.
- [Android-sovellukset](android-apps.md): koosta Android-sovellus ja suorita se emulaattorissa komentoriviltä ja virheenkorjauksella.
- [iOS-sovellukset](ios-apps.md): koosta iOS-sovellus ja suorita se simulaattorissa komentoriviltä ja virheenkorjauksella.
- [Julkaise ohjelma](publishing.md): tee levykuva, paketti, Android-sovellus tai kansio verkkopalvelinta varten.
- [Lue kokoonpanoa ilman sen lähdekoodia](assemblies.md): avaa .dll- tai .exe-tiedosto C#-tiedostojen vain luku -projektina.
- [Käytä OpenDevelopia ILSpyn korvaajana](ilspy.md): haku, Analysoi, metatiedot, IL, vertailu ja PDB-tiedostot.

### Muut työkalut {#other-tools}

- [Git](git.md): katso muuttuneita tiedostoja ja rivejä, tee commit, vertaile ja lue historiaa.
- [GitHub](github.md): kirjaudu sisään sekä kloonaa ja avaa säilö.
- [Terminaali](terminal.md): komentorivi IDE:n sisällä.
- [C# Interactive ja F# Interactive](interactive.md): suorita koodia sitä mukaa kuin kirjoitat sitä, ilman projektia.
- [Google Cloud](google-cloud.md): katso Cloud Runin palveluita ja lokeja ja ota sovelluksia käyttöön Cloud Runissa komennolla `gcloud` (apuohjelman esiversio).
- [AWS Lambda](aws-lambda.md): katso Lambda-funktioita ja lokeja ja ota funktioita käyttöön Lambdassa komennolla `dotnet lambda` (apuohjelman esiversio).
- [Azure Functions](azure-functions.md): luo Azure Functions -projekteja ja suorita niitä paikallisesti Core Toolsilla (apuohjelman esiversio).

### Korjaa ongelmia {#fix-problems}

- [Vianmääritys](troubleshooting.md): mitä tehdä, kun koonti, suunnittelija, testit tai editori eivät toimi.

## Viite {#reference}

- [Projektityypit ja kielet](templates.md): Uusi projekti -ikkuna ja mikä malli sopii mihinkin työhön.
- [Pikanäppäimet](shortcuts.md): valikoiden pikanäppäimet yhdessä paikassa.
- [Asetukset-ikkuna](options.md): mihin kohdan Työkalut > Asetukset kutakin sivua käytetään, ja linkit sivuille, jotka selittävät ne.
- [Aloitussivu ja Ohje-valikko](start-page.md): avaa viimeaikaisia ratkaisuja uudelleen, Verkko-valikon linkit ja Tietoja-ikkuna.

## Taustatietoa {#explanation}

- [.NET-suoritusympäristö ja .NET SDK](dotnet-sdks.md): mikä .NET suorittaa IDE:n ja mikä koostaa projektisi.
- [Miksi OpenDevelop kysyy, luotatko kansioon](workspace-trust.md): mitä Rajoitettu tila estää ja miksi.
- [Miten koodi saa värinsä](coloring.md): kielioppi, kielipalvelu ja kummankin asetukset.

## Kirjoita sivu {#write-a-page}

Jos sivu puuttuu tai siinä on virhe, katso [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Avun saaminen {#getting-help}

Kysymykset, ideat ja virheilmoitukset ovat kaikki tervetulleita [GitHub-issueina](https://github.com/lextudio/OpenDevelop/issues). Kerro, mitä versiota käytät (katso **Ohje > Tietoja ohjelmasta**) ja mikä käyttöjärjestelmä sinulla on.

## Merkintätavat {#conventions}

**Koosta > Koosta ratkaisu** tarkoittaa: avaa **Koosta**-valikko ja valitse **Koosta ratkaisu**. **Työkalut > Asetukset** avaa asetusikkunan; sen jälkeen tulevat nimet ovat ikkunan luokka ja sivu.

Pikanäppäimet on kirjoitettu Windowsin ja Linuxin mukaan. macOS:ssä Command toimii Ctrl-näppäimen sijasta, joten Ctrl+S on myös Command+S. macOS varaa jotkin pikanäppäimet itselleen, joten muutamalla komennolla on siellä toinen näppäin: **Suorita ilman virheenkorjausta** on Alt+F5. Voit muuttaa mitä tahansa pikanäppäintä kohdassa **Työkalut > Asetukset > Yleiset > Näppäimistö**.

Versiosta 6.0.1 alkaen näppäimet ovat Visual Studion näppäimet, ellet valitse toista [näppäinkaaviota](shortcuts.md).
