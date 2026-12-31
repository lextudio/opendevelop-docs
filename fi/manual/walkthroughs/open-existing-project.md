<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Avaa projekti, joka sinulla jo on

Tuo ratkaisu tai kansio toisesta editorista ja sitten koosta ja suorita ohjelma.

Tämä on IDE:n opastus **Avaa projekti, joka sinulla jo on**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt. Sitä ei ole verkkoversiossa.

## 1. Avaa se {#open}

Valitse ratkaisu (.sln tai .slnx) tai projektitiedosto. OpenDevelop käyttää SDK-tyylisiä projekteja: niiden ensimmäinen rivi nimeää Sdk:n. Vanhemmat projektit on ensin muunnettava.

Painike IDE:ssä: **Avaa projekti tai ratkaisu**

## 2. Päätä, luotatko siihen {#trust}

Projektin koonti voi suorittaa koodia sen kansiosta, joten OpenDevelop kysyy ensin. Valitse "Luota kansioon", jos tiedät, mistä koodi on peräisin. Rajoitetussa tilassa voit lukea ja muokata mutta et koostaa tai suorittaa. Työkalut > Työtilan luottamus muuttaa päätöksesi. Merkitse sitten tämä vaihe tehdyksi.

## 3. Koosta se {#build}

Paina F8. Jos jokin on vialla, Virheluettelo-paneeli luettelee sen; siirry paikkaan kaksoisnapsauttamalla riviä. Jos .NET SDK puuttuu tai on väärä, valitse toinen kohdassa Työkalut > Asetukset > .NET SDK. Merkitse sitten tämä vaihe tehdyksi.

## 4. Suorita se {#run}

Jos ratkaisussa on useita ohjelmia, napsauta käynnistettävää Projektit-paneelissa hiiren kakkospainikkeella ja valitse "Aseta käynnistysprojektiksi". Paina sitten F5.

Painike IDE:ssä: **Aloita virheenkorjaus**

## 5. Tai avaa kansio {#folder}

Tiedosto > Avaa > Avaa kansio avaa kansion ilman ratkaisua, kuten muutkin editorit. Projektit-paneeli näyttää sen tiedostot, ja tiedoston .vscode/launch.json Node.js-ohjelman tai verkkosivun voi käynnistää. Merkitse sitten tämä vaihe tehdyksi.

## 6. Jatka tästä {#more}

Käyttöohje kertoo lisää ratkaisuista, kansioista ja vanhemmista projekteista.

[Avaa käyttöohje](../projects.md)

## Lue lisää {#read-more}

- [Ensimmäinen projektisi](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
