<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Kirjoita yksinkertainen apuohjelma

Lisää oma komento OpenDevelopin Työkalut-valikkoon.

Tämä on IDE:n opastus **Kirjoita yksinkertainen apuohjelma**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Luo apuohjelmaprojekti {#create}

Valitse "OpenDevelop Extension", anna nimi ja luo ratkaisu.

Painike IDE:ssä: **Uusi ratkaisu**

## 2. Tutustu komentoon {#look}

Avaa HelloCommand.cs Projektit-paneelista. \[Contribution\] kertoo koonnille, että luokka lisää IDE:hen jotakin. CommandConfiguration sisältää komennon nimen ja valikon. ExecuteCommandAsync suoritetaan, kun käyttäjä valitsee komennon.

## 3. Muuta viesti {#change}

Korvaa ExecuteCommandAsync-metodissa "Hello from" omalla tekstilläsi.

## 4. Kokeile apuohjelmaa {#run}

Paina F5. Toinen OpenDevelop käynnistyy apuohjelmasi ja omien asetustensa kanssa. Valitse komentosi sen Työkalut-valikosta.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 5. Tutki apuohjelmaa virheenkorjaimella {#breakpoint}

Aseta keskeytyskohta napsauttamalla marginaalia sen rivin vasemmalla puolella, joka alkaa "string document", ja valitse komentosi uudelleen toisessa OpenDevelopissa. Ensimmäinen näyttää, mihin se pysähtyi.

## 6. Jatka tästä {#more}

Opas näyttää, miten lisätään työkaluikkunoita, asetuksia, editorin toimintoja ja tekstejä usealla kielellä ja miten apuohjelma julkaistaan.

[Avaa opas](../../../extensibility/getting-started.md)
