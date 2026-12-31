# Git

OpenDevelop toont de Git-status van uw bestanden. Het heeft ook twee weergaven voor een opslagplaats:

- **[Git-wijzigingen](#stage-and-commit)** staget en commit uw wijzigingen.
- **[Git Workbench](#git-workbench)** toont de grafiek van alle commits en werkt met branches, tags en stash-vermeldingen.

Ze gebruiken de `git` van uw computer, met uw instellingen, uw aanmelding en uw hooks. Als OpenDevelop die niet vindt, [stelt u het pad in](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Versies bewaren met Git](walkthroughs/use-git.md), [Branches mergen in Git](walkthroughs/git-branches.md), [Werken met GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Wat het venster Projecten toont {#what-the-projects-pad-shows}

Wanneer de map van een oplossing een Git-opslagplaats is, heeft een bestand dat u hebt gewijzigd een klein markeringsteken op het pictogram in het venster **Projecten**.

![Een gewijzigd bestand gemarkeerd in het venster Projecten](../../manual/images/git.png)

## Gewijzigde regels in de editor {#changed-lines-in-the-editor}

In een bestand dat Git bijhoudt, markeert een balk in de marge links van de code de regels die van de laatste commit verschillen:

| Kleur | Betekenis |
|---|---|
| Groen | Regels die u hebt toegevoegd |
| Blauw | Regels die u hebt gewijzigd, en de regel boven regels die u hebt verwijderd |
| Geel | Regels die u hebt gewijzigd sinds u het bestand het laatst hebt opgeslagen |

Een toegevoegde regel naast een gewijzigde regel wordt blauw gemarkeerd, als onderdeel van de wijziging. De balken verschijnen ook voor een bestand dat niet in de geopende oplossing staat.

Wanneer u een balk aanwijst, moet de vastgelegde versie van die regels in een pop-up verschijnen; dit is niet uitgeprobeerd.

## Opdrachten {#commands}

Klik met de rechtermuisknop op een oplossing, project, map of bestand in het venster **Projecten**. Deze opdrachten staan aan het einde van het menu:

| Om dit te doen | Opdracht | Wat wordt geopend |
|---|---|---|
| Uw wijzigingen committen | **Git Commit** | **Git-wijzigingen** |
| Zien wat is gewijzigd | **Git Diff** | De [vergelijking](#compare-a-file) van een bestand, of **Git-wijzigingen** voor een map |
| De geschiedenis lezen | **Git Show Log** | Het logboek in het venster **Uitvoer** |
| De grafiek van de opslagplaats zien | **Tonen in Git Workbench** | **Git Workbench** |

## Stagen en committen {#stage-and-commit}

Open **Weergave > Git-wijzigingen**. Het venster staat rechts.

Vanaf 6.0.1 kiest u **Git-opslagplaats maken** in het venster als de oplossing of de geopende map niet in een Git-opslagplaats staat. Dit maakt de opslagplaats in die map, voegt een `.gitignore` voor .NET toe als die er niet is, en commit niets. De eerste vertakking krijgt de naam die uw Git-instelling `init.defaultBranch` aangeeft. De werkruimte moet [vertrouwd](first-project.md#open-a-project-you-already-have) zijn.

1. Wijs een bestand in **Not staged** aan en kies **Stagen**, of **Alles stagen** boven de lijst.
2. Schrijf het commitbericht.
3. Kies **Committen**, of druk op Ctrl+Enter in het bericht.

Selecteer eerst **Amend** om de laatste commit te corrigeren. Als het bericht leeg is, vult OpenDevelop dat van de laatste commit in.

**Wijzigingen verwerpen** gooit weg wat niet is gestaged. OpenDevelop vraagt het u twee keer. Nieuwe bestanden worden verwijderd. U kunt dit niet ongedaan maken.

De knoppen bovenaan doen fetch, pull, push en stash. Een getal op **Pull** of **Push** vermeldt hoeveel commits wachten.

Vanaf 6.0.1 toont het venster na een commit de hash en het onderwerp ervan. In een opslagplaats zonder externe opslagplaats zijn **Fetch**, **Pull** en **Push** grijs.

Een bestand verschijnt in de lijst zodra u het in OpenDevelop opslaat, maakt, verwijdert of hernoemt.

## Een bestand vergelijken {#compare-a-file}

Dubbelklik op een bestand in **Git-wijzigingen** of in de details van een commit. Een tabblad toont het hele bestand ervoor en erna, naast elkaar. Alt+Down en Alt+Up gaan naar de volgende en de vorige wijziging.

![Git-wijzigingen rechts, en de vergelijking van Program.cs](../../manual/images/git-changes.png)

Bij wijzigingen die niet zijn gecommit, hoeft u niet het hele bestand te nemen:

- **Eén wijziging:** gebruik de knoppen tussen de twee kanten om haar te stagen, unstagen of verwerpen.
- **Enkele regels:** selecteer ze, klik met de rechtermuisknop en kies **Geselecteerde regels stagen**, **Geselecteerde regels unstagen** of **Geselecteerde regels verwerpen**.

Een bestand dat geen UTF-8-tekst is, kan alleen als geheel worden gestaged.

## Git Workbench {#git-workbench}

Open **Weergave > Git Workbench**. Een tabblad toont de nieuwste 300 commits met hun branches, tags en stash-vermeldingen. **Meer laden** haalt oudere op.

![De grafiek van een kleine opslagplaats in Git Workbench](../../manual/images/git-workbench.png)

| Om dit te doen | Zo doet u dat |
|---|---|
| Een commit en de bestanden ervan zien | Selecteer deze |
| Twee commits vergelijken | Selecteer beide |
| Een commit zoeken | Typ een bericht, auteur, branch, tag of hash in **Commits zoeken** en druk op Enter. Er wordt alleen in de geladen commits gezocht |
| Eén branch tonen, of de externe verbergen | Gebruik de lijst met branches en **Remote branches tonen** in de werkbalk |
| Een branch of tag maken, cherry-pick, revert, uitchecken of resetten | Klik met de rechtermuisknop op een commit |
| Een branch uitchecken, mergen, rebasen, pushen, hernoemen of verwijderen | Klik met de rechtermuisknop op de naam ervan in de grafiek. Dubbelklikken checkt hem uit |
| Een stash-vermelding toepassen of weggooien | Klik er met de rechtermuisknop op |

Voordat een opdracht werk verliest, commits herschrijft of een remote wijzigt, vraagt OpenDevelop om bevestiging.

Als een geopend bestand tekst bevat die u niet hebt opgeslagen, vragen een checkout en een harde reset eerst om bevestiging. **Annuleren** behoudt de tekst.

Als de opslagplaats submodules heeft, kiest u er een in de lijst met opslagplaatsen.

### Zien welke tags zijn gepusht {#see-which-tags-are-pushed}

| De grafiek toont | De tag |
|---|---|
| `v1.0 \| origin` | Staat op de remote `origin` |
| `v1.0 \| ↑` | Staat op geen enkele remote |
| `v1.0 \| origin ≠` | Staat op `origin` op een andere commit |
| `v1.0` | Onbekend. Kies **Vernieuwen** om de remote te vragen |

Wanneer u een branch pusht, biedt OpenDevelop de tags aan die de remote niet heeft, maar selecteert ze niet: een tag kan een release starten. Klik met de rechtermuisknop op een tag om één enkele tag te pushen of te verwijderen.

## Conflicten oplossen {#resolve-conflicts}

Wanneer een merge, rebase, cherry-pick of revert bij een conflict stopt, wordt **Git-wijzigingen** geopend en verschijnen **Doorgaan** en **Afbreken**.

1. Dubbelklik op een bestand met een conflict. De twee kanten staan bovenaan en het resultaat eronder.
2. Kies voor elk conflict **Links**, **Rechts** of **Beide** links van het resultaat, of bewerk het resultaat. Alt+Down gaat naar het volgende conflict, Alt+Up naar het vorige.
3. Wanneer **Conflicts left** 0 is, kiest u **Als opgelost markeren**. Dit slaat het bestand op, staget het en sluit het tabblad.
4. Wanneer alle bestanden zijn opgelost, kiest u **Doorgaan** in **Git-wijzigingen**. Na een merge maakt dit de mergecommit.

![Drie conflicten in Plant.cs, met Links, Rechts en Beide naast elk](../../manual/images/git-merge.png)

Klik met de rechtermuisknop op een bestand in **Git-wijzigingen** en kies **Eén kant gebruiken** om van een heel bestand één kant te nemen. Dit is ook de manier voor afbeeldingen en voor een bestand dat aan één kant is verwijderd.

**Afbreken** gaat terug naar de toestand van ervoor. De conflicten die u hebt opgelost, gaan verloren.

## Opties {#options}

In **Extra > Opties > Git AddIn**:

| Optie | Standaard |
|---|---|
| **Nieuwe bestanden automatisch aan Git toevoegen** | Aan |
| **Verwijderde bestanden automatisch uit Git verwijderen** | Aan |
| **Pad naar git (leeg: zoeken)** | Leeg |
| **Git Workbench: aantal commits dat per keer wordt geladen** | 300 |
| **Git Workbench: bij het openen van een opslagplaats de tags van de remotes opvragen, om te tonen welke gepusht zijn** | Aan |

## Beperkingen {#limits}

- In een map die u niet [vertrouwt](workspace-trust.md), kunt u de opslagplaats bekijken, maar niet wijzigen: `git` kan programma’s starten die de opslagplaats noemt.
- Er is geen interactieve rebase, en u kunt geen remotes toevoegen of bewerken.
- De [webversie](web.md) heeft deze weergaven ook, voor opslagplaatsen van GitHub. Ze heeft [geen hooks, geen SSH en geen Git LFS](web.md#git).

De ontwikkelaars hebben deze weergaven op Windows en macOS uitgeprobeerd, en het tabblad dat [conflicten oplost](#resolve-conflicts) alleen op Windows. Ik heb ze niet uitgeprobeerd.

## Ander Git-werk {#other-git-work}

Open voor al het andere het venster **Terminal** en gebruik daar `git`. **Git Workbench** toont het resultaat vanzelf. De terminal start in de map van het project waarop u met **Openen in terminal** met de rechtermuisknop klikt.

Zie [GitHub](github.md) om een opslagplaats van GitHub te klonen.
