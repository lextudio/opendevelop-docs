# Verpakken en publiceren

Extensies worden als `.odaddin`-bestanden gepubliceerd op GitHub Releases. Er is geen registratie en geen centrale goedkeuring.

Extensies hebben OpenDevelop 6.0.0 of later nodig, dus vermeld dat in uw README en releaseopmerkingen.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Een invoegtoepassing publiceren](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Het pakket maken {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Het resultaat is `bin/odaddin/<project name>.odaddin`. De versie wordt voor u naar het manifest geschreven. Het moet een [Semantic Version](https://semver.org/) zijn, zoals `1.2.3` of `1.2.3-rc.1`.

Kies **Installeren vanuit archief...** in Beheer van invoegtoepassingen om het pakket te testen.

## Publiceren {#publish-it}

Maak een release in een **openbare** GitHub-opslagplaats. De tag ervan is `v` gevolgd door de versie van het pakket:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- De tag en de versie in het pakket moeten overeenkomen. Anders installeert OpenDevelop het niet.
- Houd de bestandsnaam in elke release gelijk. OpenDevelop gebruikt die om de extensie te herkennen.
- Eén release kan meerdere extensies bevatten. Ze delen dan de versie.
- Markeer testversies als prereleases. Een definitieve release van OpenDevelop toont ze alleen wanneer **Prereleases weergeven** in Beheer van invoegtoepassingen is aangevinkt.

## Hoe gebruikers het installeren {#how-users-install-it}

Gebruikers voegen uw opslagplaats toe als `owner/repo` onder **Extra > Opties > Invoegtoepassingen > Vertrouwde opslagplaatsen**. Daarna biedt Beheer van invoegtoepassingen uw extensies en updates daarvan aan. Vertel gebruikers waarom ze u kunnen vertrouwen, want een extensie wordt met al hun rechten uitgevoerd, ook in een eigen proces.

## Andere manieren om te publiceren {#other-ways-to-publish}

Nuttige extensies onder de MIT-licentie kunnen worden voorgesteld voor [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), dat standaard wordt vertrouwd. Stel er een voor met een issue "New add-in proposal" in [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Goedkeuring is niet gegarandeerd. De [handleiding voor bijdragers van OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) vergelijkt de mogelijkheden.
