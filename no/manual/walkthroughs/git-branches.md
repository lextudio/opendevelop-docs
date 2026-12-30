<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Merge grener i Git

Arbeid på to grener, merge dem og løs en konflikt.

Dette er gjennomgangen **Merge grener i Git** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Åpne et repositorium å øve i {#open}

Åpne en løsning i et Git-repositorium der du kan prøve ting, og der alt er committet. Gjennomgangen "Ta vare på versjoner med Git" viser hvordan du lager et.

## 2. Opprett en gren {#branch}

Høyreklikk på den nyeste committen, velg "Opprett gren" og kall grenen idea. OpenDevelop viser i grafen hvilken gren du er på.

Knapp i IDE-en: **Åpne Git Workbench**

## 3. Commit på grenen {#first}

Pass på at idea er sjekket ut. Hvis den ikke er det, dobbeltklikker du på navnet i grafen. Endre én linje i en fil, lagre den og commit den i panelet "Git-endringer".

Merk deretter trinnet som fullført.

## 4. Endre den samme linjen på hovedgrenen {#second}

Dobbeltklikk på navnet til hovedgrenen i grafen. Filen har den gamle teksten igjen. Endre den samme linjen på en annen måte, lagre og commit.

Merk deretter trinnet som fullført.

## 5. Merge {#merge}

Høyreklikk på idea i grafen og velg "Merge inn i gjeldende gren". Begge grenene har endret den samme linjen, så Git kan ikke velge, og panelet "Git-endringer" viser en konflikt. "Avbryt operasjonen" ville tatt deg tilbake til der du var.

Merk deretter trinnet som fullført.

## 6. Løs konflikten {#resolve}

Dobbeltklikk på filen i panelet "Git-endringer". De to versjonene står øverst, og resultatet står under. Velg "Venstre", "Høyre" eller "Begge", eller skriv linjen selv. Velg deretter "Marker som løst", og så "Fortsett" i panelet "Git-endringer".

Merk deretter trinnet som fullført.

## 7. Se på resultatet {#look}

Grafen viser hvordan de to grenene møtes. Du trenger ikke idea lenger: høyreklikk på navnet for å slette grenen. Dine commits blir værende.

Knapp i IDE-en: **Åpne Git Workbench**

## Les mer {#read-more}

- [Git](../../../manual/git.md)
