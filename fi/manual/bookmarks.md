# Kirjanmerkit

Kirjanmerkki merkitsee rivin, jolle haluat palata. **Kirjanmerkit**-paneeli luettelee ne kaikki, ja sen painikkeilla siirrytään yhdestä seuraavaan.

Näitä vaiheita kokeiltiin macOS:ssä OpenDevelop 5.9.8:lla sivun [Ensimmäinen OpenAvalon-ohjelmasi](../ui-framework/first-program.md) TipCalculator-esimerkillä. Kun tekstissä mainitaan 6.0, kokeilin asiaa uudelleen version 6.0.0 testiversiolla.

## Aseta kirjanmerkki {#set-a-bookmark}

Vie kohdistin riville ja paina Ctrl+M tai valitse **Haku > Lisää tai poista kirjanmerkki**. Kirjanmerkin kuvake ilmestyy marginaaliin rivinumeron vasemmalle puolelle. Poista se painamalla Ctrl+M uudelleen samalla rivillä.

![Kaksi kirjanmerkkiä tiedostossa Tip.cs ja Kirjanmerkit-paneeli](../../manual/images/bookmarks.png)

Testissä kirjanmerkit asetettiin Ctrl+M:llä tiedoston `Tip.cs` riveille 10 ja 21. Kuvake näkyi rivillä 10, ja **Kirjanmerkit**-paneeli luetteli `Tip.cs @line 10` ja `Tip.cs @line 21`.

## Kirjanmerkit-paneeli {#the-bookmarks-pad}

Paneeli avataan Ikkuna-valikon **Työkalut**-kohdasta. Sen työkalurivillä on viisi painiketta, vasemmalta oikealle:

| Painike | Mitä se tekee |
|---|---|
| Lisää kirjanmerkin nykyiselle riville tai poistaa sen | Sama kuin Ctrl+M. |
| Siirtyy edelliseen kirjanmerkkiin | Siirtää kohdistimen edelliseen kirjanmerkkiin. |
| Siirtyy seuraavaan kirjanmerkkiin | Siirtää kohdistimen seuraavaan kirjanmerkkiin. |
| Poista kirjanmerkki | Poistaa valitun kirjanmerkin. |
| Poista kaikki kirjanmerkit kaikista puskureista | Poistaa jokaisen kirjanmerkin kaikista avoimista tiedostoista. |

Kun kohdistin oli rivillä 1, **Siirtyy seuraavaan kirjanmerkkiin** siirsi sen riville 10 ja sitten riville 21, ja **Siirtyy edelliseen kirjanmerkkiin** siirsi sen takaisin riville 10. Tilarivi näytti rivin. **Poista kirjanmerkki** poisti valitun kirjanmerkin ja säilytti toisen. **Poista kaikki kirjanmerkit kaikista puskureista** tyhjensi luettelon. Ctrl+M rivillä, jolla oli jo kirjanmerkki, poisti sen.

Kun lisäsin versiossa 6.0 kolme riviä tiedoston alkuun, marginaalin kuvake siirtyi alaspäin rivinsä mukana. **Kirjanmerkit**-paneeli seurasi: riveillä 12 ja 21 olleet kirjanmerkit näkyivät muokkauksen jälkeen muodossa `@line 15` ja `@line 24`. Versiossa 5.9.8 paneeli säilytti vanhat rivinumerot. Testissä paneeli luetteli myöhemmän rivin ensin, `@line 21` ennen `@line 12` ja `@line 24` ennen `@line 15`. Paneelin kohdan kaksoisnapsauttamista ei kokeiltu tällaisen muokkauksen jälkeen.

**Haku**-valikossa ovat samat komennot: **Lisää tai poista kirjanmerkki**, **Edellinen kirjanmerkki**, **Seuraava kirjanmerkki** ja **Poista kaikki kirjanmerkit**. Valikko näyttää Ctrl+pilkun ja Ctrl+pisteen edellistä ja seuraavaa kirjanmerkkiä varten. Versiossa 6.0 lähetin testityökalusta näppäilyinä Ctrl+pisteen kahdesti ja Ctrl+pilkun kerran, kun kohdistin oli kirjanmerkillisellä rivillä ja toinen kirjanmerkki oli sen alapuolella. Kohdistin ei siirtynyt toiseen kirjanmerkkiin; merkit `.` ja `,` kirjoittuivat tiedostoon. En voi sanoa, toimivatko näppäimet oikealla näppäimistöllä, koska testityökalu ei välttämättä lähetä niitä samalla tavalla kuin näppäimistö.
