# Fontit, värit ja teemat

## IDE:n teema {#theme-of-the-ide}

Valitse ikkunoiden ja valikkojen teema kohdassa **Työkalut > Asetukset > Yleiset > IDE-teema**: Visual Studio Vaalea, Tumma tai Sininen.

Ikkunan ja valintaikkunoiden otsikkorivit seuraavat teemaa Windowsissa. Windows 10:ssä ne ovat vain vaaleita tai tummia. Linuxissa ne seuraavat teemaa, jos työpöytäympäristö antaa ohjelman valita. En kokeillut tätä.

Myös macOS:ssä valintaikkunan otsikkorivi on teeman mukaan vaalea tai tumma.

macOS:ssä **Työkalut > Asetukset > Yleiset > macOS-ikkuna** määrää, onko valikko macOS:n valikkorivillä ja onko ikkuna läpikuultava.

## Kysymykset ja varoitukset {#message-boxes}

Kysymys- ja varoitusikkunat seuraavat teemaa. Vastaa kyllä–ei-kysymykseen painamalla Y tai N ja kopioi teksti, esimerkiksi virheilmoitusta varten, painamalla Ctrl+C. Escape peruuttaa, mutta kysymys, jossa on vain **Kyllä** ja **Ei**, pysyy avoinna. En ole vielä kokeillut tätä.

## Editorin fontti {#editor-font}

Valitse fontti ja sen koko kohdassa **Työkalut > Asetukset > Tekstieditori > Yleiset**. Samalta sivulta otetaan ligatuurit käyttöön. Editorin fontti ei muuta valikkoja eikä paneeleja.

Oletus on OpenMono, joka tulee OpenDevelopin mukana, joten sitä ei tarvitse asentaa. Terminaalilla on oma fontti kohdassa **Työkalut > Asetukset > Yleiset > Terminaali**.

Jos haluat käyttää toista fonttia, asenna se ensin käyttöjärjestelmään:

- Windows: valitse **Asenna** fonttitiedoston pikavalikosta.
- macOS: avaa tiedosto Fonttikirjassa.
- Linux: kopioi tiedosto kansioon `~/.local/share/fonts` ja suorita `fc-cache`.

Käynnistä OpenDevelop uudelleen, jos fonttia ei ole luettelossa. Valitse tasavälinen fontti, muuten koodin sarakkeet eivät kohdistu. Merkit, joita fontissa ei ole, kuten kiinalaiset merkit tai emojit, näytetään toisella fontilla.

Huomaa, että

- Windowsissa OpenDevelop käyttää ClearTypea.
- macOS:ssä OpenDevelop käyttää Core Textiä pienelle tekstille editorissa, valikoissa ja paneeleissa.
- Linuxissa OpenDevelop käyttää FreeTypeä. Jos järjestelmän FreeType-kirjasto puuttuu, OpenDevelop käyttää sisäänrakennettua hahmontajaa.

## Koodin värit {#colors-of-the-code}

**Työkalut > Asetukset > Tekstieditori > Syntaksiteema** valitsee koodin värit kaikissa tiedostoissa, joissa on värit, myös C#:ssa. Valitset yhden teeman vaaleille ja yhden tummille IDE-teemoille. Editori vaihtaa niiden välillä IDE:n mukana, ja uusi valinta tulee voimaan heti.

| Mihin | Teemat |
|---|---|
| Vaaleat IDE-teemat | AtomOneLight, HighContrastLight, Light, LightPlus (oletus), QuietLight, SolarizedLight, VisualStudioLight |
| Tumma IDE-teema | Abbys, AtomOneDark, Dark, DarkPlus (oletus), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Teema värittää myös nimet, jotka kielipalvelu tuntee, kuten luokat, metodit, parametrit ja kentät.

### Omat syntaksiteemat {#your-own-syntax-themes}

Mukautetut syntaksiteemat ovat uutta versiossa 6.0.0. Ne ovat sivulla **Työkalut > Asetukset > Tekstieditori > Mukautetut syntaksiteemat**. Jokaisella teemalla on nimi, ja se säilytetään, kunnes poistat sen. Se näkyy kohdassa **Syntaksiteema** nimellä "*name* (custom)", vaalealla tai tummalla puolella.

Kun haluat muuttaa joitakin värejä teemasta, josta pidät:

1. Valitse teema kohdassa **Syntaksiteema**.
2. Valitse sivulla **Mukautetut syntaksiteemat** komento **Kopioi nykyinen...** ja anna kopiolle nimi.
3. Valitse **Muokkaa värejä...**. Jokaisella kohdalla, kuten kommentilla, avainsanalla tai luokan nimellä, on väri (`#RRGGBB`), **Lihavoitu**-valintaruutu ja **Reset**. Tyhjä väri säilyttää teeman värin.
4. Valitse kopio kohdassa **Syntaksiteema**.

Kun haluat tuoda teeman toisesta editorista, valitse sivulla **Mukautetut syntaksiteemat** komento **Tuo...** ja anna teemalle nimi. Jokainen tuonti luo uuden teeman. Tuonti hyväksyy seuraavat:

| Tiedosto | Huomautukset |
|---|---|
| Visual Studion `.vssettings` | Koodin värit. Plain Text -kohdan taustaväri ratkaisee, onko teema vaalea vai tumma. Automaattiseksi asetetut värit saadaan Visual Studion vaaleasta tai tummasta teemasta. |
| Visual Studion `.vstheme` | Vain Text Editor -värit. Muodossa ei ole lihavointia, joten mikään ei ole lihavoitua. |
| VS Coden väriteema `.json` | Sen `type` ratkaisee, onko teema vaalea vai tumma. Koodin laji, jolle teema ei anna väriä, saa Light+- tai Dark+-teeman värin, ei tavallisen tekstin väriä. |

VS Code -laajennusta (`.vsix`) ei lueta. Pura se ja tuo `.json`-tiedosto sen `themes`-kansiosta. Myöskään `.tmTheme`-tiedostoa ei lueta.

**Nimeä uudelleen** ja **Poista** ovat samalla sivulla; poistaminen kysyy ensin vahvistuksen. Jos poistat käytössä olevan teeman, editori palaa teemaan LightPlus tai DarkPlus.

Nämä vaiheet tarkistettiin version 6.0.0 testiversiolla macOS:ssä IDE:n automaation kautta, ei käsin. Itse **Muokkaa värejä** -ikkunaa ei avattu.

**Työkalut > Asetukset > Tekstieditori > Korostus** muuttaa koodin ympärillä olevia värejä: taustaa ja tavallista tekstiä, valintaa, rivinumeroita, merkintöjä ja sarakeviivainta. Sen tuontipainike ottaa nämä värit Visual Studion `.vssettings`-tiedostosta ja ohittaa koodin värit. Tuontia ei kokeiltu.

Nämä asetukset muuttavat vain värejä. Täydennys, virheet ja siirtyminen eivät riipu niistä.

## Jos tiedostossa ei ole värejä {#if-a-file-has-no-colors}

Tiedoston kieli tunnistetaan sen tunnisteesta, joten tarkista se ensin. Rajoitetussa tilassa olevassa ratkaisussa on vain perusväritys; katso [Ensimmäinen projektisi](first-project.md#open-a-project-you-already-have).
