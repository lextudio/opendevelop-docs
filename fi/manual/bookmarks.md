# Kirjanmerkit

Kirjanmerkki merkitsee rivin, jolle haluat palata. **Kirjanmerkit**-paneeli luettelee ne kaikki, ja sen painikkeilla siirrytään yhdestä seuraavaan.

Näitä vaiheita kokeiltiin macOS:ssä OpenDevelop 5.9.8:lla sivun [Ensimmäinen OpenAvalon-ohjelmasi](../ui-framework/first-program.md) TipCalculator-esimerkillä. Kun tekstissä mainitaan 6.0, kokeilin asiaa uudelleen version 6.0.0 testiversiolla.

## Aseta kirjanmerkki {#set-a-bookmark}

Vie kohdistin riville ja paina Ctrl+K, Ctrl+K tai valitse **Haku > Lisää tai poista kirjanmerkki**. Kirjanmerkin kuvake ilmestyy marginaaliin rivinumeron vasemmalle puolelle. Poista se painamalla kahta näppäintä uudelleen samalla rivillä.

![Kaksi kirjanmerkkiä tiedostossa Tip.cs ja Kirjanmerkit-paneeli](../../manual/images/bookmarks.png)

Testissä kirjanmerkit asetettiin tiedoston `Tip.cs` riveille 10 ja 21 näppäimillä Ctrl+M, joka on version 6.0.0 näppäin. Kuvake näkyi rivillä 10, ja **Kirjanmerkit**-paneeli luetteli `Tip.cs @line 10` ja `Tip.cs @line 21`.

## Kirjanmerkit-paneeli {#the-bookmarks-pad}

Paneeli avataan Ikkuna-valikon **Työkalut**-kohdasta. Sen työkalurivillä on viisi painiketta, vasemmalta oikealle:

| Painike | Mitä se tekee |
|---|---|
| Lisää kirjanmerkin nykyiselle riville tai poistaa sen | Sama kuin Ctrl+K, Ctrl+K. |
| Siirtyy edelliseen kirjanmerkkiin | Siirtää kohdistimen edelliseen kirjanmerkkiin. |
| Siirtyy seuraavaan kirjanmerkkiin | Siirtää kohdistimen seuraavaan kirjanmerkkiin. |
| Poista kirjanmerkki | Poistaa valitun kirjanmerkin. |
| Poista kaikki kirjanmerkit kaikista puskureista | Poistaa jokaisen kirjanmerkin kaikista avoimista tiedostoista. |

Kun kohdistin oli rivillä 1, **Siirtyy seuraavaan kirjanmerkkiin** siirsi sen riville 10 ja sitten riville 21, ja **Siirtyy edelliseen kirjanmerkkiin** siirsi sen takaisin riville 10. Tilarivi näytti rivin. **Poista kirjanmerkki** poisti valitun kirjanmerkin ja säilytti toisen. **Poista kaikki kirjanmerkit kaikista puskureista** tyhjensi luettelon. Näppäin rivillä, jolla oli jo kirjanmerkki, poisti sen.

Kun lisäsin versiossa 6.0 kolme riviä tiedoston alkuun, marginaalin kuvake siirtyi alaspäin rivinsä mukana. **Kirjanmerkit**-paneeli seurasi: riveillä 12 ja 21 olleet kirjanmerkit näkyivät muokkauksen jälkeen muodossa `@line 15` ja `@line 24`. Versiossa 5.9.8 paneeli säilytti vanhat rivinumerot. Testissä paneeli luetteli myöhemmän rivin ensin, `@line 21` ennen `@line 12` ja `@line 24` ennen `@line 15`. Paneelin kohdan kaksoisnapsauttamista ei kokeiltu tällaisen muokkauksen jälkeen.

**Haku**-valikossa on samat komennot: **Lisää tai poista kirjanmerkki**, **Edellinen kirjanmerkki**, **Seuraava kirjanmerkki** ja **Poista kaikki kirjanmerkit**. Version 6.0.1 oletusnäppäinkaaviossa edellinen kirjanmerkki on Ctrl+K, Ctrl+P ja seuraava Ctrl+K, Ctrl+N. En ole kokeillut näitä kahta näppäintä.
