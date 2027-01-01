# Vianmääritys

Etsi oire ja seuraa linkkiä. Jokainen kohta kuvaa jotakin, mitä OpenDevelopissa tapahtuu sen nykyisessä versiossa.

## Koonti ei käynnisty tai epäonnistuu heti {#the-build-does-not-start-or-it-fails-at-once}

- **Ratkaisu on rajoitetussa tilassa.** Ratkaisua, johon OpenDevelop ei luota, voi lukea ja muokata, mutta sitä ei voi koostaa, suorittaa eikä testata, eikä sille voi tehdä virheenkorjausta. Luota sen kansioon valitsemalla **Työkalut > Työtilan luottamus**. Katso [Ensimmäinen projektisi](first-project.md#open-a-project-you-already-have).
- **Projekti tarvitsee uudemman .NETin.** Koonti käyttää SDK:ta, joka on valittu kohdassa **Työkalut > Asetukset > Yleiset > .NET SDK**. Jos projektin kohteena on .NET-versio, jota tämä SDK ei tue, valitse toinen SDK tai lisää kansiossa oleva SDK valitsemalla **Lisää mukautettu polku**. Katso [OpenDevelopin asentaminen](installation.md#choose-the-net-sdk) ja [Koostaminen](building.md).
- **Projektitiedosto on vanhanmallinen.** OpenDevelop tukee vain SDK-tyylisiä projekteja. Katso, [miten tunnistat ja muunnat vanhan projektin](projects.md#sdk-style).

## Koonti pysähtyy virheeseen MSB3086 ja al.exe {#al-exe}

Windowsissa [Visual Studion MSBuildilla](installation.md#build-tools) projekti, jossa on toisen kielen resursseja, kuten `Strings.de.resx`, voi pysähtyä virheeseen `MSB3086: Task could not find al.exe`. Työkalu `al.exe` kuuluu .NET Framework SDK -työkaluihin. Sama tapahtuu MSBuildilla OpenDevelopin ulkopuolella. Tee jompikumpi seuraavista:

- Asenna .NET Framework SDK -työkalut Visual Studio Installerilla.
- Lisää tämä projektitiedostoon. Silloin .NET SDK kirjoittaa nämä tiedostot itse, ilman `al.exe`:ä:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## Ensimmäinen koonti kestää kauan {#the-first-build-takes-a-long-time}

Projektin ensimmäinen koonti lataa sen NuGet-paketit, mikä voi kestää muutaman minuutin. OpenAvalonia käyttävä projekti lataa myös sen. Myöhemmät koonnit ovat nopeita. Katso [Koostaminen](building.md#packages).

## Editori merkitsee virheitä, joita koonnissa ei ole {#the-editor-marks-errors-that-the-build-does-not-have}

Ennen ensimmäistä koontia editori voi merkitä tyyppejä ja muita nimiä, joita se ei vielä löydä. Koonti lataa paketit ja luo puuttuvan koodin, ja sitten merkinnät katoavat. Koosta ratkaisu. Katso [Ensimmäinen OpenAvalon-ohjelmasi](../ui-framework/first-program.md).

## Suunnittelunäkymä on tyhjä tai ilmoittaa, ettei se voi piirtää {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Ohjelmasta, jota ei ole koskaan koostettu, ei ole mitään näytettävää.** Koosta ratkaisu ensin. Katso [Visuaaliset suunnittelijat](designers.md).
- **Microsoftin WPF:ää käyttävää ohjelmaa ei voi piirtää macOS:ssä ja Linuxissa.** Suunnittelunäkymä kertoo siitä. Vaihda projekti käyttämään OpenAvalonia. Katso [WPF- tai Windows Forms -ohjelman siirtäminen](../ui-framework/migrating.md).
- **Projekti käyttää uudempaa OpenAvalonia kuin IDE.** Suunnittelunäkymä pyytää silloin päivittämään OpenDevelopin. Ohjelman koonti ja suoritus toimivat edelleen. Katso [Päivitykset](installation.md#updates).
- **Windows-lomakkeessa näkyy ruutuja ohjausobjektien sijasta.** Hitaassa tietokoneessa ensimmäinen lomake, jonka avaat IDE:n käynnistyksen jälkeen, voi jäädä rautalankamalliksi, jos projekti käyttää OpenAvalonia. Suunnittelunäkymä piirtää lomakkeen itse, kun sen kuva on valmis. Tämä ei vaikuta koodiisi.

## Viesti-ikkuna jää näytölle Linuxissa {#message-box-stays}

X11:ssä valintaikkunan päällä oleva viesti-ikkuna voi jäädä näkyviin, kun olet valinnut **OK**, kunnes seuraava ikkuna avautuu. Se ei tee enää mitään, eikä mitään katoa. Tämä on OpenDevelop 6.0.1:n tunnettu rajoitus.

## Ikkunat vilkkuvat tai pysyvät mustina Linuxissa Waylandin kanssa {#wayland}

Versiosta 6.0.1 alkaen ikkunat näytetään Waylandissa uudella tavalla, jota on testattu vain GNOMEssa Mesa-ajureilla. Jos ikkunat vilkkuvat, pysyvät mustina tai lakkaavat päivittymästä, käynnistä OpenDevelop näin ja [kerro meille](https://github.com/lextudio/OpenDevelop/issues) ajurisi ja työpöytäympäristösi:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Waylandissa Hot Reload -merkin **Live-visuaalipuu** -painike ei tuo OpenDevelopia etualalle. Siirry sen ikkunaan itse.

## Valikko tai näppäin toimii oudosti GNOMEssa {#gnome}

- Avoin valikko pysyy auki työpöydän napsauttamisen jälkeen. Sulje se painamalla Esc-näppäintä.
- GNOME käyttää yhdistelmää Ctrl+Alt+F10 itse. Valitse komennolle **Pakota suoritus kohdistimeen** toinen näppäin kohdassa **Työkalut > Asetukset > Yleiset > Näppäimistö**.

## Yksikkötestit-paneeli ei näytä testejä tai ei voi suorittaa niitä {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Paneeli suorittaa testejä vain Microsoft.Testing.Platformin kautta. .NET 10:n xUnit-, MSTest- tai NUnit-mallista tehty projekti käyttää vanhempaa VSTest-suoritusohjelmaa. Katso [Käytä Microsoft.Testing.Platformia](unit-testing.md#microsoft-testing-platform).

## Ohjelma ei koskaan pysähdy keskeytyskohtaan {#a-breakpoint-is-never-hit}

Koosta Debug-kokoonpano, ja koosta uudelleen, jos koodi on muuttunut edellisen koonnin jälkeen. Katso [Virheenkorjaus](debugging.md#if-a-breakpoint-is-not-hit).

## Tiedostossa ei ole ehdotuksia tai värejä {#no-suggestions-or-no-colors-in-a-file}

Tiedoston kieli tunnistetaan sen tunnisteesta. Tarkista se ensin. Rajoitetussa tilassa olevassa ratkaisussa on vain perusvärit. Katso [Fontit, värit ja teemat](appearance.md) ja [HTML IntelliSense](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Ongelma ei ratkennut {#still-stuck}

Avaa issue [GitHubissa](https://github.com/lextudio/OpenDevelop/issues). Kerro, mitä versiota käytät (katso **Ohje > Tietoja ohjelmasta**), mikä käyttöjärjestelmä sinulla on ja mitä teit. Myös kysymykset ja ideat ovat siellä tervetulleita.
