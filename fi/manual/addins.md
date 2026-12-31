# Apuohjelmat

Apuohjelmat lisäävät OpenDevelopiin ominaisuuksia, kuten suunnittelijan tai kielen. OpenDevelopin mukana tulee monia. **Apuohjelmien hallinta** asentaa niitä lisää, ja sillä voi myös päivittää ja poistaa niitä.

Avaa se valitsemalla **Työkalut > Apuohjelmien hallinta**.

![Apuohjelmien hallinta](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Julkaise apuohjelma](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Luettelot {#the-lists}

Hallinnassa on kolme luetteloa:

- **Asennetut** näyttää asentamasi apuohjelmat. Valitse **Näytä esiasennetut apuohjelmat**, niin näet myös OpenDevelopin mukana tulevat.
- **Saatavilla** näyttää apuohjelmat, jotka voit asentaa.
- **Päivitykset** näyttää asentamiesi apuohjelmien uudemmat versiot.

Rajaa luetteloa kirjoittamalla **Haku**-ruutuun.

## Asenna apuohjelma {#install-an-addin}

Valitse apuohjelma **Saatavilla**-luettelosta ja valitse **Asenna**. Kun haluat asentaa apuohjelman tiedostosta, valitse **Asenna arkistosta** ja sen `.odaddin`- tai `.addin`-tiedosto. Kun avaat `.odaddin`-tiedoston valitsemalla **Tiedosto > Avaa > Tiedosto**, OpenDevelop kysyy myös, asennetaanko se; en ole kokeillut tätä. Muutos tulee voimaan, kun käynnistät OpenDevelopin uudelleen. Apuohjelma kytketään pois komennolla **Poista käytöstä** ja poistetaan komennolla **Poista asennus**.

## Mistä apuohjelmat tulevat {#where-addins-come-from}

Hallinta luettelee apuohjelmat, jotka säilöt, joihin luotat, ovat julkaisseet GitHubissa. OpenDevelop 6.0 luottaa aluksi säilöön `lextudio/opendevelop-addins`. Lisää muita kohdassa **Työkalut > Asetukset > Apuohjelmat > Luotetut säilöt** muodossa `owner/repository`. Kohdassa **Työkalut > Asetukset > Apuohjelmat > Yleiset** voi ottaa käyttöön automaattisen päivitysten tarkistuksen.

Apuohjelma toimii OpenDevelopin sisällä kaikilla sinun oikeuksillasi, joten se voi tehdä kaiken, mitä sinäkin voit. Luota vain säilöihin, joiden tekijät tunnet.

Apuohjelmaa, joka ei tue järjestelmääsi, ei hyväksytä asennettaessa, ja ilmoitus nimeää tuetut järjestelmät.

## opendevelop-addins-säilön apuohjelmat {#addins-from-the-opendevelop-addins-repository}

Säilö `lextudio/opendevelop-addins` julkaisee apuohjelmat, jotka eivät kuulu OpenDevelop-pakettiin, kuten HTTP-asiakkaan, profiloijan, koodikattavuuden, C++-projektit ja Workflow Designerin. Ne ovat vähemmän vakaita ja saavat vähemmän tukea kuin OpenDevelopin mukana tulevat apuohjelmat. [Ylimääräiset apuohjelmat (esiversio)](extra-addins.md) luettelee ne ja kertoo, mitä niitä kokeiltaessa havaittiin.

## Kirjoita oma {#write-your-own}

Katso [laajennettavuusopas](../extensibility/README.md).
