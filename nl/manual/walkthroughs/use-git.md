<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Versies bewaren met Git

Bekijk wat u hebt gewijzigd, commit het en vind het terug in de geschiedenis.

Dit is de rondleiding **Versies bewaren met Git** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan.

## 1. Een opslagplaats openen {#open}

Open een oplossing waarvan de map een Git-opslagplaats is. Voer voor een nieuwe oplossing eerst deze opdrachten uit in het venster "Terminal":

```bash
git init
dotnet new gitignore
```

## 2. Een bestand wijzigen {#change}

Wijzig enkele regels in de editor en sla het bestand op. De marge laat zien welke regels nieuw of gewijzigd zijn.

## 3. Uw wijzigingen bekijken {#changes}

Het venster "Git-wijzigingen" toont de gewijzigde bestanden. Dubbelklik op een bestand om het met de laatste commit te vergelijken.

Knop in de IDE: **Git-wijzigingen weergeven**

## 4. Committen {#commit}

Stage in het venster "Git-wijzigingen" met de plusknop de bestanden die bij elkaar horen. Schrijf in een paar woorden wat u hebt gedaan en kies "Committen". Markeer deze stap daarna als voltooid.

## 5. De geschiedenis bekijken {#history}

Git Workbench toont alle commits en branches. Selecteer een commit om te zien wat die heeft gewijzigd.

Knop in de IDE: **Git Workbench openen**

## 6. Op een branch werken {#branch}

Op een branch kunt u iets proberen zonder de hoofdversie aan te raken. Klik in Git Workbench met de rechtermuisknop op de nieuwste commit en maak een branch. Dubbelklik op de naam van een andere branch om daarnaar terug te gaan. Markeer deze stap daarna als voltooid.

## Meer lezen {#read-more}

- [Git](../../../manual/git.md)
