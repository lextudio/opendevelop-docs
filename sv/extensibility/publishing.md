# Paketering och publicering

Tillägg publiceras som `.odaddin`-filer på GitHub Releases. Det finns ingen registrering och inget centralt godkännande.

Tillägg kräver OpenDevelop 6.0.0 eller senare, så ange det i din README och i versionsinformationen.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Publicera ett tillägg](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Skapa paketet {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Resultatet är `bin/odaddin/<project name>.odaddin`. Versionen skrivs till manifestet åt dig. Den måste vara en [semantisk version](https://semver.org/) som `1.2.3` eller `1.2.3-rc.1`.

För att testa paketet väljer du **Installera från arkivfil...** i Tilläggshanteraren.

## Publicera det {#publish-it}

Skapa en utgåva i en **publik** GitHub-lagringsplats. Dess tagg är `v` följt av paketets version:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Taggen och versionen i paketet måste stämma överens. Annars installerar OpenDevelop det inte.
- Behåll samma filnamn i varje utgåva. OpenDevelop använder det för att känna igen tillägget.
- En utgåva kan innehålla flera tillägg. De delar då dess version.
- Markera testversioner som förhandsutgåvor. En slutlig utgåva av OpenDevelop visar dem endast när **Visa förhandsversioner** är markerat i Tilläggshanteraren.

## Så installerar användarna det {#how-users-install-it}

Användarna lägger till din lagringsplats, som `owner/repo`, under **Verktyg > Inställningar > Tillägg > Betrodda lagringsplatser**. Därefter erbjuder Tilläggshanteraren dina tillägg och deras uppdateringar. Berätta för användarna varför de kan lita på dig, eftersom ett tillägg körs med alla deras rättigheter, även i en egen process.

## Andra sätt att publicera {#other-ways-to-publish}

Användbara tillägg under MIT-licensen kan föreslås för [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), som är betrodd som standard. Föreslå ett med ett ärende av typen ”New add-in proposal” i [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Godkännande garanteras inte. [OpenDevelops bidragsguide](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) jämför alternativen.
