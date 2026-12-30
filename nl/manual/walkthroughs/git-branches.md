<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Branches mergen in Git

Werk op twee branches, merge ze en los een conflict op.

Dit is de rondleiding **Branches mergen in Git** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan. In de webversie is deze er niet.

## 1. Een opslagplaats openen om te oefenen {#open}

Open een oplossing in een Git-opslagplaats waarin u dingen kunt uitproberen en waarin alles is gecommit. De rondleiding "Versies bewaren met Git" laat zien hoe u er een maakt.

## 2. Een branch maken {#branch}

Klik met de rechtermuisknop op de nieuwste commit, kies "Branch maken" en noem de branch idea. OpenDevelop toont in de grafiek op welke branch u bent.

Knop in de IDE: **Git Workbench openen**

## 3. Op de branch committen {#first}

Zorg dat idea is uitgecheckt. Is dat niet zo, dubbelklik dan in de grafiek op de naam. Wijzig één regel van een bestand, sla het op en commit het in het venster "Git-wijzigingen".

Markeer deze stap daarna als voltooid.

## 4. Dezelfde regel op de hoofdbranch wijzigen {#second}

Dubbelklik in de grafiek op de naam van de hoofdbranch. Het bestand heeft weer de oude tekst. Wijzig dezelfde regel op een andere manier, sla het bestand op en commit het.

Markeer deze stap daarna als voltooid.

## 5. Mergen {#merge}

Klik in de grafiek met de rechtermuisknop op idea en kies "Mergen in huidige branch". Beide branches hebben dezelfde regel gewijzigd, dus Git kan niet kiezen en het venster "Git-wijzigingen" toont een conflict. Met "Afbreken" zou u teruggaan naar de toestand van daarvoor.

Markeer deze stap daarna als voltooid.

## 6. Het conflict oplossen {#resolve}

Dubbelklik op het bestand in het venster "Git-wijzigingen". De twee versies staan bovenaan en het resultaat staat eronder. Kies "Links", "Rechts" of "Beide", of schrijf de regel zelf. Kies daarna "Als opgelost markeren" en vervolgens "Doorgaan" in het venster "Git-wijzigingen".

Markeer deze stap daarna als voltooid.

## 7. Het resultaat bekijken {#look}

De grafiek laat zien hoe de twee branches samenkomen. U hebt idea niet meer nodig: klik met de rechtermuisknop op de naam om de branch te verwijderen. Uw commits blijven bestaan.

Knop in de IDE: **Git Workbench openen**

## Meer lezen {#read-more}

- [Git](../../../manual/git.md)
