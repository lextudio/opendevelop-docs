<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Ta vare på versjoner med Git

Se hva du har endret, commit det og finn det igjen i historikken.

Dette er gjennomgangen **Ta vare på versjoner med Git** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort.

## 1. Åpne et repositorium {#open}

Åpne en løsning der mappen er et Git-repositorium. For en ny løsning kjører du først disse kommandoene i panelet "Terminal":

```bash
git init
dotnet new gitignore
```

## 2. Endre en fil {#change}

Endre noen linjer i redigeringsprogrammet og lagre filen. Margen viser hvilke linjer som er nye eller endret.

## 3. Se på endringene {#changes}

Panelet "Git-endringer" viser filene du har endret. Dobbeltklikk på en fil for å sammenligne den med siste commit.

Knapp i IDE-en: **Vis Git-endringer**

## 4. Commit {#commit}

Stage filene som hører sammen, med plussknappen i panelet "Git-endringer". Skriv kort hva du har gjort, og velg "Commit". Merk deretter trinnet som fullført.

## 5. Se historikken {#history}

Git Workbench viser alle commits og grener. Velg en commit for å se hva den endret.

Knapp i IDE-en: **Åpne Git Workbench**

## 6. Arbeid på en gren {#branch}

På en gren kan du prøve noe uten å røre hovedversjonen. Høyreklikk på den nyeste committen i Git Workbench og opprett en gren. Dobbeltklikk på navnet til en annen gren for å gå tilbake til den. Merk deretter trinnet som fullført.

## Les mer {#read-more}

- [Git](../../../manual/git.md)
