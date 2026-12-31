# Pakkaaminen ja julkaiseminen

Laajennukset julkaistaan `.odaddin`-tiedostoina GitHub Releases -julkaisuissa. Rekisteröitymistä tai keskitettyä hyväksyntää ei ole.

Laajennukset vaativat OpenDevelop 6.0.0:n tai uudemman, joten mainitse se README-tiedostossasi ja julkaisutiedotteessasi.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Julkaise apuohjelma](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Luo paketti {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Tulos on `bin/odaddin/<project name>.odaddin`. Versio kirjoitetaan manifestiin puolestasi. Sen on oltava [semanttinen versio](https://semver.org/), kuten `1.2.3` tai `1.2.3-rc.1`.

Testaa paketti valitsemalla Apuohjelmien hallinnassa **Asenna arkistosta**.

## Julkaise se {#publish-it}

Luo julkaisu **julkiseen** GitHub-säilöön. Sen tagi on `v` ja sen perässä paketin versio:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Tagin ja paketin version on vastattava toisiaan. Muuten OpenDevelop ei asenna pakettia.
- Pidä tiedoston nimi samana joka julkaisussa. OpenDevelop tunnistaa laajennuksen sen avulla.
- Yksi julkaisu voi sisältää useita laajennuksia. Niillä on silloin sama versio.
- Merkitse testiversiot esiversioiksi. OpenDevelopin lopullinen julkaisu näyttää ne vain, kun Apuohjelmien hallinnassa on valittu **Näytä esiversiot**.

## Miten käyttäjät asentavat sen {#how-users-install-it}

Käyttäjät lisäävät säilösi muodossa `owner/repo` kohtaan **Työkalut > Asetukset > Apuohjelmat > Luotetut säilöt**. Sen jälkeen Apuohjelmien hallinta tarjoaa laajennuksesi ja niiden päivitykset. Kerro käyttäjille, miksi he voivat luottaa sinuun, koska laajennus toimii kaikilla heidän oikeuksillaan, myös omassa prosessissaan.

## Muita julkaisutapoja {#other-ways-to-publish}

Hyödyllisiä MIT-lisenssin alaisia laajennuksia voi ehdottaa [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)-säilöön, johon luotetaan oletuksena. Ehdota laajennusta "New add-in proposal" -issuella säilössä [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Hyväksyntää ei taata. [OpenDevelopin osallistumisopas](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) vertailee vaihtoehtoja.
