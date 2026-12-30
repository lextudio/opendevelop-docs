<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Yhdistä haaroja Gitissä

Työskentele kahdessa haarassa, yhdistä ne ja ratkaise konflikti.

Tämä on IDE:n opastus **Yhdistä haaroja Gitissä**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Avaa repository harjoittelua varten {#open}

Avaa ratkaisu Git-repositoryssa, jossa voit kokeilla asioita ja jossa kaikki on commitoitu. Opastus "Säilytä versiot Gitillä" näyttää, miten sellainen tehdään.

## 2. Luo haara {#branch}

Napsauta uusinta committia hiiren kakkospainikkeella, valitse "Luo haara" ja anna haaralle nimi idea. OpenDevelop näyttää kaaviossa, missä haarassa olet.

Painike IDE:ssä: **Avaa Git Workbench**

## 3. Tee commit haaraan {#first}

Varmista, että idea on nykyinen haara: ellei ole, kaksoisnapsauta sen nimeä kaaviossa. Muuta yhtä tiedoston riviä, tallenna tiedosto ja tee siitä commit Git-muutokset-paneelissa.

Merkitse sitten tämä vaihe tehdyksi.

## 4. Muuta samaa riviä päähaarassa {#second}

Kaksoisnapsauta päähaaran nimeä kaaviossa. Tiedostossa on taas vanha teksti. Muuta samaa riviä toisella tavalla, tallenna ja tee commit.

Merkitse sitten tämä vaihe tehdyksi.

## 5. Yhdistäminen {#merge}

Napsauta idea-haaraa kaaviossa hiiren kakkospainikkeella ja valitse "Yhdistä nykyiseen haaraan". Molemmat haarat muuttivat samaa riviä, joten Git ei voi päättää, ja Git-muutokset-paneeli näyttää konfliktin. "Keskeytä" palauttaisi lähtötilanteeseen.

Merkitse sitten tämä vaihe tehdyksi.

## 6. Ratkaise konflikti {#resolve}

Kaksoisnapsauta tiedostoa Git-muutokset-paneelissa. Ylhäällä ovat molemmat versiot ja alhaalla tulos. Valitse "Vasen", "Oikea" tai "Molemmat", tai kirjoita rivi itse. Valitse sitten "Merkitse ratkaistuksi" ja Git-muutokset-paneelissa "Jatka".

Merkitse sitten tämä vaihe tehdyksi.

## 7. Katso tulosta {#look}

Kaavio näyttää, miten haarat yhtyvät. Et enää tarvitse idea-haaraa: poista se napsauttamalla sen nimeä hiiren kakkospainikkeella. Commitisi säilyvät.

Painike IDE:ssä: **Avaa Git Workbench**

## Lue lisää {#read-more}

- [Git](../../../manual/git.md)
