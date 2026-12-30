<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Säilytä versiot Gitillä

Katso, mitä olet muuttanut, tee siitä commit ja löydä se uudelleen historiasta.

Tämä on IDE:n opastus **Säilytä versiot Gitillä**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt.

## 1. Avaa repository {#open}

Avaa ratkaisu, jonka kansio on Git-repository. Jos ratkaisu on uusi, suorita ensin nämä komennot Terminaali-paneelissa:

```bash
git init
dotnet new gitignore
```

## 2. Muuta tiedostoa {#change}

Muuta muutamaa riviä editorissa ja tallenna tiedosto. Marginaali näyttää, mitkä rivit ovat uusia tai muuttuneita.

## 3. Katso muutoksiasi {#changes}

Git-muutokset-paneeli luettelee muuttamasi tiedostot. Kaksoisnapsauta tiedostoa verrataksesi sitä viimeisimpään committiin.

Painike IDE:ssä: **Näytä Git-muutokset**

## 4. Tee commit {#commit}

Lisää Git-muutokset-paneelissa yhteen kuuluvat tiedostot valmisteltuihin pluspainikkeella. Kirjoita lyhyesti, mitä teit, ja valitse "Commit". Merkitse sitten tämä vaihe tehdyksi.

## 5. Katso historiaa {#history}

Git Workbench näyttää kaikki commitit ja haarat. Valitse commit nähdäksesi, mitä se muutti.

Painike IDE:ssä: **Avaa Git Workbench**

## 6. Työskentele haarassa {#branch}

Haarassa voit kokeilla jotakin koskematta pääversioon. Napsauta Git Workbenchissä uusinta committia hiiren kakkospainikkeella ja luo haara. Palaa toiseen haaraan kaksoisnapsauttamalla sen nimeä. Merkitse sitten tämä vaihe tehdyksi.

## Lue lisää {#read-more}

- [Git](../../../manual/git.md)
