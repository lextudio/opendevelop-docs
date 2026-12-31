# Pakke og publisere

Utvidelser publiseres som `.odaddin`-filer på GitHub Releases. Det kreves ingen registrering og ingen sentral godkjenning.

Utvidelser krever OpenDevelop 6.0.0 eller nyere, så oppgi det i README-filen og utgivelsesmerknadene.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Publiser et tillegg](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Opprette pakken {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Resultatet er `bin/odaddin/<project name>.odaddin`. Versjonen skrives til manifestet for deg. Den må være en [semantisk versjon](https://semver.org/), for eksempel `1.2.3` eller `1.2.3-rc.1`.

For å teste pakken velger du **Installer fra arkiv** i Tilleggsadministrasjon.

## Publisere den {#publish-it}

Opprett en utgivelse i et **offentlig** GitHub-repositorium. Taggen er `v` etterfulgt av versjonen til pakken:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Taggen og versjonen i pakken må stemme overens. Ellers installerer ikke OpenDevelop den.
- Hold filnavnet likt i alle utgivelser. OpenDevelop bruker det til å kjenne igjen utvidelsen.
- Én utgivelse kan inneholde flere utvidelser. De har da samme versjon.
- Merk testversjoner som forhåndsutgivelser. En endelig utgivelse av OpenDevelop viser dem bare når **Vis forhåndsutgivelser** er krysset av i Tilleggsadministrasjon.

## Slik installerer brukerne den {#how-users-install-it}

Brukerne legger til repositoriet ditt, som `owner/repo`, under **Verktøy > Alternativer > Tillegg > Klarerte repositorier**. Deretter tilbyr Tilleggsadministrasjon utvidelsene dine og oppdateringer til dem. Fortell brukerne hvorfor de kan stole på deg, for en utvidelse kjører med alle rettighetene deres, selv i sin egen prosess.

## Andre måter å publisere på {#other-ways-to-publish}

Nyttige utvidelser under MIT License kan foreslås for [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), som er klarert som standard. Foreslå en med en sak av typen «New add-in proposal» i [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Godkjenning er ikke garantert. [Bidragsveiledningen for OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) sammenligner alternativene.
