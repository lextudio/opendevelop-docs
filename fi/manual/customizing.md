# Valikot ja työkalurivit

Voit näyttää ja piilottaa työkalurivejä, tehdä omia ja muuttaa sitä, mitä valikoissa ja työkaluriveillä on. Tämä on uutta OpenDevelop 6.0.1:ssä. Se on työpöytäversiota varten; verkko-, Android- ja iPad-versioissa sitä ei ole.

## Avaa Mukauta-ikkuna {#open}

Tapoja on kolme:

- Valitse **Työkalut > Mukauta...**.
- Napsauta työkaluriviä tai valikkoriviä hiiren kakkospainikkeella ja valitse **Mukauta...**.
- Napsauta pääikkunan työkalurivin lopussa olevaa nuolta, valitse **Lisää tai poista painikkeita** ja sitten **Mukauta...**.

Muutos tehdään heti, joten **Peruuta**-painiketta ei ole. Sulje ikkuna **Sulje**-painikkeella.

## Näytä, piilota ja lisää työkalurivejä {#toolbars}

Välilehti **Työkalurivit** luettelee työkalurivit. Työkalurivin valintaruutu näyttää tai piilottaa sen.

- **Uusi...** tekee oman työkalurivin.
- **Nimeä uudelleen...** ja **Poista** on tarkoitettu omille työkaluriveillesi.
- **Reset** palauttaa muuttamasi IDE:n työkalurivin. Se kysyy ensin vahvistuksen.

Paneelien työkalurivit eivät ole tässä luettelossa, eikä niitä voi muuttaa.

## Muuta valikkoja ja työkalurivejä {#commands}

Valitse välilehdellä **Komennot**, mitä muutat: **Valikkorivi** valikkoriveineen tai jokin sen alivalikoista tai **Toolbar** jonkin työkalurivin kanssa. Luettelo näyttää, mitä siinä on.

| Painike | Mitä se tekee |
|---|---|
| **Lisää komento...** | Lisää komennon valitun kohdan eteen. Valitse se luokasta tai hae sitä. |
| **Poista** | Poistaa valitun kohdan. |
| **Siirrä ylös**, **Siirrä alas** | Siirtää valittua kohtaa. |
| **Aloita ryhmä** | Lisää erotinviivan valitun kohdan eteen tai poistaa sen. |
| **Palauta kaikki** | Palauttaa kaikki valikot ja työkalurivit ja poistaa omat työkalurivisi. Se kysyy ensin vahvistuksen. |

Myös Delete-näppäin poistaa valitun kohdan, ja Alt yhdessä ylä- tai alanuolinäppäimen kanssa siirtää sitä.

Voit lisätä päävalikon, pääikkunan työkalurivien ja työkaluikkunoiden komentoja. Pikavalikkojen komentoja ei tarjota.

Valikosta tai työkaluriviltä poistamasi komento säilyttää pikanäppäimensä. Muuta pikanäppäimiä valitsemalla **Näppäimistö...**, joka avaa kohdan **Työkalut > Asetukset > Näppäimistö**. Katso [Pikanäppäimet](shortcuts.md).

## Yhden työkalurivin painikkeet {#add-or-remove-buttons}

Kun haluat muuttaa yhtä työkaluriviä nopeasti, napsauta sen lopussa olevaa nuolta ja valitse **Lisää tai poista painikkeita**. Valintamerkki näyttää, mitä työkalurivillä on. Luettelo pysyy auki, joten voit muuttaa useita painikkeita.

## Siirrä työkaluriviä {#move}

Vedä työkaluriviä sen vasemman pään tarttumakohdasta. Voit sijoittaa sen mihin tahansa rivillä, myös ensimmäiseksi, tai omalle rivilleen.

## Jos kaikki on piilotettu {#get-back}

Napsauta valikkorivin riviä hiiren kakkospainikkeella ja valitse **Mukauta...**. Tämä toimii myös, kun kaikki työkalurivit on piilotettu ja kaikki valikot ovat tyhjiä.

## Missä muutokset säilytetään {#where}

Muutoksesi ovat tiedostossa `CommandBars.xml` [asetuskansiossa](windows.md#where-layouts-are-stored). Se sisältää vain sen, mikä poikkeaa IDE:n oletuksesta, joten myöhempi versio voi lisätä omia komentojaan.
