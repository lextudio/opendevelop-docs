# Projektityypit ja kielet

**Tiedosto > Uusi > Ratkaisu** avaa Uusi projekti -ikkunan. Sen mallit tulevat .NET SDK:sta, joka on valittu kohdassa **Työkalut > Asetukset > Yleiset > .NET SDK**, joten luettelo on sama, jonka `dotnet new list` näyttää kyseiselle SDK:lle. Myös mallit, jotka lisäät komennolla `dotnet new install`, näkyvät siinä.

Ikkunassa on kaksi vaihetta: ensin valitset mallin, sitten nimeät projektin ja määrität sen. Tämä sivu kuvaa OpenDevelop 6.0:n ikkunaa macOS:ssä. Vanhemmissa versioissa oli yksi sivu.

## Vaihe 1: valitse malli {#step-1-choose-a-template}

![Uusi projekti -ikkunan ensimmäinen vaihe, haku rajattuna Console Appiin](../../manual/images/new-project.png)

Jokainen malli luetellaan kuvakkeineen, kuvauksineen ja rivillä, jossa ovat sen kielet ja tunnisteet, kuten `C# · F# · VB · Common · Console`. Luettelon alla oleva rivi kertoo, montako mallia näytetään.

- **Hakuruutu.** Kirjoita osa nimestä, lyhyestä nimestä, kuvauksesta tai tunnisteesta, kuten `console` tai `blazor`. Ruutu näyttää pikanäppäimen Ctrl+E, jota en kokeillut. Haulla `console` rivillä luki "1 of 238 template(s) match." Kun IDE toimii toisella kielellä, SDK:n malleilla on nimet tällä kielellä, jos SDK:ssa on ne. Ruutu ei silloin löydä englanninkielistä nimeä mutta löytää yhä lyhyen nimen, kuten `console`, `classlib`, `xunit` tai `webapi`.
- **Vasen reuna.** **Projektityyppi** rajaa luettelon yhteen ryhmään: **Konsoli**, **Työpöytä**, **Verkko**, **Mobiili**, **Kirjasto**, **Testi**, **Pilvi ja palvelut**, **AI** tai **Muut**. **Alusta** rajaa sen malleihin, jotka ovat alustoille **Windows**, **macOS**, **Linux**, **Android**, **iOS**, **Mac Catalyst**, **Browser** tai **Tizen**. **Kaikki projektityypit** näyttää kaiken; tällä sivulla käytetyssä koonnissa kohtia oli 55. Kun olet luonut projektin, ylhäällä oleva **Viimeisimmät**-kohta luettelee käyttämäsi mallit. Ikkuna muistaa myös viimeksi valitsemasi ryhmän.
- **Kieliruutu.** Hakukentän vieressä oleva ruutu suodattaa kielen mukaan. Aluksi siinä on **Kaikki kielet**. En voinut tarkistaa, mitä vaihtoehtoja se tarjoaa, koska testityökalu ei pysty lukemaan sen avointa luetteloa.

Valitse malli ja valitse **Seuraava**.

## Vaihe 2: määritä projekti {#step-2-set-up-the-project}

![Uusi projekti -ikkunan toinen vaihe Console Appille](../../manual/images/new-project-configure.png)

Otsikko nimeää mallin ja sen kielen, esimerkiksi "Määritä uusi projekti: Console App (C#)".

1. Anna **Project name** ja tarkista **Sijainti**, varsinkin ensimmäisellä kerralla. **Solution name** seuraa projektin nimeä, ellet muuta sitä. Alarivi **Create in** näyttää luotavan kansion.
2. Jätä **Luo ratkaisulle kansio** valituksi, jotta ratkaisutiedosto sijoitetaan omaan kansioonsa.
3. **Kieli** näyttää mallin kielen ja .NET-version, kuten `C# (.NET 10)`.
4. Aseta tarvittaessa **Template options**. Ne ovat itse mallin asetuksia. Esimerkiksi Console App tarjoaa asetukset **Framework**, **Target framework override**, **Language version**, **Skip restore**, **Do not use top-level statements** ja **Enable native AOT publish**. **Additional template options (advanced)** ottaa muut asetukset sellaisina kuin kirjoittaisit ne komennon `dotnet new` perään.
5. Valitse **Luo**. Tyhjällä projektin nimellä painike ei ole käytettävissä. **Takaisin** palaa ensimmäiseen vaiheeseen.

Kun valitsin **Luo**, OpenDevelop kirjoitti tiedoston `HelloWorld.slnx` ja projektikansion. Ennen ratkaisun avaamista se kysyi, luotanko kansioon; katso [Ensimmäinen projektisi](first-project.md#open-a-project-you-already-have).

## Muut kuin .NET-projektit {#folder-projects}

Versiosta 6.0.1 alkaen Uusi projekti voi luoda myös projektin, jota ratkaisu ei voi sisältää, esimerkiksi Lazarus-projektin. OpenDevelopissa itsessään ei ole tällaista mallia; se tulee laajennuksesta, tai olet lisännyt sen komennolla `dotnet new install`.

Tällaisen mallin kohdalla OpenDevelop ei kirjoita ratkaisua ja piilottaa ratkaisun kentät. Uusi projekti avataan kansiona, kuten kohdassa [Avaa kansio](projects.md#open-a-folder). Pidä **Luo projektille kansio** valittuna, niin projekti sijoitetaan omannimiseensä kansioon; muuten tiedostot menevät suoraan valittuun sijaintiin. Näitä malleja ei näytetä, kun lisäät projektin avoimeen ratkaisuun.

Jos kirjoitat tällaisen mallin, anna sille tunniste `"opens": "folder"` sen `template.json`-tiedostossa.

## Mikä malli mihinkin työhön {#which-template-for-which-job}

| Haluat | Etsi |
|---|---|
| Komentoriviohjelman | **Console App** |
| Kirjaston koodin jakamiseen | **Class Library** |
| Windowsin työpöytäsovelluksen | **WPF Application** tai **Windows Forms App**; katso [Käyttöliittymäkehykset](../ui-framework/README.md) |
| WPF-sovelluksen Windowsille, macOS:lle ja Linuxille | **WPF Application (OpenAvalon)**. Kokeiltiin macOS:ssä: se koostuu, käynnistyy F5:llä ja avautuu suunnittelijassa |
| Verkkosivuston tai -palvelun | **ASP.NET Core** -mallit, **Blazor Web App**, **Web API**, **Worker Service** |
| Testejä | **xUnit**-, **MSTest**- tai **NUnit**-testiprojektit; katso [Yksikkötestaus](unit-testing.md) |
| Puhelin- tai monialustasovelluksen | **.NET MAUI**, **Avalonia**, **Uno Platform** |

Versiosta 6.0.1 alkaen Microsoftin WPF:n ja Windows Formsin mallit ovat macOS:ssä ja Linuxissa luettelon viimeisinä, niissä on merkintä **Vain Windows**, ja ne nimeävät OpenAvalon-mallin, joka toimii kaikkialla. Kun luot siellä tällaisen projektin, OpenDevelop kysyy, lisätäänkö `EnableWindowsTargeting`, jonka projekti tarvitsee koostuakseen Windowsin ulkopuolella. **Peruuta** palaa ikkunaan.

WPF:n ja Windows Formsin suunnittelijat kuvataan sivulla [Visuaaliset suunnittelijat](designers.md).
