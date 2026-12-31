# Git

OpenDevelop viser Git-statusen til filene dine. Det har også to visninger for et repositorium:

- **[Git-endringer](#stage-and-commit)** stager og committer endringene dine.
- **[Git Workbench](#git-workbench)** viser grafen over alle commits og arbeider med grener, tagger og stash-oppføringer.

De bruker `git` på datamaskinen din, med innstillingene, påloggingen og hookene dine. Hvis OpenDevelop ikke finner det, [angir du banen](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Ta vare på versjoner med Git](walkthroughs/use-git.md), [Merge grener i Git](walkthroughs/git-branches.md), [Arbeid med GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Hva panelet Prosjekter viser {#what-the-projects-pad-shows}

Når mappen til en løsning er et Git-repositorium, har en fil du har endret, et lite merke på ikonet i panelet **Prosjekter**.

![En endret fil markert i panelet Prosjekter](../../manual/images/git.png)

## Endrede linjer i redigeringsprogrammet {#changed-lines-in-the-editor}

I en fil Git sporer, markerer en stolpe i margen til venstre for koden linjene som avviker fra siste commit:

| Farge | Betydning |
|---|---|
| Grønn | Linjer du har lagt til |
| Blå | Linjer du har endret, og linjen over linjer du har fjernet |
| Gul | Linjer du har endret siden du sist lagret filen |

En lagt til linje ved siden av en endret linje markeres blått, som en del av endringen. Stolpene vises også for en fil som ikke er i den åpne løsningen.

Det er meningen at du skal se den committede versjonen av linjene i et sprettoppvindu når du peker på en stolpe; dette ble ikke prøvd.

## Kommandoer {#commands}

Høyreklikk på en løsning, et prosjekt, en mappe eller en fil i panelet **Prosjekter**. Disse kommandoene står i enden av menyen:

| For å gjøre dette | Kommando | Hva som åpnes |
|---|---|---|
| Committe endringene dine | **Git Commit** | **Git-endringer** |
| Se hva som er endret | **Git Diff** | [Sammenligningen](#compare-a-file) av en fil, eller **Git-endringer** for en mappe |
| Lese historikken | **Git Vis logg** | Loggen i panelet **Utdata** |
| Se grafen for repositoriet | **Vis i Git Workbench** | **Git Workbench** |

## Stage og committe {#stage-and-commit}

Åpne **Vis > Git-endringer**. Panelet er til høyre.

Fra 6.0.1 velger du **Opprett Git-repositorium** i panelet hvis løsningen eller den åpne mappen ikke ligger i et Git-repositorium. Det oppretter repositoriet i den mappen, legger til en `.gitignore` for .NET hvis det ikke finnes noen, og committer ingenting. Den første grenen får navnet som Git-innstillingen din `init.defaultBranch` angir. Arbeidsområdet må være [klarert](first-project.md#open-a-project-you-already-have).

1. Pek på en fil under **Ikke staget** og velg **Stage**, eller **Stage alle** over listen.
2. Skriv commit-meldingen.
3. Velg **Commit**, eller trykk på Ctrl+Enter i meldingen.

For å rette siste commit velger du **Amend** først. Hvis meldingen er tom, fyller OpenDevelop inn meldingen fra siste commit.

**Forkast endringer** kaster det som ikke er staget. OpenDevelop spør deg to ganger. Nye filer slettes. Du kan ikke angre dette.

Knappene øverst henter, puller, pusher og stasher. Et tall på **Pull** eller **Push** sier hvor mange commits som venter.

Fra 6.0.1 viser panelet hashen og emnet etter en commit. I et repositorium uten eksternt repositorium er **Fetch**, **Pull** og **Push** nedtonet.

En fil vises i listen så snart du lagrer, oppretter, sletter eller gir den nytt navn i OpenDevelop.

## Sammenligne en fil {#compare-a-file}

Dobbeltklikk på en fil i **Git-endringer** eller i detaljene for en commit. En fane viser hele filen før og etter, side om side. Alt+pil ned og Alt+pil opp går til neste og forrige endring.

![Git-endringer til høyre, og sammenligningen av Program.cs](../../manual/images/git-changes.png)

For endringer som ikke er committet, trenger du ikke å ta hele filen:

- **Én endring:** bruk knappene mellom de to sidene for å stage, unstage eller forkaste den.
- **Noen linjer:** merk dem, høyreklikk og velg **Stage valgte linjer**, **Unstage valgte linjer** eller **Forkast valgte linjer**.

En fil som ikke er UTF-8-tekst, kan bare stages som helhet.

## Git Workbench {#git-workbench}

Åpne **Vis > Git Workbench**. En fane viser de nyeste 300 commitene med grenene, taggene og stash-oppføringene. **Last inn flere** henter eldre.

![Grafen for et lite repositorium i Git Workbench](../../manual/images/git-workbench.png)

| For å gjøre dette | Hvordan |
|---|---|
| Se en commit og filene i den | Merk den |
| Sammenligne to commits | Merk begge |
| Finne en commit | Skriv en melding, forfatter, gren, tagg eller hashverdi i **Søk etter commits**, og trykk på Enter. Det ses bare på commitene som er lastet inn |
| Vise én gren, eller skjule de eksterne | Bruk listen over grener og **Vis remote-grener** på verktøylinjen |
| Opprette en gren eller en tagg, cherry-picke, reversere, sjekke ut eller tilbakestille | Høyreklikk på en commit |
| Sjekke ut, flette, rebase, pushe, gi nytt navn til eller slette en gren | Høyreklikk på navnet i grafen. Et dobbeltklikk sjekker den ut |
| Bruke eller droppe en stash-oppføring | Høyreklikk på den |

Før en kommando mister arbeid, skriver om commits eller endrer et eksternt repositorium, spør OpenDevelop deg.

Hvis en åpen fil har tekst du ikke har lagret, spør en utsjekking og en hard tilbakestilling deg først. **Avbryt** beholder teksten.

Hvis repositoriet har undermoduler, velger du en av dem i listen over repositorier.

### Se hvilke tagger som er pushet {#see-which-tags-are-pushed}

| Grafen viser | Taggen |
|---|---|
| `v1.0 \| origin` | Er på det eksterne repositoriet `origin` |
| `v1.0 \| ↑` | Er ikke på noe eksternt repositorium |
| `v1.0 \| origin ≠` | Er på en annen commit på `origin` |
| `v1.0` | Ikke kjent. Velg **Oppdater** for å spørre det eksterne repositoriet |

Når du pusher en gren, tilbyr OpenDevelop taggene som det eksterne repositoriet ikke har, men merker dem ikke: En tagg kan starte en utgivelse. Høyreklikk på en tagg for å pushe eller slette bare den.

## Løse konflikter {#resolve-conflicts}

Når en merge, rebase, cherry-pick eller revert stopper ved en konflikt, åpnes **Git-endringer** og viser **Fortsett** og **Avbryt operasjonen**.

1. Dobbeltklikk på en fil med en konflikt. De to sidene er øverst, og resultatet er under.
2. For hver konflikt velger du **Venstre**, **Høyre** eller **Begge** til venstre for resultatet, eller redigerer resultatet. Alt+pil ned går til neste konflikt, Alt+pil opp til forrige.
3. Når **Konflikter igjen** er 0, velger du **Marker som løst**. Det lagrer filen, stager den og lukker fanen.
4. Når alle filene er løst, velger du **Fortsett** i **Git-endringer**. Etter en merge lager dette merge-commiten.

![Tre konflikter i Plant.cs, med Venstre, Høyre og Begge ved siden av hver](../../manual/images/git-merge.png)

For å ta én side av en hel fil høyreklikker du på den i **Git-endringer** og velger **Bruk én side**. Det er også måten for bilder, og for en fil som den ene siden har slettet.

**Avbryt operasjonen** går tilbake til tilstanden før. Konfliktene du hadde løst, går tapt.

## Alternativer {#options}

I **Verktøy > Alternativer > Git AddIn**:

| Alternativ | Standard |
|---|---|
| **Legg automatisk til nye filer i Git** | På |
| **Fjern automatisk slettede filer fra Git** | På |
| **Bane til git (tom: finn den)** | Tom |
| **Git Workbench: antall commits som lastes inn om gangen** | 300 |
| **Git Workbench: spør de eksterne repositoriene om taggene når et repositorium åpnes, for å vise hvilke som er pushet** | På |

## Begrensninger {#limits}

- I en mappe du ikke [klarerer](workspace-trust.md), kan du se på repositoriet, men ikke endre det: `git` kan starte programmer som repositoriet navngir.
- Det finnes ingen interaktiv rebase, og du kan ikke legge til eller redigere eksterne repositorier.
- [Webversjonen](web.md) har også disse visningene, for repositorier på GitHub. Den har [ingen hooks, ingen SSH og ingen Git LFS](web.md#git).

Utviklerne prøvde disse visningene på Windows og macOS, og fanen som [løser konflikter](#resolve-conflicts), bare på Windows. Jeg har ikke prøvd dem.

## Annet Git-arbeid {#other-git-work}

Til alt annet åpner du panelet **Terminal** og bruker `git` der. **Git Workbench** viser resultatet av seg selv. Terminalen starter i mappen til prosjektet du høyreklikker på med **Åpne i terminal**.

For å klone et repositorium på GitHub, se [GitHub](github.md).
