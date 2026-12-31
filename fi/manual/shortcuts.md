# Pikanäppäimet

Versiosta 6.0.1 alkaen näppäinmalli valitaan kohdassa **Työkalut > Asetukset > Yleiset > Näppäimistö**, asetuksessa **Malli**:

- **Visual Studio** on oletus, myös päivityksen jälkeen. Sen näppäimet ovat ensimmäisissä taulukoissa kohdasta [Tiedostot](#files) alkaen.
- **[SharpDevelop](#sharpdevelop)** sisältää version 6.0.0 näppäimet. Saat ne takaisin valitsemalla sen.
- **[Rider](#rider)** sisältää kyseisen ohjelman näppäimet.

Itse muuttamasi pikanäppäimet säilyvät. Voit muuttaa mitä tahansa pikanäppäintä samalla sivulla ja tallentaa näppäimesi omaksi malliksi.

Pilkku tarkoittaa näppäimiä peräkkäin, puolipiste erottaa kaksi samaa asiaa tekevää näppäintä ja `/` erottaa rivin komennot. Viiva tarkoittaa, ettei näppäintä ole. Näppäimistöt ja työpöytäympäristöt voivat varata joitakin näppäimiä: katso [macOS](#macos), [Linux](#linux) ja [Windows](#windows).

## Tiedostot {#files}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Luoda tiedoston | **Tiedosto > Uusi > Tiedosto** | Ctrl+N | Cmd+N |
| Luoda ratkaisun | **Tiedosto > Uusi > Ratkaisu** | Ctrl+Vaihto+N | Cmd+Vaihto+N |
| Lisätä uuden kohteen projektiin | **Lisää > Uusi kohde** | Ctrl+Vaihto+A | Cmd+Vaihto+A |
| Lisätä olemassa olevan tiedoston projektiin | **Lisää > Olemassa oleva kohde** | Alt+Vaihto+A | Cmd+Option+A |
| Avata tiedoston | **Tiedosto > Avaa > Tiedosto** | Ctrl+O | Cmd+O |
| Avata projektin tai ratkaisun | **Tiedosto > Avaa > Projekti/ratkaisu** | Ctrl+Vaihto+O | Cmd+Vaihto+O |
| Tallentaa | **Tiedosto > Tallenna** | Ctrl+S | Cmd+S |
| Tallentaa kaikki | **Tiedosto > Tallenna kaikki** | Ctrl+Vaihto+S | Cmd+Vaihto+S |
| Sulkea tiedoston | **Tiedosto > Sulje > Tiedosto** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| Sulkea ratkaisun | **Tiedosto > Sulje > Ratkaisu** | Ctrl+Vaihto+F4 | Cmd+Vaihto+F4 |
| Ladata tiedoston levyltä uudelleen | **Tiedosto > Lataa tiedosto uudelleen** | – | – |
| Tulostaa | **Tiedosto > Tulosta** | Ctrl+P | Cmd+P |

## Muokkaaminen {#editing}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Kumota, tehdä uudelleen | **Muokkaa > Kumoa**, **Muokkaa > Tee uudelleen** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Leikata, kopioida, liittää | **Muokkaa > Leikkaa**, **Kopioi**, **Liitä** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Liittää leikepöydän historiasta | **Muokkaa > Lisää > Liitä leikepöytärenkaasta** | Ctrl+Vaihto+V | Cmd+Vaihto+V |
| Lisätä uuden GUID:n | **Muokkaa > Lisää > Lisää uusi GUID** | Ctrl+Vaihto+G | Cmd+Vaihto+G |
| Valita kaiken | **Muokkaa > Valitse kaikki** | Ctrl+A | Cmd+A |
| Poistaa rivin | **Poista rivi** | Ctrl+Vaihto+L | Cmd+Vaihto+L |
| Ympäröidä valinnan koodilla | **Muokkaa > Muotoile > Ympäröi** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| Kommentoida valinnan pois | **Muokkaa > Muotoile > Kommentoi alue** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Sisentää | **Muokkaa > Muotoile > Sisennä** | Ctrl+I | Cmd+I |
| Muotoilla uudelleen | **Muokkaa > Muotoile > Muotoile uudelleen** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| Poistaa ja lajitella using-direktiivit | **Poista ja lajittele using-direktiivit** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Näyttää pikakorjaukset | Hehkulamppu | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Taittaa tai avata kohdistimen lohkon | **Muokkaa > Taittaminen > Taita tai avaa** | Ctrl+M, Ctrl+M | Cmd+Vaihto+M |
| Taittaa tai avata kaikki lohkot | **Muokkaa > Taittaminen > Taita tai avaa kaikki** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| Taittaa metodien rungot | **Muokkaa > Taittaminen > Näytä vain määritelmät** | Ctrl+M, Ctrl+O | Cmd+Vaihto+P |

## Haku ja siirtyminen {#search-and-navigation}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Etsiä | **Haku > Etsi** | Ctrl+Vaihto+F | Cmd+Vaihto+F |
| Etsiä seuraavan osuman | **Haku > Etsi seuraava** | F3 | F3 |
| Korvata | **Haku > Korvaa** | Ctrl+H; Ctrl+Vaihto+H | Cmd+Vaihto+H |
| Siirtyä riville, tyyppiin tai tiedostoon | **Haku > Siirry** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Siirtyä määritelmään | **Haku > Siirry määritelmään** | F12 | F12 |
| Siirtyä tyypin määritelmään | **Siirry tyypin määritelmään** | – | – |
| Etsiä kaikki käyttökohdat | **Haku > Etsi viittaukset** | Vaihto+F12 | Vaihto+F12 |
| Etsiä kutsujat | **Etsi kutsujat** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Siirtyä toteutukseen | **Haku > Siirry toteutukseen** | Ctrl+F12 | Cmd+F12 |
| Etsiä johdetut symbolit | **Haku > Etsi johdetut symbolit** | F6 | F6 |
| Etsiä kantasymbolit | **Haku > Etsi kantasymbolit** | Alt+Home | Option+Home |
| Siirtyä vastaavaan sulkeeseen | **Haku > Siirry vastaavaan sulkeeseen** | Ctrl+] | Cmd+] |
| Siirtyä taaksepäin, siirtyä eteenpäin | **Siirry taaksepäin**, **Siirry eteenpäin** | Ctrl+- / Ctrl+Vaihto+- | Cmd+- / Cmd+Vaihto+- |
| Nimetä symbolin uudelleen | **Haku > Nimeä uudelleen** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Lisätä tai poistaa kirjanmerkin | **Haku > Lisää tai poista kirjanmerkki** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Siirtyä seuraavaan tai edelliseen kirjanmerkkiin | **Haku > Seuraava kirjanmerkki**, **Edellinen kirjanmerkki** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Poistaa kaikki kirjanmerkit | **Haku > Poista kaikki kirjanmerkit** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Koostaminen ja virheenkorjaus {#building-and-debugging}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Koostaa ratkaisun | **Koosta > Koosta ratkaisu** | Ctrl+Vaihto+B | Cmd+Vaihto+B |
| Koostaa ratkaisun uudelleen | **Koosta > Koosta ratkaisu uudelleen** | Alt+F8 | Option+F8 |
| Koostaa valitun projektin tai koostaa sen uudelleen | Projektin komennot **Koosta**-valikossa | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Pysäyttää käynnissä olevan koonnin | **Koosta > Keskeytä koonti** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Suorittaa tai jatkaa pysähdyksen jälkeen | **Virheenkorjaus > Suorita**, **Jatka virheenkorjausta** | F5 / F5 | F5 / F5 |
| Suorittaa ilman virheenkorjainta | **Virheenkorjaus > Suorita ilman virheenkorjausta** | Ctrl+F5 | Option+F5 |
| Suorittaa viimeisimmän koonnin | **Virheenkorjaus > Suorita viimeisin koontiversio** | Ctrl+Vaihto+F5 | Cmd+Vaihto+F5 |
| Pysäyttää ohjelman | **Virheenkorjaus > Pysäytä prosessi** | Vaihto+F5 | Vaihto+F5 |
| Keskeyttää ohjelman | **Virheenkorjaus > Keskeytä** | Ctrl+Alt+Break | Cmd+Option+Break |
| Liittyä käynnissä olevaan ohjelmaan | **Virheenkorjaus > Liity prosessiin** | Ctrl+Alt+P | Cmd+Option+P |
| Ottaa koodimuutokset käyttöön käynnissä olevassa ohjelmassa | **Ota Hot Reload -muutokset käyttöön** | Alt+F10 | Option+F10 |
| Askeltaa yli, sisään, ulos | **Virheenkorjaus > Askella yli**, **Askella sisään**, **Askella ulos** | F10 / F11 / Vaihto+F11 | F10 / F11 / Vaihto+F11 |
| Askeltaa yhteen rivin kutsuista | **Askella tiettyyn kutsuun** | Vaihto+Alt+F11 | Vaihto+Option+F11 |
| Lisätä tai poistaa keskeytyskohdan | **Virheenkorjaus > Lisää tai poista keskeytyskohta** | F9 | F9 |
| Suorittaa kohdistimen riville virheenkorjauksen aikana (versiosta 6.0.1 alkaen) | **Suorita kohdistimeen asti** | Ctrl+F10 | Cmd+F10 |
| Suorittaa kohdistimen riville ja ohittaa keskeytyskohdat | **Pakota suoritus kohdistimeen** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Suorittaa seuraavaksi toisen rivin lauseen | **Aseta nykyinen lause** | Ctrl+Vaihto+F10 | Cmd+Vaihto+F10 |
| Palata seuraavaksi suoritettavalle riville | **Näytä seuraava lause** | Alt+Num * | Option+Num * |
| Tarkastella arvoa, kun ohjelma on pysäytetty | **Quick Watch** | Vaihto+F9 | Vaihto+F9 |
| Lähettää koodia [C# tai F# Interactiveen](interactive.md) | **Muokkaa > Lähetä C# Interactiveen**, **Lähetä F# Interactiveen** | Alt+Enter | Option+Enter |
| Tarkkailla lauseketta | **Virheenkorjaus > Lisää tarkkailulauseke** | Ctrl+F7 | Cmd+F7 |

Versiosta 6.0.1 alkaen Shift+F10 tai valikkonäppäin avaa pikavalikon **Projektit**-paneelissa ja virheenkorjaimen paneeleissa. Editorissa valikko avautuu kohdistimen kohdalle.

## Ikkunat ja paneelit {#windows-and-pads}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Näyttää Ominaisuudet-paneelin | **Näytä > Ominaisuudet** | F4 | F4 |
| Näyttää Projektit-paneelin | **Näytä > Projektit** | Ctrl+Alt+L | Cmd+Option+L |
| Näyttää Työkalut-paneelin | **Näytä > Työkalut** | Ctrl+Alt+X | Cmd+Option+X |
| Näyttää Tuloste-paneelin | **Näytä > Tuloste** | Ctrl+Alt+O | Cmd+Option+O |
| Näyttää Jäsennys-paneelin | **Näytä > Jäsennys** | Ctrl+Alt+T | Cmd+Option+T |
| Näyttää Virheluettelon | **Näytä > Virheluettelo** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| Näyttää Tehtäväluettelon | **Näytä > Tehtäväluettelo** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Näyttää Hakutulokset-paneelin | **Näytä > Työkalut > Hakutulokset** | – | – |
| Näyttää Kirjanmerkit-paneelin | **Näytä > Työkalut > Kirjanmerkit** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Näyttää Yksikkötestit-paneelin | **Näytä > Työkalut > Yksikkötestit** | – | – |
| Näyttää Git-muutokset-paneelin | **Näytä > Git-muutokset** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Avata Git Workbenchin | **Git Workbench** | – | – |
| Näyttää virheenkorjaimen paneelit: Keskeytyskohdat, Kutsupino, Säikeet | **Näytä > Virheenkorjaus** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| Näyttää virheenkorjaimen paneelit: Ladatut moduulit, Rekisterit, Konekielikoodi | **Näytä > Virheenkorjaus** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| Näyttää virheenkorjaimen paneelit: Prosessit, Konsoli | **Näytä > Virheenkorjaus** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| Näyttää terminaalin | **Näytä > Terminaali** | `` Ctrl+` `` | `` Control+` `` |
| Käynnistää toisen terminaalin | **Näytä > Uusi terminaali** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Siirtyä seuraavaan tai edelliseen välilehteen | **Ikkuna > Seuraava ikkuna**, **Edellinen ikkuna** | Ctrl+Tab; Ctrl+F6 / Ctrl+Vaihto+Tab; Ctrl+Vaihto+F6 | Control+Tab; Cmd+F6 / Control+Vaihto+Tab; Cmd+Vaihto+F6 |
| Pitää esikatseluvälilehden auki | **Ikkuna > Pidä välilehti auki** | Ctrl+Alt+Home | Cmd+Option+Home |
| Koko näyttö | **Koko näyttö** | Alt+Vaihto+Enter | Option+Vaihto+Enter |
| Näyttää Windows Forms -suunnitelman koodin | **Näytä koodi** | F7 | F7 |
| Avata asetukset | **Työkalut > Asetukset** | – | – |
| Asiayhteysohje | **Ohje > Asiayhteysohje** | F1 | F1 |
| Ohjeaiheet | **Ohje > Ohjeaiheet** | Alt+F1 | Option+F1 |

## SharpDevelop-malli {#sharpdevelop}

Nämä ovat version 6.0.0 näppäimet.

### Tiedostot {#sd-files}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Luoda tiedoston | **Tiedosto > Uusi > Tiedosto** | Ctrl+N | Cmd+N |
| Luoda ratkaisun | **Tiedosto > Uusi > Ratkaisu** | Ctrl+Vaihto+N | Cmd+Vaihto+N |
| Avata tiedoston | **Tiedosto > Avaa > Tiedosto** | Ctrl+O | Cmd+O |
| Avata projektin tai ratkaisun | **Tiedosto > Avaa > Projekti/ratkaisu** | Ctrl+Vaihto+O | Cmd+Vaihto+O |
| Tallentaa | **Tiedosto > Tallenna** | Ctrl+S | Cmd+S |
| Tallentaa kaikki | **Tiedosto > Tallenna kaikki** | Ctrl+Vaihto+S | Cmd+Vaihto+S |
| Sulkea tiedoston | **Tiedosto > Sulje > Tiedosto** | Ctrl+F4 | Cmd+F4 |
| Sulkea ratkaisun | **Tiedosto > Sulje > Ratkaisu** | Ctrl+Vaihto+F4 | Cmd+Vaihto+F4 |
| Ladata tiedoston levyltä uudelleen | **Tiedosto > Lataa tiedosto uudelleen** | Ctrl+Vaihto+U | Cmd+Vaihto+U |
| Tulostaa | **Tiedosto > Tulosta** | Ctrl+P | Cmd+P |

### Muokkaaminen {#sd-editing}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Kumota, tehdä uudelleen | **Muokkaa > Kumoa**, **Muokkaa > Tee uudelleen** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Leikata, kopioida, liittää | **Muokkaa > Leikkaa**, **Kopioi**, **Liitä** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Liittää leikepöydän historiasta | **Muokkaa > Lisää > Liitä leikepöytärenkaasta** | Ctrl+Vaihto+V | Cmd+Vaihto+V |
| Lisätä uuden GUID:n | **Muokkaa > Lisää > Lisää uusi GUID** | Ctrl+Vaihto+G | Cmd+Vaihto+G |
| Valita kaiken | **Muokkaa > Valitse kaikki** | Ctrl+A | Cmd+A |
| Poistaa rivin | **Poista rivi** | Ctrl+D | Cmd+D |
| Ympäröidä valinnan koodilla | **Muokkaa > Muotoile > Ympäröi** | Ctrl+J | Cmd+J |
| Kommentoida valinnan pois | **Muokkaa > Muotoile > Kommentoi alue** | Ctrl+/ | Cmd+/ |
| Sisentää | **Muokkaa > Muotoile > Sisennä** | Ctrl+I | Cmd+I |
| Muotoilla uudelleen | **Muokkaa > Muotoile > Muotoile uudelleen** | Ctrl+Vaihto+I | Cmd+Vaihto+I |
| Näyttää pikakorjaukset | Hehkulamppu | Ctrl+T | Cmd+T |
| Taittaa tai avata kohdistimen lohkon | **Muokkaa > Taittaminen > Taita tai avaa** | Ctrl+Vaihto+M | Cmd+Vaihto+M |
| Taittaa tai avata kaikki lohkot | **Muokkaa > Taittaminen > Taita tai avaa kaikki** | Ctrl+Vaihto+L | Cmd+Vaihto+L |
| Taittaa metodien rungot | **Muokkaa > Taittaminen > Näytä vain määritelmät** | Ctrl+Vaihto+P | Cmd+Vaihto+P |

### Haku ja siirtyminen {#sd-search-and-navigation}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Etsiä | **Haku > Etsi** | Ctrl+Vaihto+F | Cmd+Vaihto+F |
| Etsiä seuraavan osuman | **Haku > Etsi seuraava** | F3 | F3 |
| Korvata | **Haku > Korvaa** | Ctrl+H | Control+H |
| Siirtyä riville, tyyppiin tai tiedostoon | **Haku > Siirry** | Ctrl+G | Cmd+G |
| Siirtyä määritelmään | **Haku > Siirry määritelmään** | Ctrl+Enter | Cmd+Enter |
| Etsiä kaikki käyttökohdat | **Haku > Etsi viittaukset** | F12 | F12 |
| Siirtyä toteutukseen | **Haku > Siirry toteutukseen** | Ctrl+F12 | Cmd+F12 |
| Etsiä johdetut symbolit | **Haku > Etsi johdetut symbolit** | F6 | F6 |
| Etsiä kantasymbolit | **Haku > Etsi kantasymbolit** | Vaihto+F6; Ctrl+F6 | Vaihto+F6; Cmd+F6 |
| Siirtyä vastaavaan sulkeeseen | **Haku > Siirry vastaavaan sulkeeseen** | Ctrl+B | Cmd+B |
| Nimetä symbolin uudelleen | **Haku > Nimeä uudelleen** | Ctrl+R | Cmd+R |
| Lisätä tai poistaa kirjanmerkin | **Haku > Lisää tai poista kirjanmerkki** | Ctrl+M | Control+M |
| Siirtyä seuraavaan tai edelliseen kirjanmerkkiin | **Haku > Seuraava kirjanmerkki**, **Edellinen kirjanmerkki** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Koostaminen ja virheenkorjaus {#sd-building-and-debugging}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Koostaa ratkaisun | **Koosta > Koosta ratkaisu** | F8 | F8 |
| Koostaa ratkaisun uudelleen | **Koosta > Koosta ratkaisu uudelleen** | Alt+F8 | Option+F8 |
| Koostaa valitun projektin tai koostaa sen uudelleen | Projektin komennot **Koosta**-valikossa | F9 / Alt+F9 | F9 / Option+F9 |
| Pysäyttää käynnissä olevan koonnin | **Koosta > Keskeytä koonti** | Pause | Pause |
| Suorittaa tai jatkaa pysähdyksen jälkeen | **Virheenkorjaus > Suorita**, **Jatka virheenkorjausta** | F5 / F5 | F5 / F5 |
| Suorittaa ilman virheenkorjainta | **Virheenkorjaus > Suorita ilman virheenkorjausta** | Ctrl+F5 | Control+F5 |
| Suorittaa viimeisimmän koonnin | **Virheenkorjaus > Suorita viimeisin koontiversio** | Ctrl+Vaihto+F5 | Cmd+Vaihto+F5 |
| Pysäyttää ohjelman | **Virheenkorjaus > Pysäytä prosessi** | Vaihto+F5 | Vaihto+F5 |
| Askeltaa yli, sisään, ulos | **Virheenkorjaus > Askella yli**, **Askella sisään**, **Askella ulos** | F10 / F11 / Vaihto+F11 | F10 / F11 / Vaihto+F11 |
| Askeltaa yhteen rivin kutsuista | **Askella tiettyyn kutsuun** | Vaihto+Alt+F11 | Vaihto+Option+F11 |
| Lisätä tai poistaa keskeytyskohdan | **Virheenkorjaus > Lisää tai poista keskeytyskohta** | F7 | F7 |
| Suorittaa kohdistimen riville virheenkorjauksen aikana (versiosta 6.0.1 alkaen) | **Suorita kohdistimeen asti** | Ctrl+F10 | Cmd+F10 |
| Suorittaa kohdistimen riville ja ohittaa keskeytyskohdat | **Pakota suoritus kohdistimeen** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Tarkastella arvoa, kun ohjelma on pysäytetty | **Quick Watch** | Vaihto+F9 | Vaihto+F9 |
| Lähettää koodia [C# tai F# Interactiveen](interactive.md) | **Muokkaa > Lähetä C# Interactiveen**, **Lähetä F# Interactiveen** | Alt+Enter | Option+Enter |
| Tarkkailla lauseketta | **Virheenkorjaus > Lisää tarkkailulauseke** | Ctrl+F7 | Cmd+F7 |

### Ikkunat ja paneelit {#sd-windows-and-pads}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Näyttää Ominaisuudet-paneelin | **Näytä > Ominaisuudet** | F4 | F4 |
| Näyttää terminaalin | **Näytä > Terminaali** | `` Ctrl+` `` | `` Control+` `` |
| Käynnistää toisen terminaalin | **Näytä > Uusi terminaali** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Siirtyä seuraavaan tai edelliseen välilehteen | **Ikkuna > Seuraava ikkuna**, **Edellinen ikkuna** | Ctrl+Tab / Ctrl+Vaihto+Tab | Control+Tab / Control+Vaihto+Tab |
| Pitää esikatseluvälilehden auki | **Ikkuna > Pidä välilehti auki** | Ctrl+Alt+Home | Cmd+Option+Home |
| Asiayhteysohje | **Ohje > Asiayhteysohje** | F1 | F1 |
| Ohjeaiheet | **Ohje > Ohjeaiheet** | Alt+F1 | Option+F1 |

## Rider-malli {#rider}

Luettelossa ovat vain ne komennot, joilla on näppäin tässä mallissa.

### Tiedostot {#rider-files}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Luoda tiedoston | **Tiedosto > Uusi > Tiedosto** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Avata tiedoston | **Tiedosto > Avaa > Tiedosto** | Ctrl+O | Cmd+O |
| Avata projektin tai ratkaisun | **Tiedosto > Avaa > Projekti/ratkaisu** | Ctrl+Vaihto+O | Cmd+Vaihto+O |
| Tallentaa | **Tiedosto > Tallenna** | Ctrl+S | Cmd+S |
| Tallentaa kaikki | **Tiedosto > Tallenna kaikki** | Ctrl+Vaihto+S | Cmd+Vaihto+S |
| Sulkea tiedoston | **Tiedosto > Sulje > Tiedosto** | Ctrl+F4 | Cmd+F4 |
| Sulkea ratkaisun | **Tiedosto > Sulje > Ratkaisu** | Ctrl+Vaihto+F4 | Cmd+Vaihto+F4 |
| Tulostaa | **Tiedosto > Tulosta** | Ctrl+P | Cmd+P |

### Muokkaaminen {#rider-editing}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Kumota, tehdä uudelleen | **Muokkaa > Kumoa**, **Muokkaa > Tee uudelleen** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Leikata, kopioida, liittää | **Muokkaa > Leikkaa**, **Kopioi**, **Liitä** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Liittää leikepöydän historiasta | **Muokkaa > Lisää > Liitä leikepöytärenkaasta** | Ctrl+Vaihto+V | Cmd+Vaihto+V |
| Lisätä uuden GUID:n | **Muokkaa > Lisää > Lisää uusi GUID** | Ctrl+Vaihto+G | Cmd+Vaihto+G |
| Valita kaiken | **Muokkaa > Valitse kaikki** | Ctrl+A | Cmd+A |
| Ympäröidä valinnan koodilla | **Muokkaa > Muotoile > Ympäröi** | Ctrl+Alt+T | Cmd+Option+T |
| Kommentoida valinnan pois | **Muokkaa > Muotoile > Kommentoi alue** | Ctrl+/ | Cmd+/ |
| Sisentää | **Muokkaa > Muotoile > Sisennä** | Ctrl+Alt+I | Cmd+Option+I |
| Muotoilla uudelleen | **Muokkaa > Muotoile > Muotoile uudelleen** | Ctrl+Alt+L | Cmd+Option+L |
| Näyttää pikakorjaukset | Hehkulamppu | Alt+Enter | Option+Enter |
| Taittaa tai avata kohdistimen lohkon | **Muokkaa > Taittaminen > Taita tai avaa** | Ctrl+. | Cmd+. |
| Taittaa tai avata kaikki lohkot | **Muokkaa > Taittaminen > Taita tai avaa kaikki** | Ctrl+Vaihto+Num - | Cmd+Vaihto+Num - |
| Taittaa metodien rungot | **Muokkaa > Taittaminen > Näytä vain määritelmät** | Ctrl+Vaihto+P | Cmd+Vaihto+P |

### Haku ja siirtyminen {#rider-search-and-navigation}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Etsiä | **Haku > Etsi** | Ctrl+Vaihto+F | Cmd+Vaihto+F |
| Etsiä seuraavan osuman | **Haku > Etsi seuraava** | F3 | F3 |
| Korvata | **Haku > Korvaa** | Ctrl+R; Ctrl+Vaihto+R | Cmd+R; Cmd+Vaihto+R |
| Siirtyä riville, tyyppiin tai tiedostoon | **Haku > Siirry** | Ctrl+G; Ctrl+N; Ctrl+Vaihto+N | Cmd+G; Cmd+N; Cmd+Vaihto+N |
| Siirtyä määritelmään | **Haku > Siirry määritelmään** | Ctrl+B | Cmd+B |
| Siirtyä tyypin määritelmään | **Siirry tyypin määritelmään** | Ctrl+Vaihto+B | Cmd+Vaihto+B |
| Etsiä kaikki käyttökohdat | **Haku > Etsi viittaukset** | Alt+F7 | Option+F7 |
| Siirtyä toteutukseen | **Haku > Siirry toteutukseen** | Ctrl+Alt+B | Cmd+Option+B |
| Etsiä johdetut symbolit | **Haku > Etsi johdetut symbolit** | F6 | F6 |
| Etsiä kantasymbolit | **Haku > Etsi kantasymbolit** | Ctrl+U | Cmd+U |
| Siirtyä vastaavaan sulkeeseen | **Haku > Siirry vastaavaan sulkeeseen** | Ctrl+Vaihto+M | Cmd+Vaihto+M |
| Siirtyä taaksepäin, siirtyä eteenpäin | **Siirry taaksepäin**, **Siirry eteenpäin** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Nimetä symbolin uudelleen | **Haku > Nimeä uudelleen** | Vaihto+F6 | Vaihto+F6 |
| Lisätä tai poistaa kirjanmerkin | **Haku > Lisää tai poista kirjanmerkki** | F11 | F11 |

### Koostaminen ja virheenkorjaus {#rider-building-and-debugging}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Koostaa ratkaisun | **Koosta > Koosta ratkaisu** | Ctrl+F9 | Cmd+F9 |
| Pysäyttää käynnissä olevan koonnin | **Koosta > Keskeytä koonti** | Pause | Pause |
| Suorittaa tai jatkaa pysähdyksen jälkeen | **Virheenkorjaus > Suorita**, **Jatka virheenkorjausta** | Vaihto+F9 / F9 | Vaihto+F9 / F9 |
| Suorittaa ilman virheenkorjainta | **Virheenkorjaus > Suorita ilman virheenkorjausta** | Vaihto+F10 | Vaihto+F10 |
| Suorittaa viimeisimmän koonnin | **Virheenkorjaus > Suorita viimeisin koontiversio** | Ctrl+Vaihto+F5 | Cmd+Vaihto+F5 |
| Pysäyttää ohjelman | **Virheenkorjaus > Pysäytä prosessi** | Ctrl+F2 | Cmd+F2 |
| Liittyä käynnissä olevaan ohjelmaan | **Virheenkorjaus > Liity prosessiin** | Ctrl+Alt+F5 | – |
| Askeltaa yli, sisään, ulos | **Virheenkorjaus > Askella yli**, **Askella sisään**, **Askella ulos** | F8 / F7 / Vaihto+F8 | F8 / F7 / Vaihto+F8 |
| Askeltaa yhteen rivin kutsuista | **Askella tiettyyn kutsuun** | Vaihto+F7 | Vaihto+F7 |
| Lisätä tai poistaa keskeytyskohdan | **Virheenkorjaus > Lisää tai poista keskeytyskohta** | Ctrl+F8 | Cmd+F8 |
| Suorittaa kohdistimen riville virheenkorjauksen aikana (versiosta 6.0.1 alkaen) | **Suorita kohdistimeen asti** | Alt+F9 | Option+F9 |
| Suorittaa kohdistimen riville ja ohittaa keskeytyskohdat | **Pakota suoritus kohdistimeen** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Tarkastella arvoa, kun ohjelma on pysäytetty | **Quick Watch** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Lähettää koodia [C# tai F# Interactiveen](interactive.md) | **Muokkaa > Lähetä C# Interactiveen**, **Lähetä F# Interactiveen** | Ctrl+\\ | Cmd+\\ |
| Tarkkailla lauseketta | **Virheenkorjaus > Lisää tarkkailulauseke** | Ctrl+F7 | Cmd+F7 |

### Ikkunat ja paneelit {#rider-windows-and-pads}

| Mitä haluat tehdä | Komento | Windows, Linux | macOS |
|---|---|---|---|
| Näyttää Ominaisuudet-paneelin | **Näytä > Ominaisuudet** | F4 | F4 |
| Näyttää Projektit-paneelin | **Näytä > Projektit** | Alt+1 | Cmd+1 |
| Näyttää Tuloste-paneelin | **Näytä > Tuloste** | Alt+4 | Cmd+4 |
| Näyttää Jäsennys-paneelin | **Näytä > Jäsennys** | Alt+7 | Cmd+7 |
| Näyttää Virheluettelon | **Näytä > Virheluettelo** | Alt+6 | Cmd+6 |
| Näyttää Hakutulokset-paneelin | **Näytä > Työkalut > Hakutulokset** | Alt+3 | Cmd+3 |
| Näyttää Kirjanmerkit-paneelin | **Näytä > Työkalut > Kirjanmerkit** | Vaihto+F11 | Vaihto+F11 |
| Näyttää Yksikkötestit-paneelin | **Näytä > Työkalut > Yksikkötestit** | Alt+Vaihto+8 | Cmd+Vaihto+8 |
| Näyttää Git-muutokset-paneelin | **Näytä > Git-muutokset** | Alt+0 | Cmd+0 |
| Avata Git Workbenchin | **Git Workbench** | Alt+9 | Cmd+9 |
| Näyttää virheenkorjaimen paneelit: Keskeytyskohdat, Kutsupino, Säikeet | **Näytä > Virheenkorjaus** | Ctrl+Vaihto+F8 / – / – | Cmd+Vaihto+F8 / – / – |
| Näyttää terminaalin | **Näytä > Terminaali** | Alt+F12 | Option+F12 |
| Käynnistää toisen terminaalin | **Näytä > Uusi terminaali** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Siirtyä seuraavaan tai edelliseen välilehteen | **Ikkuna > Seuraava ikkuna**, **Edellinen ikkuna** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Vaihto+Tab | Option+Right; Control+Tab / Option+Left; Control+Vaihto+Tab |
| Pitää esikatseluvälilehden auki | **Ikkuna > Pidä välilehti auki** | Ctrl+Alt+Home | Cmd+Option+Home |
| Avata asetukset | **Työkalut > Asetukset** | Ctrl+Alt+S | Cmd+Option+S |
| Asiayhteysohje | **Ohje > Asiayhteysohje** | F1 | F1 |
| Ohjeaiheet | **Ohje > Ohjeaiheet** | Alt+F1 | Option+F1 |

## macOS {#macos}

Taulukoiden macOS-sarakkeessa näppäimet on nimetty kuten Macissa. Control-näppäin toimii siellä, missä Command toimii, joten näppäin, jonka Command-yhdistelmän macOS pitää itsellään, on kirjoitettu Controlilla.

- F-näppäimet ohjaavat Macia, kunnes pidät Fn-näppäintä painettuna tai otat macOS:n näppäimistöasetuksissa käyttöön asetuksen **Käytä näppäimiä F1, F2 jne. tavallisina funktionäppäiminä**.
- macOS näyttää työpöydän F11-näppäimellä. Vaihda näppäin näppäimistöasetuksissa tai anna komennolle toinen näppäin.
- Mac-näppäimistössä ei ole Pause- eikä Break-näppäintä.

## Linux {#linux}

Linuxissa on samat näppäimet kuin Windowsissa. Työpöytäympäristö voi siepata näppäimen ennen kuin OpenDevelop saa sen. Esimerkiksi Ubuntussa Ctrl+Alt+T avaa päätteen, Ctrl+Alt+L voi lukita näytön, Ctrl+Alt+F10 ei tule perille, Ctrl+Alt+Left ja Ctrl+Alt+Right voivat vaihtaa työtilaa, ja Alt+F7, Alt+F8 ja Alt+F10 siirtävät, muuttavat kokoa ja suurentavat ikkunoita. Anna komennolle toinen näppäin kohdassa **Työkalut > Asetukset > Yleiset > Näppäimistö** tai vaihda työpöydän näppäin.

## Windows {#windows}

AltGr ja kirjain kirjoittavat aina merkkinsä. Käytä Ctrl+Alt-pikanäppäimissä vasenta Alt-näppäintä.
