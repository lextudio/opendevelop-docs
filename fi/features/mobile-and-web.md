---
title: 'OpenDevelop selaimessa, Android-tableteissa ja iPadissa'
description: Kokeile ilmaista OpenDevelop-IDE:tä Chromessa tai Edgessä ilman asennusta. Versiot Android-tableteille ja iPadille ovat tulossa pian. Mitä kukin versio osaa ja mitä siitä puuttuu.
---

# Selaimessa, Android-tableteissa ja iPadissa {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop toimii myös **verkkosivulla**: osoitteessa [ide.opendevelop.net](https://ide.opendevelop.net/) on seuraavan version esiversio. Versiot **Android-tableteille** ja **iPadille** ovat tulossa pian. Ne kaikki ovat oikea IDE eivätkä suppeampi kopio: sama työympäristö, editori ja C#-palvelu kuin työpöydällä, ja ne piirtää [OpenAvalon](/openavalon/).

::: info Android- ja iPad-versiot eivät ole vielä saatavilla
Niitä ei voi ladata tänään, eikä julkaisupäivää ole vielä. Tämä sivu kuvaa, mitä kehitysversiot tekevät. Tilanne voi muuttua ennen ensimmäistä julkaisua.
:::

## Yhdellä silmäyksellä {#at-a-glance}

| | Työpöytä | Selain | Android-tabletti | iPad |
|---|---|---|---|---|
| Tila | Julkaistu: [asenna se](../manual/installation.md) | Esiversio: [avaa se](https://ide.opendevelop.net/) | Tulossa pian | Tulossa pian |
| Vaatimukset | Windows, macOS Apple-sirulla tai Ubuntu sekä .NET 11 | Chrome tai Edge tietokoneessa | ARM64-tabletti, jossa on Android 11 tai uudempi | iPadOS 17 tai uudempi |
| C#:n muokkaus, täydennys ja virhemerkinnät | Kyllä, myös Visual Basic | Kyllä, myös Visual Basic | Kyllä | Kyllä |
| NuGet-pakettien palautus ja koonti | Kyllä | Kyllä | Kyllä | Kyllä |
| WPF-suunnittelija | Kyllä | Kyllä | Kyllä | Ei |
| Windows Forms -suunnittelija | Kyllä | Kyllä | Ei | Ei |
| Konsoli-, WPF- ja Windows Forms -ohjelmien suoritus ja virheenkorjaus | Kyllä | Kyllä | Kyllä | Kyllä |
| ASP.NET Core -ohjelmien suoritus ja virheenkorjaus | [Kyllä](../../manual/web-projects.md) | Ei | Kyllä | Kyllä |
| Hot Reload | [Kyllä](../manual/debugging.md#change-code-while-it-runs) | Ei | Ei | Ei |
| Yksikkötestit | [Kyllä](../../manual/unit-testing.md) | Ei | xUnit.net v3 ja MSTest | Ei |
| Ohjelman julkaiseminen | [Kyllä](../../manual/publishing.md) | Ei | Ei kokeiltu | Ei kokeiltu |
| Git | Kyllä, tietokoneesi Gitillä ja minkä tahansa palvelimen kanssa | Kyllä, itse Git, GitHubin säilöjen kanssa | Kyllä, itse Git | Kyllä, sovellukseen kuuluva Git |
| Keskustelu koodausagenttien kanssa | [Kyllä](../../manual/chat.md) | Ei | Ei | Ei |
| Terminaali | Kyllä, järjestelmäsi komentotulkilla | Kyllä, suppealla komentovalikoimalla | Kyllä, Androidin komentotulkilla | Kyllä, suppealla komentovalikoimalla |

## Selaimessa {#in-the-browser}

Avaa [ide.opendevelop.net](https://ide.opendevelop.net/), ja IDE on valmiina. Mitään ei tarvitse asentaa, ei edes .NETiä: .NET SDK tulee sivun mukana.

- **Kokeile ideaa milloin tahansa** uudessa projektissa: konsoliohjelmassa, WPF-ikkunassa, Windows Forms -lomakkeessa tai kirjastossa, kielenä C#, Visual Basic tai F#. Se [ei vaadi kirjautumista eikä valmisteluja](../../manual/web.md#make-a-project).
- **Opi C#:a ilman tietokoneen valmistelua.** Aloittelija voi [kirjoittaa ja suorittaa ensimmäisen ohjelman ja etsiä siitä virheitä](../../manual/web.md#learn-csharp) ilman Visual Studiota, Visual Studio Codea ja .NET SDK:ta.
- **Se on avointa lähdekoodia,** kuten koko OpenDevelop, MIT-lisenssillä. Kuka tahansa voi hakea [koodin](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser), muuttaa sitä ja ylläpitää omaa kopiota.
- **Se toimii sivulla, ei palvelimella.** IDE, kääntäjät ja ohjelmasi ovat WebAssemblyä Chromen tai Edgen hiekkalaatikossa. Palvelin lähettää tiedostoja ja välittää Gitin pyynnöt GitHubiin, kun käytät Gitiä. Se [ei tallenna mitään](../../manual/web.md#open-source). NuGet-paketit tulevat suoraan nuget.orgista.
- **Se on tehty koko ohjelmointityöhön:** luo, muokkaa, suunnittele, koosta, suorita ja korjaa virheet.
- **Avaa GitHubin säilö sen osoitteella:** `https://ide.opendevelop.net/open/<owner>/<repository>` kloonaa säilön ja avaa sen ratkaisun. Tee muutoksistasi commit ja lähetä ne Gitillä. Git vaatii [kirjautumisen GitHubiin](../../manual/web.md#github-sign-in); kaikki muu toimii ilman kirjautumista.
- **Koosta ja suorita konsoliohjelmia ja korjaa niiden virheitä** C#:lla, Visual Basicilla ja F#:lla. Ehdolliset keskeytyskohdat, askellus, kutsupino, muuttujat ja poikkeukset toimivat.
- **Avaa tietokoneesi kansio.** Muutokset kulkevat molempiin suuntiin. Tiedostot, joita et säilytä tällaisessa kansiossa, pysyvät selaimessa myös sivun sulkemisen jälkeen, kunnes tyhjennät sivuston tiedot.
- **Suunnittele WPF-ikkunoita ja Windows Forms -lomakkeita** projekteissa, jotka käyttävät [OpenAvalonia](/openavalon/), ja suorita ohjelma ja korjaa sen virheitä omassa välilehdessään tai ikkunassaan.

Siitä puuttuvat Keskustelu, Hot Reload, `dotnet publish` ja ASP.NET Core -ohjelmien suoritus. F#-tiedostoissa on värit mutta ei täydennystä. Firefoxia ja Safaria ei tueta. Ensimmäisellä käynnillä ladataan paljon tietoa, ja SDK ladataan, kun avaat projektin; selain säilyttää molemmat seuraavaa käyntiä varten.

Käyttöohjeen sivu [OpenDevelop selaimessa](../../manual/web.md) kertoo, miten pääset alkuun, mitä projekteja se voi suorittaa ja missä tiedostosi ovat. Jos haluat itse päättää, milloin versio vaihtuu, [vie verkkoversio omalle palvelimellesi](../../manual/web-server.md).

## Android-tabletissa {#on-an-android-tablet}

- **Muokkaa ja koosta** C#-projekteja NuGet-paketteineen itse tabletissa. Koonti ei tarvitse tietokonetta eikä palvelinta.
- **Suunnittele WPF-ikkunoita** koskettamalla: vedä ohjausobjekti työkalupakista, siirrä sitä ja muuta sen ominaisuuksia.
- **Suorita ja korjaa virheitä:** konsoli-, WPF-, Windows Forms- ja ASP.NET Core -ohjelmat sekä xUnit.net v3:n ja MSTestin yksikkötestit. Ohjelma, jolla on ikkunoita, peittää IDE:n suorituksen ajan.
- **Käytä itse Gitiä** IDE:ssä ja terminaalissa.
- **Käytä terminaalia**, jossa on rivi näppäimiä, jotka näyttönäppäimistöstä puuttuvat, kuten Esc, Tab ja Ctrl.

Siitä puuttuvat Windows Forms -suunnittelija, F#-projektit, Hot Reload, Keskustelu sekä C# Interactive ja F# Interactive.

Tämä koskee IDE:tä tabletissa. Jos haluat tehdä sovelluksia **Androidille** työpöydän IDE:llä, katso [Android- ja iOS-sovellukset](../../features/mobile.md).

## iPadissa {#on-the-ipad}

- **Muokkaa, koosta ja suorita** konsoli-, WPF-, Windows Forms- ja ASP.NET Core -ohjelmia itse iPadissa. NuGet-paketit toimivat, eikä koonti tarvitse tietokonetta eikä palvelinta.
- **Korjaa niiden virheitä** keskeytyskohtien, askelluksen, kutsupinon ja muuttujien avulla. Ohjelma, jolla on ikkunoita, avautuu omaan ikkunaansa IDE:n viereen.
- **Käytä Gitiä** IDE:ssä ja terminaalissa. Se on osa sovellusta.
- **Avaa Tiedostot-sovelluksen kansioita** ja muuta niissä olevia tiedostoja.
- **Muokkaa XAMLia** täydennyksen avulla.

iPadissa kaiken on toimittava yhdessä sovelluksessa. Siksi suunnittelijoita, F#-projekteja, yksikkötestejä, Hot Reloadia ja Keskustelua ei ole, etkä voi asentaa apuohjelmia.

## Mitä on kokeiltu {#what-was-tried}

Androidin kehitysversioita on suoritettu emulaattorissa, ei vielä oikeassa tabletissa, ja iPadin kehitysversioita yhdessä iPadissa, jossa on iPadOS 17. Nämä ovat kehittäjien tuloksia; en ole käyttänyt näitä kahta versiota tätä sivua varten. Verkkoversion julkista sivustoa kokeilin Apple-sirullisessa Macissa Chromiumiin perustuvalla selaimella: koostin ja suoritin C#-kielisiä konsoli- ja WPF-ohjelmia ja tein niille virheenkorjausta, ja suunnittelin yhden lomakkeen C#:lla ja yhden Visual Basicilla.
