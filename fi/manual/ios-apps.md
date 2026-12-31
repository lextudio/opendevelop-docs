# iOS-sovellukset: koosta ja suorita simulaattorissa

Tämä sivu käy läpi pienen iOS-sovelluksen mallista iOS-simulaattoriin, ensin komentorivillä ja sitten OpenDevelopin **Virheenkorjaus**-toiminnolla. Tarvitset Macin: iOS-työkalut käyttävät Xcodea.

![Mallisovellus käynnissä iOS-simulaattorissa](../../manual/images/ios-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Ensimmäinen mobiilisovelluksesi](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Mitä tarvitset ensin {#what-you-need-first}

- Macin, johon **Xcode** on asennettu ja avattu kerran, jotta se on hyväksynyt lisenssinsä ja asentanut simulaattorit.
- .NETin **iOS-työkuorman**: `dotnet workload install ios`. Tarkista komennolla `dotnet workload list`.
- OpenDevelop ei tarvitse simulaattoria varten allekirjoitusidentiteettiä eikä Apple-tiliä. Oikea laite tarvitsee: katso [Tee virheenkorjaus iPhonessa tai iPadissa](#debug-on-an-iphone-or-ipad).

## Luo ja koosta sovellus {#create-and-build-the-app}

Terminaalissa:

```
dotnet new ios -n IosApp
cd IosApp
dotnet build -r iossimulator-arm64
```

Ensimmäinen koonti kesti noin minuutin. Se tulosti yhden varoituksen, että Xamarinin asetustiedosto `Settings.plist` on vanhentunut; koonti onnistui silti. Sovellus on tiedostossa `bin/Debug/net*-ios/iossimulator-arm64/IosApp.app`. Intel-Macissa käytä `iossimulator-x64`:ää.

Sen asentaminen simulaattoriin käsin:

```
xcrun simctl boot "iPhone 17 Pro"
xcrun simctl install booted bin/Debug/net*-ios/iossimulator-arm64/IosApp.app
xcrun simctl launch booted com.companyname.IosApp
```

Sovellus näytti tekstin "Hello, iOS!".

## Suorita se OpenDevelopista {#run-it-from-opendevelop}

1. Valitse **Tiedosto > Avaa** ja sitten `IosApp.csproj`. OpenDevelop luo sen viereen tiedoston `IosApp.sln`.
2. Kohdassa **Virheenkorjaus > iOS-simulaattorit** vaihtoehdot ovat **Automaattinen** ja jokainen `xcrun simctl`:n luettelema simulaattori iOS-versioineen. Käynnistetyllä on piste. Valitse jokin tai jätä **Automaattinen**.
3. Valitse **Virheenkorjaus > Suorita** (F5). **Virheenkorjaus**-tulosteessa näkyy koonti, sitten "Installing on iPhone 17 (iOS 27.2)...", ja sovellus käynnistyy simulaattorissa virheenkorjain liitettynä.

**Ole kärsivällinen ensimmäisellä kerralla.** **Automaattinen**-asetuksella OpenDevelop valitsi iPhone 17:n, jossa on iOS 27.2 ja jota ei ollut koskaan käynnistetty. Asennusvaihe kesti noin viisi minuuttia ennen kuin sovellus ilmestyi, eikä **Virheenkorjaus**-tuloste näyttänyt sillä välin mitään uutta. Aiemmin käynnistetty simulaattori ja toinen ajo olivat paljon nopeampia: pelkkä koonti kesti seitsemän sekuntia. Jos odotus huolettaa, käynnistä simulaattori kerran itse (`xcrun simctl boot ...` ja `xcrun simctl bootstatus ... -b`) ennen ensimmäistä ajoa.

## Tee virheenkorjaus iPhonessa tai iPadissa {#debug-on-an-iphone-or-ipad}

Sovellus ei ole siellä Macisi prosessi, joten virheenkorjain ei voi liittyä siihen ulkopuolelta. OpenDevelop lisää sovellukseen pienen agentin (`SharpDbg.IosAgent`). Agentti toimii sovelluksen sisällä ja keskustelee IDE:n kanssa USB-kaapelin tai Wi-Fin kautta.

**Mitä tarvitset.**

- Kaiken edellä mainitun sekä laitteen, joka on pariliitetty Maciin. Liitä se USB-kaapelilla tai pidä se samassa verkossa kuin Mac.
- Apple-tilin, jolla Xcode on kirjautunut. Ilmainen riittää sovelluksen kokeilemiseen: katso [Allekirjoita sovellus](#sign-the-app).

**Vaiheet.**

1. Kohdassa **Virheenkorjaus > iOS-laite** tai työkalurivin **Suorita**-painikkeen viereisessä avattavassa luettelossa pariliitetyt laitteet, jotka `devicectl` tuntee, näkyvät simulaattorien vieressä. Piste merkitsee laitetta, johon saadaan yhteys kaapelilla tai Wi-Fillä. Valitse laitteesi. Valinta tallennetaan projektiin. Jos sovelluksella ei ole vielä laitteelle kelvollista käyttöönottoprofiilia, OpenDevelop kysyy, [miten se allekirjoitetaan](#sign-the-app), kun painat F5.
2. Paina F5. OpenDevelop koostaa sovelluksen kohteeseen `ios-arm64` agentti mukana, jotta iOS SDK allekirjoittaa molemmat. Se käynnistää sovelluksen `devicectl`:llä ja yhdistää agenttiin. Kun kaapeli on kytkettynä, se käyttää kaapelia. Sovelluksen tuloste näkyy **Virheenkorjaus**-paneelissa.
3. Aseta keskeytyskohtia, askella ja katso muuttujia. **Virheenkorjaus > Pysäytä prosessi** lopettaa sovelluksen laitteella.

**Hyvä tietää.**

- **iOS lopettaa sovelluksen, jonka käynnistyminen kestää noin 20 sekuntia,** ja keskeytyskohdassa vietetty aika lasketaan. Kun pysähdyin `FinishedLaunching`-metodiin tätä pidemmäksi aikaa, sovellus oli kadonnut ja virheenkorjausistunto päättyi. Käynnistymisen jälkeen tällaista rajaa ei ole: pidin sovellusta ajastimen keskeytyskohdassa 40 sekuntia, ja se jatkoi.
- **Automaattinen** tarkoittaa aina simulaattoria. Valitsemasi laite, joka ei ole liitettynä, on virhe. OpenDevelop ei koskaan valitse toista puolestasi.
- Sovellus odottaa IDE:n yhdistymistä enintään 15 sekuntia, koska iOS lopettaa sovelluksen, jonka käynnistyminen kestää liian kauan.
- Wi-Fin kautta virheenkorjain käyttää salattua tunnelia, jota macOS pitää yllä Macin ja pariliitetyn laitteen välillä. Virheenkorjausportti ei ole avoin muille verkossa oleville.
- Liittymistä laitteella jo käynnissä olevaan sovellukseen ei tueta.
- Jos F5 heti ratkaisun avaamisen jälkeen epäonnistuu virheeseen `NETSDK1047`, paina sitä uudelleen. Minulle kävi näin kerran.

**Mikä toimii ja mikä ei.** Kokeilin tätä iPad Prolla (10,5 tuumaa), jossa oli iOS 17.7, USB:n kautta Macista, jossa oli Apple-siru ja Xcode 27.2, kehitysversiolla.

| Toimii | Ei toimi laitteella |
|---|---|
| Keskeytyskohdat, myös sovelluksen käydessä lisätty, funktiokeskeytyskohdat ja keskeytyskohdan lokiviesti | Uusi arvo **Paikalliset muuttujat** -ikkunassa |
| Askellus yli, sisään ja ulos sekä **Keskeytä** | Seuraavan lauseen asettaminen |
| Paikalliset muuttujat, olion jäsenet, Automaattiset ja arvot editorissa | Muisti, Rekisterit ja Konekielinen koodi |
| Lausekkeen arvon laskeminen, myös metodia kutsuvan tai arvon sijoittavan, kuten `count = 5` | |
| Kutsupino, säikeet, rinnakkaiset pinot ja ladatut moduulit | |
| Pysähtyminen käsiteltyyn poikkeukseen, tyyppi ja viesti kortilla | |
| Sovelluksen tuloste, **Suorita ilman virheenkorjausta** ja jo käynnissä olevan sovelluksen käynnistäminen uudelleen | |
| **Käynnistä uudelleen**, joka koostaa projektin ja käynnistää sovelluksen uudelleen. Siihen kului 100 sekuntia | |

**Wi-Fin kautta** näitä testattiin yhdellä iPadilla, jossa oli iOS 17.7: käynnistys, keskeytyskohta, paikalliset muuttujat, keskeytyskohdan lokiviesti, **Käynnistä uudelleen** ja **Pysäytä prosessi**.

**Ei kokeiltu:** iPhonea, iOS:n uudempia versioita, Release-kokoonpanoa, keskeytyskohtien ehtoja eikä laitetta, joka ei ole liitettynä.

## Allekirjoita sovellus {#sign-the-app}

Apple antaa sovelluksen toimia laitteella vain, kun tiimi on allekirjoittanut sen. Tiimit tulevat Xcoden tileistä, koska Apple antaa vain Xcoden kirjautua Apple-tilille.

**Työkalut > Asetukset > Työkalut > iOS-allekirjoitus** luettelee Xcoden tiimit. Jos omaasi ei ole siellä, napsauta **Tiimit**-kohdan viereistä painiketta **Kirjaudu sisään Xcodella**. Ikkuna opastaa kirjautumisessa ja päättyy, kun Xcodessa on uusi tiimi. Kirjoitat salasanan Xcodeen; OpenDevelop ei näe sitä. Poista tiimi kirjautumalla ulos Xcodessa.

| Tili | Hyvä tietää |
|---|---|
| Ilmainen | Profiili on voimassa 7 päivää, ja laitteella voi olla enintään 3 tällaista sovellusta |
| Apple Developer Program -tiimi (maksullinen) | OpenDevelop myös luo kehitysvarmenteen ja rekisteröi laitteen, jos ne puuttuvat |

Kun käynnistät sovelluksen, jolla ei ole laitteelle kelvollista profiilia, avautuu ikkuna **Allekirjoita iOS-laitetta varten**:

1. Valitse tiimi.
2. Tarkista **Sovellustunnus**, kuten `com.example.app`. Se ei saa kuulua toiselle tiimille.
3. Valitse **Luo ja jatka**.

Tämä luo sovellustunnuksen ja kehitysprofiilin Apple-tiliisi. **Käytä simulaattoria** käynnistää sovelluksen tällä kertaa simulaattorissa.

- Asetuksella **Uusi automaattisesti vanhentuessa** OpenDevelop tekee uuden profiilin seuraavalla käynnistyksellä vanhan vanhennuttua. Jos haluat estää sitä tekemästä profiileja, valitse asetuksista kohdasta **Käyttöönottoprofiilit** vaihtoehto **Käytä vain olemassa olevia**.
- OpenDevelop säilyttää tiimin ja sovellustunnuksen projektin omissa käyttäjäasetuksissasi, ei projektitiedostossa.
- Projekti, joka nimeää oman `CodesignKey`- tai `CodesignProvision`-arvonsa, jätetään ennalleen.
- App Store Connectin avainta ei tässä tarvita. Se on vain [Mac-sovelluksille](publishing.md#macos).

Xcodella kirjautumista kokeiltiin Macilla. Kehittäjät myös tekivät profiilin sovellukselle, joka sitten toimi iPadissa. He tekivät sen komennolla, eivät F5:llä ja ikkunalla **Allekirjoita iOS-laitetta varten**, jota ei kokeiltu.

## Mitä kokeiltiin {#what-was-tried}

macOS:ssä (Apple-siru) Xcode 27.2:lla, iOS-työkuormalla 27.2, OpenDevelop 6.0:lla ja yllä olevalla mallilla: koonti, asennus ja käynnistys komentorivillä iOS 26.5 -simulaattorissa sekä **Virheenkorjaus > Suorita** IDE:ssä, joka koosti, asensi iOS 27.2 -simulaattoriin ja pääsi tilaan "debugging" sovelluksen käydessä. **Ei kokeiltu:** keskeytyskohtia iOS-sovelluksessa simulaattorissa, Hot Reloadia, Release-koonteja ja App Storea, Intel-Macia eikä MAUI:n iOS-sovelluksia (MAUI-suunnittelijasta katso [Suunnittelijat](designers.md)).
